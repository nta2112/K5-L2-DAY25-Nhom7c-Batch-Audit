# TEAM · Day 25

- Mã nhóm: 7c
- Lớp: K5-L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 03110 | Nguyễn Trường An | P1 | Hướng dẫn: kế hoạch `audit_plan.md`, mã lỗi, luật quyết định, `decision.md`, `diagnosis.json`; giữ lo1, lo2 |
| 03109 | Nguyễn Hoàng Việt Anh | P2 | Script: `batch_checks.py`, `fix_lot.py`; máy chung, nhắc giờ; giữ lo3, lo4 |
| 03027 | Trương Duy Anh | P3 | Nhật ký: `audit_log.csv`, `fix_log.csv`, ngân sách 40 lượt, `model_defect_report.md`, phiếu lỗi; làm T1, giữ lo5 |
| 03126 | Đinh Trường Phong | P4 | QC: `qc.csv` ≥ 60 box, slide `present.pdf`, tổng hợp `group_report.md`; giữ lo6 — phần việc dồn vào 17:10–18:00 |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | An (P1) |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | Việt Anh (P2) |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | Duy Anh (P3) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | Phong (P4) |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
