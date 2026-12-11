# Khoảng cách linh kiện sau khi đi dây TB6600HG

KiCad xuất 260 thân linh kiện. Khi so 33670 cặp hộp bao XYZ, số cặp chồng lấn là 0. Cặp có khoảng cách nhỏ nhất là D12 và D13 với 0.551 mm. Dữ liệu dùng kích thước danh nghĩa của model, chưa tính dung sai và khoảng thao tác lắp ráp. [Bảng khoảng cách](verification/3d-spacing.json) · [Danh mục model](MODELS-3D.md)

## Lịch sử ở mốc bố trí linh kiện

PCBhiện tại120×115mm, khôngphầnnhô/modulemount. Kiểmtra257model3D xuấtbằngKiCadnative(bao gồm chuyểnSTEPsangmesh), lấyhộpbaoXYZ phầnthân phía trênPCB. **Không có cặp hộpbao thânmodel chồng nhau.** Kiểmtra courtyard, mépPCB vàvùng đầu vít cũng không cóva chạm.

Đã nới C35/C58 vàR43 sang trái1,3mm; R12lên1mm. Khoảngcách hộpbao3D sau sửa:

| Cặp linh kiện | Khoảng cách theo model |
|---|---:|
|C35–H1|2.00mm|
|C58–H1|2.00mm|
|R11–R12|1.80mm|
|RV1–RV4|1.47mm|
|RV4–RV2|1.47mm|
|PUSB1–JDC1|3.48mm|

P1đặt cạnhtrái, miệngcắm quayrangoài; bênngoài mépbo không có linhkiện cảnđườngcáp. Có7cặpSMD/đầu cắm có khoảnghộpbao dưới1mm, nhỏnhất~0,60mm(Q6–R76); khôngchồngnhau, các linhkiện phụ nằm gầnICtheomạch. Danhsách ở `verification/3d-spacing.json`.

Đây làkiểmtra modelhiện có, không phải môphỏnglắpráp đầyđủ. ModelHY làCADcùnghọ, một sốmodelđơn giản; chưa có vỏmáy, cáp, đầu cắmđối, tản nhiệtTB6600 hoặc chiều cao matingH1được xác nhận. Cần đốichiếu linhkiện thực vàbảnin1:1 trướcchốt sảnxuất.

DRCnativekhông phát sinhloại lỗi mới: vẫn34lỗi/14cảnh báo từfootprintcũ;499kết nối chưa đi dây. Khôngđổi ruleđểchelỗi.


Cập nhật overlay và vị trí R57/U5: xem [OVERLAY.md](OVERLAY.md). Kiểm tra hiện tại còn 34 lỗi điện/cơ khí và 2 cảnh báo padstack từ trước; không còn cảnh báo silkscreen.


Cập nhật DB9/mặt bấm SW1: [chi tiết cơ khí](CONNECTOR-REVISION.md). **Placement điện chưa đạt để chốt routing**: [các điểm phải sửa](ROUTING-READINESS.md).
