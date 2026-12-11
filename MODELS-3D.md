# Mô hình 3D

KiCad đã xuất 260 mô hình từ 54 file nguồn. Đã đối chiếu đường dẫn và SHA-256 của từng file với PCB `f03b64325be02114f2ddd94293810642f82b7361d114ea1621d863ebb1078f66`. [Mặt trên PCB](previews/motor-3d-top.png) · [Danh mục model](verification/3d-model-audit.json) · [Khoảng cách giữa các model](verification/3d-spacing.json)

| Loại | Số vị trí |
|---|---:|
| library | 220 |
| supplier_model | 13 |
| bare_board_feature | 6 |
| dimensioned_simplified | 17 |
| supplier_family_model | 7 |
| illustrative | 3 |

P1 dùngCADđúngmãC2895039. P2–P8 dùngCADcùnghọBOOMELEHY, căn đúngchân; chưa chứng nhận tuyệt đối cùngOEMTGIC. Cácmodelđơn giản/minh họa không dùng đểchốt chiều cao vỏ. Không cònmoduleZK/trụ bắtvít trênPCB.

J3có sai khácoutlinevỏY0,52mm cầnthửlắp; H1chưa xác minhchiều cao mating. [HY](HY-CONNECTORS-3D.md) · [P1](P1-CONNECTOR.md) · [Khoảng cách](SPACING-CHECK.md).


SW1 đã đổi sang model minh họa chân gập, mặt bấm hướng ra cạnh trên bo. Chiều cao 15 mm chưa xác nhận; không phải model cơ khí hãng. J2 đã dịch nguyên footprint để mặt bích chạm cạnh bo. Xem [CONNECTOR-REVISION.md](CONNECTOR-REVISION.md).
