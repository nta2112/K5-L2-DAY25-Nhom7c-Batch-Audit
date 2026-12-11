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

Chờ T7–T8 (công bố đáp án của Coach và phản biện). Điều đã thấy trước khi mở box: ngưỡng ban đầu trong kế hoạch quá chặt (cả 6 lô bị cờ, 15 cảnh báo) nên script_note đã hạ ngưỡng theo phân bố thật và chỉ còn 3 lô bị cờ; các class mẫu nhỏ (Pedestrian lo5, Bus/Truck lo2) chưa được script xét cấp lô. Quyết định Rework cho lo1/lo4/lo6 là trạng thái tạm trước khi sửa ở T4 — sau khi sửa và QC phải rà lại: lô nào sạch lỗi cả lô thì đổi Release, lỗi còn lặp thì giữ Rework, bằng chứng mơ hồ thì Hold kèm nguyên nhân gốc.
