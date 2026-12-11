# TK-2 · lo4: Car thu nhỏ đều ngoài Bảng 4.3 (L-SIZE)

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-SIZE
- **Hiện tượng:** Trung vị Car 3,54 × 1,49 × 1,27 m — cả ba chiều ra ngoài Bảng 4.3 (3,8–5,3 × 1,7–2,1 × 1,4–2,1 m); 0/135 box Car nằm trong bảng.
- **Bằng chứng:** `batch_report.json` lô lo4 (`batch_rule_size`); các lô khác trung vị Car ~4,0 × 1,73 × 1,50 m, tức lo4 nhỏ hơn khoảng 0,8–0,85 lần đều cả ba chiều. Xác nhận bằng camera: chờ mở box ở T4.
- **Ví dụ:** frame s02f06, box p1 (Car, cờ E3 theo `rule_size`); frame s02f06, box p12 (Car, E3).
- **Tác động:** 135 box Car của lô đều sai kích thước > 15% (chuẩn E3); sai số hệ thống nên ảnh hưởng mọi ứng dụng dùng kích thước thực.
- **Đề nghị:** đội model rà pipeline tiền xử lý/kích thước pillar cho lô này; nghi ngờ hệ số scale bị áp sai một lần.
- **Đã làm:** chưa sửa (chờ xác nhận ở T4, sau đó phóng cả lô bằng `fix_lot.py --scale` theo tỉ lệ đo được, ~1,18–1,25).
