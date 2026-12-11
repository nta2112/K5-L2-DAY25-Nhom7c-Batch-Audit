# Ghi chú script · Nhóm 7c

Người phụ trách: Việt Anh (P2) · Lệnh: `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv`

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

Mọi quy tắc cấp lô chỉ xét class có **≥ 20 box** trong lô (kế hoạch ban đầu là 5). Ngưỡng ban đầu lấy từ `audit_plan.md`, sau đó chỉnh lại theo phân bố thật của 6 lô. Ngưỡng cũ ghi trong ngoặc.

| Quy tắc | Mã | Chỉ số | Ngưỡng |
| --- | --- | --- | --- |
| `batch_rule_base` | L-Z | Trung vị đáy box (z − h/2) so với REF_BASE | lệch > 0,45 m (0,25) |
| `batch_rule_ground` | L-Z | Trung vị (đáy box − mặt đất quanh box, `ctx.ground_z`) | > 0,3 m |
| `batch_rule_size` | L-SIZE | Trung vị dài/rộng/cao so với Bảng 4.3, tỉ lệ box nằm trong bảng | trung vị ra ngoài bảng hoặc tỉ lệ < 0,3 (0,7) |
| `batch_rule_fit` | L-XY | Trung vị tỉ lệ điểm của vật (vùng nới 1 m, trên mặt đất) nằm trong footprint box | Car < 0,6, Cyclist < 0,3 |
| `batch_rule_cyclist_reverse` | L-YAW | Tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m | > 0,5 (0,3) |
| `batch_rule_ecode_rate` | theo mã E | Tỉ lệ box của một class dính cùng mã E | > 0,6 (0,5) |

Kết quả trên 6 lô:

| Lô | Cảnh báo | Bằng chứng chính |
| --- | --- | --- |
| lo1 | **L-XY** | Điểm trong footprint: Car 0,51 (lô khác 0,73–0,89), Cyclist 0,22 (lô khác 0,41–0,84). Kích thước và độ cao Car bình thường. |
| lo2 | không | — |
| lo3 | không | — |
| lo4 | **L-SIZE** | Trung vị Car 3,54 × 1,49 × 1,27 m, cả ba chiều ra ngoài Bảng 4.3; 0/135 box trong bảng. Lô khác khoảng 4,0 × 1,73 × 1,50, tức lo4 nhỏ hơn khoảng 0,8–0,85 lần. |
| lo5 | không | — |
| lo6 | **L-Z** | Đáy box cao hơn mặt đất +0,52 m (Car), +0,55 m (Cyclist); lô khác +0,03 đến +0,21. Trung vị đáy Car −1,23 so với REF −1,74. 71% Car dính E2. |

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

Lần chạy đầu với ngưỡng trong kế hoạch, **cả 6 lô đều bị cảnh báo** (15 cảnh báo, 516 cờ box). Các nguồn báo nhầm:

- **L-SIZE ở mọi lô:** tỉ lệ Car nằm trong Bảng 4.3 ở các lô bình thường chỉ 0,51–0,69, vì model hay vẽ Car ngắn hơn 3,8 m hoặc hẹp hơn 1,7 m. Ngưỡng 0,7 quá chặt, nên hạ xuống 0,3; lo4 (0,00) vẫn tách hẳn.
- **L-Z theo REF_BASE ở lo1, lo4 (Cyclist) và lo3 (Pedestrian):** độ cao mặt đường mỗi cảnh khác nhau, nên so với REF_BASE dễ lệch 0,3–0,4 m. So với mặt đất quanh box (`ground_z`) thì các lô này chỉ lệch ≤ 0,21 m. Vì vậy nâng ngưỡng REF_BASE lên 0,45 m và dựa vào `batch_rule_ground`.
- **L-XY theo trọng tâm điểm (cách đo đầu tiên, đã bỏ):** LiDAR chỉ thấy mặt xe phía cảm biến, nên trọng tâm điểm luôn lệch khoảng 0,4 m theo hướng xe ở mọi lô. Cách đo này cảnh báo lo1 và lo2 nhưng không tách được lô lỗi; đã thay bằng tỉ lệ điểm nằm trong footprint.
- **L-YAW ở lo3 (7/17 = 0,41) và lo6 (10/27 = 0,37):** lô bình thường cũng có 0,13–0,26, và Car với Car gần nhất cũng hay ngược nhau (làn ngược chiều). Mẫu nhỏ, nên nâng ngưỡng lên 0,5.
- **L-SIZE và L-Z trên Pedestrian (lo5, lo6) và Bus (lo2):** class chỉ có 2–10 box; đây là lý do nâng số box tối thiểu lên 20.
- **E6 (ít hơn 5 điểm) không phải box ma:** Car ở xa hoặc bị che cũng có ít điểm (lo1 12 box, lo5 10 box).

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Ngược hướng 180°:** điểm LiDAR đối xứng nên không phân biệt được đầu và đuôi xe. Script chỉ có dấu hiệu Cyclist ngược Car gần nhất. **Mở box:** xem camera ít nhất 2 lần cho Cyclist bị đánh dấu ngược ở lo3 và lo6 (tỉ lệ cao nhất, dưới ngưỡng).
- **Class có dưới 20 box** (Pedestrian mọi lô, Truck và Bus ở lo2) không được xét cấp lô. Cần chú ý **lo5 Pedestrian**: đáy box cao hơn mặt đất +0,49 m, 7/10 box dính E2, trung vị dài 0,98 m (ngoài bảng). Mẫu quá nhỏ để kết luận; nếu muốn xác nhận thì mở 2 box.
- **Hướng lệch của lo1:** `batch_rule_fit` chỉ biết box lệch khỏi vật, không biết lệch đều một hướng hay lệch ngẫu nhiên từng box. Trung vị lệch theo world là (+0,44; −0,23) m cho Car, nhưng một phần do lỗi trọng tâm nói trên. **Mở box:** 3 box Car lo1 ở gần (< 20 m) để đo dx, dy trong CVAT trước khi chạy `fix_lot.py --dx --dy`. Nếu mỗi box lệch một kiểu thì một phép dịch không sửa được → Rework.
- **Cyclist ở lo1 và lo4:** đáy box cao hơn mặt đất +0,21 m (lô khác +0,03 đến +0,12), dưới ngưỡng 0,3. Mở 1–2 box nếu còn lượt.
- **lo2 khác các lô còn lại:** có Truck và Bus, Car to hơn khoảng 5–9%, Cyclist thấp hơn (1,48 m so với 1,75 m). Có thể đây là model hoặc cảnh khác, không phải lỗi cả lô; ghi vào báo cáo lỗi model nếu QC thấy Cyclist lo2 thấp thật.
- **Lỗi lẻ (E4 sai class, E5 thiếu box, E8 occluded):** script không đo; để QC và phiếu lỗi.
