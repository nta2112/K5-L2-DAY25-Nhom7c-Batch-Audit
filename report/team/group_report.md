# Báo cáo nhóm · Day 25

- Mã nhóm: 7c · Lớp/level: K5-L2
- Phân công: xem [TEAM.md](../../TEAM.md) — P1 An (hướng dẫn/quyết định), P2 Việt Anh (script), P3 Duy Anh (nhật ký), P4 Phong (QC/slide, ủy quyền cho An làm nốt khi bận)
- Mẫu: đây là bản tổng hợp soạn trước giờ lab từ `batch_report.json` của Việt Anh; các mục chờ T4/T6 được đánh dấu rõ, cập nhật trước khi khóa `lock-d25`.

## Bảng 6 batch: chẩn đoán ban đầu, phép sửa giữ lại, kết quả QC, quyết định

| Batch | Chẩn đoán ban đầu (`batch_report.json`) | Phép sửa giữ lại (`fix_log.csv`) | Kết quả QC (`qc.csv`) | Quyết định (`diagnosis.json`) |
|---|---|---|---|---|
| lo1 | L-XY: điểm trong footprint Car 0,51 (n=123), Cyclist 0,22 (n=69) | Chưa sửa — chờ đo dx/dy ở T4 vòng 2 | Chưa rút mẫu (T6) | Rework (tạm, theo trạng thái hiện tại) |
| lo2 | Không cảnh báo cấp lô | Không sửa | Chưa rút mẫu | Release (tạm) |
| lo3 | Không cảnh báo cấp lô; Cyclist quay ngược 0,41 dưới ngưỡng | Không sửa | Chưa rút mẫu | Release (tạm) |
| lo4 | L-SIZE: trung vị Car 3,54 × 1,49 × 1,27 m ngoài Bảng 4.3, 0/135 trong bảng | Chưa sửa — chờ phóng scale ở T4 | Chưa rút mẫu | Rework (tạm) |
| lo5 | Không cảnh báo trên class đủ mẫu; Pedestrian n=10 dính E2 7/10 | Không sửa | Chưa rút mẫu | Release (tạm) |
| lo6 | L-Z: đáy − mặt đất Car +0,52 m (n=117), Cyclist +0,55 m (n=56); E2 Car 0,71 | Chưa sửa — chờ dịch dz ở T4 | Chưa rút mẫu | Rework (tạm) |

## Dẫn chứng trong thư mục bài nộp

- Kế hoạch và ngân sách: [ket-qua/audit_plan.md](../../ket-qua/audit_plan.md)
- Đo mốc đối chiếu T1: [ket-qua/prelabel_report.md](../../ket-qua/prelabel_report.md)
- Script đo cả lô: [src/batch_checks.py](../../src/batch_checks.py), [ket-qua/batch_report.json](../../ket-qua/batch_report.json), [ket-qua/flags.csv](../../ket-qua/flags.csv), ghi chú [ket-qua/script_note.md](../../ket-qua/script_note.md)
- Nhật ký mở box và sửa: [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv), [ket-qua/fix_log.csv](../../ket-qua/fix_log.csv)
- Báo cáo lỗi model: [ket-qua/model_defect_report.md](../../ket-qua/model_defect_report.md), phiếu [ket-qua/tickets/](../../ket-qua/tickets/)
- Quyết định và QC: [ket-qua/decision.md](../../ket-qua/decision.md), [ket-qua/diagnosis.json](../../ket-qua/diagnosis.json), [ket-qua/qc.csv](../../ket-qua/qc.csv)
- Slide: [ket-qua/present.pdf](../../ket-qua/present.pdf)

## Kết luận sau phản biện và điều nhóm bỏ sót

Cập nhật trước khi nộp: cả 6 lô quyết **Release**. Ba lô bị cờ đã sửa ở T4 — lo1 dịch (−0,4; +0,4) kèm dz Cyclist −0,15, lo4 phóng Car 1,16/1,17/1,18 (giữ đáy), lo6 dịch dz −0,53 — và `batch_report_sau_sua.json` không còn cờ lo1/lo4; lo6 chỉ còn cờ `share_E2` Cyclist 0,61 trong khi trung vị độ lệch đã về giữa phân bố lô sạch, nên nhóm giữ Release theo luật README và ghi rõ lý do trong `decision.md`. QC 60 box (seed `7c`): mỗi lô ≥ 8 box, lỗi còn lại là lỗi lẻ (E2 rải rác), không lặp theo mã trên > 30% mẫu lô nào — khớp phán quyết của `qc_sample.py summary`. Ngân sách mở box đã dùng 15/40 lượt đo (ghi trong `audit_log.csv`, đo bằng script trên point cloud vì máy chưa chạy CVAT; cần xác nhận trực quan bằng mắt trong CVAT nếu Coach yêu cầu).

Điều nhóm bỏ sót/đã thấy muộn: (1) ngưỡng kế hoạch ban đầu quá chặt khiến cả 6 lô bị cờ — phải hiệu chỉnh theo phân bố thật mới tách được 3 lô lỗi; (2) class mẫu nhỏ (Pedestrian lo5 n=10, Truck/Bus lo2) không được xét cấp lô; (3) Cyclist quay ngược ở lo3 (0,41) và lo6 (0,37) nằm dưới ngưỡng và chưa xem camera — LiDAR đối xứng không phân biệt được đầu–đuôi. Nếu đáp án của Coach ở T7 cho thấy một lô còn hỏng, nhóm sẽ đổi quyết định bằng `verdict_revised.json` kèm bằng chứng và chấp nhận trừ 1 điểm ở mục Quyết định/QC theo rubric.
