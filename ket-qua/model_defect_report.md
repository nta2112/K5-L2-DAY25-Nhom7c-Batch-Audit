# Báo cáo lỗi model · Nhóm 7c

## 1. Tóm tắt

Ba trong sáu lô pre-label mắc lỗi cả lô: lo1 lệch vị trí (box lệch khỏi vật, L-XY), lo4 sai kích thước Car (L-SIZE), lo6 sai độ cao (L-Z, box lơ lửng ~0,5 m trên mặt đường). Ba lô lo2, lo3, lo5 không có cảnh báo cấp lô sau khi hiệu chỉnh ngưỡng script theo phân bố thật (`script_note.md`). Kết quả dưới đây đo bằng `src/batch_checks.py` của Việt Anh trên cả 6 lô (`batch_report.json`, `flags.csv`) và đã tách theo khoảng cách ở mục 2; các box xác nhận bằng số đo point cloud (chưa qua CVAT).

## 2. Lỗi theo class × khoảng cách × batch

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---|---|---|---|
| lo1 | Car | fit 0,48 (n=28) | fit 0,45 (n=54) | fit 0,48 (n=57) | `batch_rule_fit` trên pre-label gốc, tách theo cự ly ngang từ cảm biến |
| lo1 | Cyclist | fit 0,24 (n=9) | fit 0,23 (n=35) | fit 0,21 (n=25) | như trên |
| lo4 | Car | E3 54% (15/28) | E3 35% (18/51) | E3 27% (15/56) | `rule_size` trên pre-label gốc |
| lo6 | Car | E2 91% (29/32) | E2 63% (32/51) | E2 67% (30/45) | `rule_base` (đáy − `ground_z`) trên pre-label gốc |
| lo6 | Cyclist | E2 100% (9/9) | E2 81% (25/31) | E2 32% (6/19) | như trên |
| lo2, lo3, lo5 | — | — | — | — | Không cảnh báo cấp lô ở mọi quy tắc sau hiệu chỉnh |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | model | Box lệch khỏi cụm điểm của vật theo cả lô (tỉ lệ điểm trong footprint thấp hẳn 5 lô còn lại) trong khi kích thước và độ cao Car bình thường — lỗi ở khâu hồi quy tâm của model, không phải calib (calib sai sẽ lệch cả độ cao) |
| lo4 | model | Cả ba chiều Car thu nhỏ đều (~0,8–0,85 lần) và nằm ngoài Bảng 4.3 ở 135/135 box — hệ số scale hệ thống của model trên lô này |
| lo6 | model | Toàn bộ class Car/Cyclist lơ lửng ~0,5 m trên mặt đất quanh box và trên REF_BASE, 71% Car dính E2; độ cao mặt đường khác nhau giữa cảnh không giải thích được mức lệch này vì đã đối chiếu `ground_z` tại chỗ |

## 4. So với Day 24

Ở Day 24, lỗi chủ yếu do **người gán nhãn** gây ra khi sửa tay (đáy lệch từng box, kích thước chỉnh tay ra ngoài Bảng 4.3) và được bắt bằng bộ luật từng box. Ở Day 25, lỗi nằm ngay trong **pre-label của model** và lặp theo cả lô: lo6 lặp cùng kiểu E2 mà Day 24 nhóm đã gặp lẻ tẻ từng box (vd. Cyclist s04f37 lơ lửng +0,40 m) — nay thành lỗi hệ thống trên 128 Car. Ngược lại, lỗi kích thước ở Day 24 là do người sửa tay; ở lo4 là do model thu nhỏ đều cả ba chiều.

## 5. Chưa xem

- Phân tách theo khoảng cách đã điền ở mục 2: lỗi cả lô không tập trung ở một dải cự ly — lo1 fit thấp đều cả <15 m tới 30–50 m, lo6 E2 cao nhất ở gần (<15 m: Car 91%, Cyclist 100%) rồi giảm xa hơn, lo4 E3 cũng giảm dần theo cự ly một phần vì box xa vốn đã hay ra ngoài Bảng 4.3 ở mọi lô.
- lo5 Pedestrian (n=10): đáy cao hơn mặt đất +0,49 m, 7/10 dính E2, trung vị dài 0,98 m — mẫu quá nhỏ để kết luận; cần mở 2 box.
- Cyclist quay ngược ở lo3 (0,41) và lo6 (0,37): dưới ngưỡng 0,5, cần xem camera ít nhất 2 lần mới kết luận được (LiDAR đối xứng không phân biệt đầu–đuôi).
- Hướng lệch của lo1: script chưa biết box lệch đều một hướng hay lệch ngẫu nhiên từng box; cần mở 3 box Car gần (< 20 m) đo dx, dy trong CVAT trước khi dịch cả lô.
