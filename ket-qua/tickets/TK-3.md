# TK-3 · lo1: box lệch khỏi vật theo cả lô (L-XY)

- **Mã:** TK-3
- **Batch:** lo1
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-XY
- **Hiện tượng:** Tỉ lệ điểm của vật nằm trong footprint box chỉ 0,51 ở Car (n=123) và 0,22 ở Cyclist (n=69), dưới ngưỡng 0,6 / 0,3 và thấp hơn hẳn các lô khác (Car 0,73–0,89).
- **Bằng chứng:** `batch_report.json` lô lo1 (`batch_rule_fit`); kích thước và độ cao Car lo1 bình thường nên lỗi nằm ở vị trí tâm. Hướng lệch từng box (đều một hướng hay ngẫu nhiên) cần đo trong CVAT ở T4.
- **Ví dụ:** frame s01f29, box p4 (Car — nằm trong nhóm box có tỉ lệ điểm thấp của lô theo `batch_rule_fit`); đối chiếu trực quan trong CVAT ở T4.
- **Tác động:** 123 Car + 69 Cyclist đo được trong lô đều lệch khỏi vật; nếu lệch đều một hướng thì sửa được bằng một phép dịch, nếu lệch ngẫu nhiên thì phải trả lô về.
- **Đề nghị:** đội model kiểm tra khâu hồi quy tâm (x, y) trên lô này; đặc biệt các box Cyclist.
- **Đã làm:** chưa sửa (mở 3 box Car gần < 20 m đo dx, dy ở T4; nếu dx/dy nhất quán thì dịch cả lô bằng `fix_lot.py --dx --dy`, không nhất quán thì Rework).
