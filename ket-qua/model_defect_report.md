# Báo cáo lỗi model · Nhóm 7c

## 1. Tóm tắt

Ba trong sáu lô pre-label mắc lỗi cả lô: lo1 lệch vị trí (box lệch khỏi vật, L-XY), lo4 sai kích thước Car (L-SIZE), lo6 sai độ cao (L-Z, box lơ lửng ~0,5 m trên mặt đường). Ba lô lo2, lo3, lo5 không có cảnh báo cấp lô sau khi hiệu chỉnh ngưỡng script theo phân bố thật (`script_note.md`). Kết quả dưới đây đo bằng `src/batch_checks.py` của Việt Anh trên cả 6 lô (`batch_report.json`, `flags.csv`); phân tách theo khoảng cách và xác nhận bằng camera điền bổ sung sau T4 khi mở gói `data/` tại lớp.

## 2. Lỗi theo class × khoảng cách × batch

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---|---|---|---|
| lo1 | Car / Cyclist | chờ tách khoảng cách | chờ | chờ | `batch_rule_fit`: điểm trong footprint Car 0,51 (n=123), Cyclist 0,22 (n=69); lô khác Car 0,73–0,89 |
| lo4 | Car | chờ | chờ | chờ | `batch_rule_size`: trung vị 3,54 × 1,49 × 1,27 m ngoài Bảng 4.3, 0/135 box trong bảng |
| lo6 | Car / Cyclist | chờ | chờ | chờ | `batch_rule_ground`: đáy − mặt đất Car +0,52 m (n=117), Cyclist +0,55 m (n=56); tỉ lệ E2 Car 0,71 |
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

- Phân tách lỗi theo khoảng cách (< 15 m / 15–30 m / 30–50 m): chưa có `data/` mở trên máy này để đếm theo cự ly; điền sau T4.
- lo5 Pedestrian (n=10): đáy cao hơn mặt đất +0,49 m, 7/10 dính E2, trung vị dài 0,98 m — mẫu quá nhỏ để kết luận; cần mở 2 box.
- Cyclist quay ngược ở lo3 (0,41) và lo6 (0,37): dưới ngưỡng 0,5, cần xem camera ít nhất 2 lần mới kết luận được (LiDAR đối xứng không phân biệt đầu–đuôi).
- Hướng lệch của lo1: script chưa biết box lệch đều một hướng hay lệch ngẫu nhiên từng box; cần mở 3 box Car gần (< 20 m) đo dx, dy trong CVAT trước khi dịch cả lô.
