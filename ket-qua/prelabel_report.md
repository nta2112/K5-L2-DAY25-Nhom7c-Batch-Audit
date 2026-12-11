# Pre-label có tiết kiệm công không · Nhóm 7c

Người phụ trách: Duy Anh (P3) · Frame Day 24 đã đo: `s01f47` · Pre-label: `local/frame/t1_pp.json` (PointPillars, cấu hình `d14_110/best_config.json` từ repo Day 14 của An, trích từ `local/pp_L1.json` repo Day 24) · Bản CSV sau khi sửa: `../K5-L2-DAY24-Nhom7c-CuboidChain/ket-qua/snapshots/r2_L1_T.csv` (nhãn final vòng 2 của nhóm ở Day 24, dùng làm mốc "bạn sửa"; bước xử lý 10 box trong CVAT xác nhận lại tại lớp vì máy hiện tại chưa chạy CVAT) · lệnh: `python scripts/prelabel.py cost …`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 12 | 1 | 30 | 0 | 9,5 |
| pre-label → Day 24 v1 | 43 | 0 | 0 | 0 | 0,0 |
| bản bạn sửa → Day 24 v1 | 12 | 1 | 0 | 30 | 30,5 |

Vẽ mới toàn bộ tốn 1 × số box (13 box ở bản final). Sửa pre-label tốn 9,5 so với 13 nếu vẽ mới → tiết kiệm 27%. Nhưng pre-label vẽ thừa rất nhiều: 43 box, bản final chỉ giữ 13 (12 giữ nguyên, 1 sửa nhẹ chiều dài). Day 24 v1 (`r0_L1`) chính là pre-label thô chưa sửa, nên dòng 2 = 0.

Một lỗi `checks.py` bắt được: box p6 (Car) bị cờ E2 (`R_DAY`, đáy lệch mặt đất) — đúng loại lỗi sửa bằng cách chỉnh z. Một lỗi nó bỏ sót: model vẽ thừa 30 box ma điểm thấp (pp_score 0,22–0,68) bị xóa ở bản final; `checks.py` chỉ kiểm box có hình hợp lệ chứ không đếm được box thừa này (E6 chỉ bắt < 5 điểm).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s01f47 | p1 | Car | 0,970 | 1213 điểm trong box, giữ nguyên tọa độ/kích thước ở bản final (2,95; −8,69), không bị `checks.py` cờ |
| s01f47 | p3 | Car | 0,938 | Giữ nguyên ở bản final, không bị cờ lỗi nào |
| s01f47 | p4 | Car | 0,934 | Giữ nguyên ở bản final, không bị cờ lỗi nào |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s01f47 | p43 | Cyclist | 0,223 | Chỉ 29 điểm, bị xóa ở bản final — model vẽ thừa |
| s01f47 | p42 | Cyclist | 0,228 | Bị xóa ở bản final dù 99 điểm — khả năng box ma trên nền đường |
| s01f47 | p34 | Car | 0,275 | 13 điểm, bị xóa ở bản final; `checks.py` chỉ cờ E8 (occluded) chứ không bắt được box ma |

Tôi tin model ở Car gần, pp_score ≥ 0,85 vì 9/10 box đầu theo pp_id đều giữ nguyên hoặc sửa rất nhẹ ở bản final, và không phải thêm box nào ở vùng này. Tôi không tin model ở pp_score ≤ 0,30 hoặc box dưới 30 điểm: 30/43 box pre-label bị xóa khi đối chiếu bản final, tất cả đều thuộc nhóm điểm thấp này.
