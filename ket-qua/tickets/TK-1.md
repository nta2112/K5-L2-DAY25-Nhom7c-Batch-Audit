# TK-1 · lo6: box lơ lửng ~0,5 m trên mặt đường (L-Z)

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-Z
- **Hiện tượng:** Đáy box cao hơn mặt đất quanh box +0,52 m ở Car (n=117) và +0,55 m ở Cyclist (n=56); 71% box Car dính E2.
- **Bằng chứng:** `batch_report.json` lô lo6 (`batch_rule_base`, `batch_rule_ground`, `batch_rule_ecode_rate`): trung vị đáy Car −1,23 m so với REF_BASE −1,74 m; các lô khác chỉ lệch +0,03 đến +0,21 m. Xác nhận trực quan bằng view bên/camera: chờ mở box ở T4.
- **Ví dụ:** frame s01f43, box p3 (Car, cờ E2 theo `rule_base` trong `flags.csv`); frame s01f43, box p1 (Pedestrian, E2).
- **Tác động:** 128 Car + 59 Cyclist trong lô (trong bán kính 50 m) đều sai độ cao; nếu Release nguyên trạng thì mọi box lệch mặt đất > 0,3 m.
- **Đề nghị:** đội model kiểm tra khâu hồi quy z / hiệu chỉnh cảm biến cho lô này; cụ thể rà lại `ground_z` và tham số z của model.
- **Đã làm:** chưa sửa (chờ mở 3 box xác nhận ở T4, sau đó dịch cả lô bằng `fix_lot.py --dz` theo trung vị lệch đo được).
