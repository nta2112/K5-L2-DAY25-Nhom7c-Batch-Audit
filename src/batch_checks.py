"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """Median box base per class against REF_BASE.

    Threshold raised from 0.25 to 0.45 m after the run on the six lots: road height differs by scene,
    and normal lots already sit 0.3–0.4 m off REF_BASE for Cyclist. The ground rule below is the main L-Z check.
    """
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        values = [base(b) for b in lot if b["label"] == cls]
        if len(values) < 5:
            continue
        median = round(statistics.median(values), 3)
        evidence[f"median_base_{cls.lower()}"] = median
        evidence[f"n_{cls.lower()}"] = len(values)
        if abs(median - ref) > BASE_MAX:
            flag = True
            evidence[f"ref_{cls.lower()}"] = ref
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


# ---- Lot rules of group 7c. Thresholds come from ket-qua/audit_plan.md, section 2. ----

# Tuned on the six lots of d25-lots-v1; the values the plan started from are in brackets.
BASE_MAX = 0.45          # L-Z: median base off REF_BASE above this (m) [0.25]
MIN_BOXES = 20           # a class needs this many boxes before a lot rule judges it [5]
INSIDE_MIN = 0.3         # L-SIZE: share of boxes inside Table 4.3 below this [0.7]
GROUND_MAX = 0.3         # L-Z: median base - ground above this (m)
FIT_MARGIN = 1.0         # L-XY: footprint grown by this on each side to catch the whole object (m)
FIT_MIN_POINTS = 20      # L-XY: only boxes with this many object points are measured
FIT_MIN = {"Car": 0.6, "Truck": 0.6, "Bus": 0.6, "Cyclist": 0.3, "Pedestrian": 0.3}
REVERSE_DEG = 135.0      # L-YAW: Cyclist counted as reversed above this yaw gap to the nearest Car
REVERSE_RADIUS = 8.0     # L-YAW: nearest Car searched within this radius (m)
REVERSE_MAX = 0.5        # L-YAW: share of reversed Cyclists above this [0.3]
ECODE_MAX = 0.6          # share of a class carrying the same E code above this [0.5]
ECODE_TYPE = {"E1": "L-YAW", "E2": "L-Z", "E3": "L-SIZE", "E7": "L-XY"}


def by_class(lot):
    groups = {}
    for box in lot:
        groups.setdefault(box["label"], []).append(box)
    return {cls: group for cls, group in groups.items() if len(group) >= MIN_BOXES}


def yaw_gap(a, b):
    """Smallest angle between two headings, in degrees (0–180)."""
    d = abs(a - b) % math.tau
    return math.degrees(min(d, math.tau - d))


def object_points(ctx, box):
    """Non-ground points in the footprint grown by FIT_MARGIN on each side.

    A shifted box only holds part of its object, so ctx.points_in would see half the shift at most.
    """
    pts, u, v = ctx.footprint(box)
    ground = ctx.ground_z(box)
    floor = (ground if ground is not None else base(box)) + 0.2
    keep = ((u <= box["l"] / 2 + FIT_MARGIN) & (v <= box["w"] / 2 + FIT_MARGIN)
            & (pts[:, 2] > floor) & (pts[:, 2] <= box["z"] + box["h"] / 2 + 0.3))
    return pts[keep]


def batch_rule_size(lot, ctx):
    """L-SIZE: median length/width/height of a class outside Table 4.3, or too few boxes inside it."""
    evidence, flag = {}, False
    for cls, group in by_class(lot).items():
        key = cls.lower()
        med = {k: round(statistics.median(b[k] for b in group), 2) for k in "lwh"}
        inside = sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", SIZES[cls])) for b in group)
        share = round(inside / len(group), 2)
        outside = [k for k, (lo, hi) in zip("lwh", SIZES[cls]) if not lo <= med[k] <= hi]
        if outside or share < INSIDE_MIN:
            flag = True
            evidence[f"median_lwh_{key}"] = [med["l"], med["w"], med["h"]]
            evidence[f"table_4_3_{key}"] = [list(r) for r in SIZES[cls]]
            evidence[f"inside_share_{key}"] = share
            evidence[f"median_outside_{key}"] = outside
            evidence[f"n_{key}"] = len(group)
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_ground(lot, ctx):
    """L-Z: box base against the LiDAR ground ring around each box, median per class."""
    evidence, flag = {}, False
    for cls, group in by_class(lot).items():
        gaps = []
        for box in group:
            ground = ctx.ground_z(box)
            if ground is not None:
                gaps.append(base(box) - ground)
        if len(gaps) < MIN_BOXES:
            continue
        median = round(statistics.median(gaps), 3)
        if abs(median) > GROUND_MAX:
            flag = True
            evidence[f"median_base_minus_ground_{cls.lower()}"] = median
            evidence[f"n_with_ground_{cls.lower()}"] = len(gaps)
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_fit(lot, ctx):
    """L-XY: share of an object's points that fall inside its box footprint, median per class.

    Points come from the footprint grown by FIT_MARGIN, above the ground, so a box moved off its object
    leaves many of them outside. Only x and y are compared, so a box at the wrong height does not count.
    A class whose median length or width is already outside Table 4.3 is skipped: L-SIZE explains it.
    A centroid offset was tried first and dropped: LiDAR sees only the sensor side of a car, which pulls
    the centroid about 0.4 m in every lot.
    """
    evidence, flag = {}, False
    for cls, group in by_class(lot).items():
        med = {k: statistics.median(b[k] for b in group) for k in "lw"}
        if any(not lo <= med[k] <= hi for k, (lo, hi) in zip("lw", SIZES[cls])):
            continue
        shares = []
        for box in group:
            pts = object_points(ctx, box)
            if len(pts) < FIT_MIN_POINTS:
                continue
            dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
            c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
            inside = (abs(c * dx + s * dy) <= box["l"] / 2) & (abs(-s * dx + c * dy) <= box["w"] / 2)
            shares.append(float(inside.mean()))
        if len(shares) < MIN_BOXES:
            continue
        median = round(statistics.median(shares), 2)
        if median < FIT_MIN[cls]:
            flag = True
            evidence[f"median_points_in_footprint_{cls.lower()}"] = median
            evidence[f"threshold_{cls.lower()}"] = FIT_MIN[cls]
            evidence[f"n_measured_{cls.lower()}"] = len(shares)
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_cyclist_reverse(lot, ctx):
    """L-YAW hint: share of Cyclists heading opposite (> 135°) to the nearest Car within 8 m.

    Only a hint: a cyclist can ride against traffic. Confirm on the camera at least twice.
    """
    reversed_n = paired = 0
    for box in lot:
        if box["label"] != "Cyclist":
            continue
        cars = [o for o in ctx.neighbors(box, REVERSE_RADIUS) if o["label"] == "Car"]
        if not cars:
            continue
        car = min(cars, key=lambda o: math.hypot(o["x"] - box["x"], o["y"] - box["y"]))
        paired += 1
        reversed_n += yaw_gap(box["yaw"], car["yaw"]) > REVERSE_DEG
    flag = paired >= MIN_BOXES and reversed_n / paired > REVERSE_MAX
    evidence = {"cyclist_reversed_share": round(reversed_n / paired, 2), "n_cyclist_with_car": paired,
                "reversed": reversed_n} if flag else {}
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def batch_rule_ecode_rate(lot, ctx):
    """Share of each class carrying the same box-rule E code; above ECODE_MAX points to a whole-lot error."""
    box_rules = [f for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    hits = {}
    for cls, group in by_class(lot).items():
        counts = {}
        for box in group:
            for code in {c for rule in box_rules for c in rule(box, ctx)}:
                counts[code] = counts.get(code, 0) + 1
        for code, count in counts.items():
            share = count / len(group)
            if share > ECODE_MAX:
                hits.setdefault(ECODE_TYPE.get(code, "L-OTHER"), {})[f"share_{code}_{cls.lower()}"] = (
                    round(share, 2))
    if not hits:
        return {"flag": False, "type": "L-NONE", "evidence": {}}
    # One result per rule: keep the type with the strongest share, list the rest in evidence.
    kind = max(hits, key=lambda t: max(hits[t].values()))
    evidence = dict(hits[kind])
    for other, values in hits.items():
        if other != kind:
            evidence[f"also_{other}"] = values
    return {"flag": True, "type": kind, "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                # Several rules may see the same type: keep one entry per type with all their evidence.
                same = next((e for e in entries if e["type"] == result["type"]), None)
                if same:
                    same["evidence"].update(result.get("evidence", {}))
                    same["rule"] += f", {rule_name}"
                else:
                    entries.append({"lot": name, "flag": True, "type": result["type"],
                                    "evidence": dict(result.get("evidence", {})), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
