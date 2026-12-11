# Kế hoạch kiểm định · Nhóm 7c

Người phụ trách: An (P1) · Seed dùng chung: `random.seed("7c")` · Soạn trước giờ lab, đối chiếu số box thật lúc T2 bằng `python check_setup.py --data data --counts`.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- H1: Có ít nhất một lô mắc lỗi cả lô về độ cao (L-Z) vì PointPillars hồi quy trực tiếp z, đáy box dễ lệch mặt đường theo từng lô. Bác bỏ nếu mọi class có n ≥ 5 box của cả 6 lô có trung vị đáy box lệch REF_BASE không quá 0,25 m.
- H2: Có ít nhất một lô mắc lỗi cả lô về kích thước (L-SIZE), nhận biết bằng trung vị dài/rộng/cao của một class ra ngoài Bảng 4.3 hoặc tỉ lệ box trong bảng dưới 0,7. Bác bỏ nếu mọi class mọi lô có trung vị nằm trong bảng và tỉ lệ trong bảng ≥ 0,7.
- H3: Nếu một lô có lỗi cả lô trên một class thì ít nhất 50% box của class đó dính cùng một mã E (E1–E8), khác hẳn các lô thường (dưới 15%). Bác bỏ nếu mọi lô có tỉ lệ cờ nằm giữa 15–50% trên mọi class — khi đó script không tách được hai nhóm, phải rút thêm box để soi.
- H4: Cyclist là class dễ ngược hướng (L-YAW): ít nhất một lô có tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m trên 30%. Bác bỏ nếu mọi lô dưới 10%.
- H5: Lỗi cả lô sửa được bằng đúng một phép biến hình (dz, scale, dyaw hoặc dxy) và giảm công sửa đi ít nhất 50%. Bác bỏ nếu `batch_report_sau_sua.json` vẫn cờ cùng class → lô đó Rework.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Truck, Bus, Cyclist, Pedestrian | đáy tham chiếu trong README | lệch > 0,25 m |
| Trung vị dài, rộng, cao | mỗi class | Bảng 4.3 | trung vị ra ngoài bảng |
| Tỉ lệ box nằm trong Bảng 4.3 | mỗi class | 1,0 | < 0,7 |
| Tỉ lệ Cyclist quay ngược (lệch yaw > 135° so với Car gần nhất ≤ 8 m) | Cyclist | Car cùng frame | > 0,3 (cần xem camera ≥ 2 lần mới kết luận) |
| Khoảng cách tâm box đến trọng tâm điểm trong box | Car, Truck, Bus | 0,3 m | trung vị > 0,3 m |
| Độ lệch đáy box so với mặt đất quanh box (`ctx.ground_z`) | mỗi class | 0,3 m | trung vị > 0,3 m |
| Tỉ lệ box bị cờ theo từng mã E | mỗi class | 5 lô còn lại | > 0,5 hoặc gấp ≥ 3 lần lô khác |

Ngưỡng lấy từ REF_BASE và Bảng 4.3 của README; 0,25 m là điểm khởi đầu, chỉnh lại lúc T3 theo phân bố thật của 6 lô và ghi vào `script_note.md`. Quy tắc do AI gợi ý chỉ dùng sau khi nhóm chạy lại trên số liệu và thấy hợp lý.

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 1 | 6 |
| lo2 | 0 | 3 | 2 | 1 | 6 |
| lo3 | 0 | 3 | 2 | 1 | 6 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| Dự phòng chung nhóm | 0 | | | 4 | 4 |
| **Cộng** | 0 | 18 | 12 | 10 | **40** |

T1 đo trên frame Day 24, dự kiến không thuộc 6 lô nên để 0; nếu lỡ mở box thuộc lô hôm nay thì trừ vào dự phòng chung và ghi dòng thay đổi. Lô không bị script cảnh báo chỉ dùng 3 lượt vòng 2 (rút ngẫu nhiên), phần còn lại hoàn về dự phòng chung; trường hợp xấu nhất cả 6 lô bị cờ tốn 36 lượt, vẫn còn dư.

Cách rút box: lô có cờ — 2 box có bằng chứng nặng nhất theo `batch_report.json` + 1 box ngẫu nhiên; lô không cờ — 3 box ngẫu nhiên; mọi lần rút ngẫu nhiên dùng `random.seed("7c")` để ai rút lại cũng ra cùng danh sách. Xác minh sau sửa: ít nhất 2 box khác hẳn các box đã mở, ưu tiên box từng bị cờ.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một lô: mở tối đa 3 box, xem góc nhìn bên và camera để xác nhận trước khi sửa cả lô. Chỉ sửa khi ≥ 2/3 box mở thấy cùng một kiểu lỗi trên cùng class.
- Coi lô không có lỗi hàng loạt khi: mọi chỉ số mục 2 trong ngưỡng, và 3 box ngẫu nhiên có tối đa 1 lỗi lẻ không lặp kiểu (ghi phiếu lỗi TK, không kết luận L-*).
- Kết luận là lỗi hàng loạt khi: ≥ 1 chỉ số vượt ngưỡng và lệch rõ 5 lô còn lại, VÀ ≥ 2/3 box mở thấy cùng kiểu lỗi, trên class có đủ ≥ 5 box.
- Dừng mở thêm một lô khi đã kết luận được (có lỗi hoặc không). Phép sửa phải làm lại thì lấy lượt từ dự phòng chung; cả nhóm không vượt 40 lượt.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- (Chưa có thay đổi tại thời điểm soạn trước giờ lab.)
