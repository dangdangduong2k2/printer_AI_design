# Kết quả bàn giao ngày 11/12/2026

[Gerber](fab/3cbe6ead6b32/Printer-Gerber.zip) · [BOM JLC](fab/3cbe6ead6b32/Printer-BOM-JLC.csv) · [PNP JLC](fab/3cbe6ead6b32/Printer-CPL-JLC.csv) · [DRC](fab/3cbe6ead6b32/DRC.json)

**PCB hiện hành `3cbe6ead6b32`.** Cả 6 hành lang nguồn đạt bề rộng đã duyệt. Phủ đồng hội tụ, hai lần DRC sạch. [Báo cáo sửa nguồn](RAIL-REPAIR.md) · [Gerber hiện hành](fab/3cbe6ead6b32/Printer-Gerber.zip) · [Ảnh 4 lớp](previews/board-4-layers.png).

## Lần bàn giao trước

**PCB phiên bản trước `336052884683`**. Đã dọn 6 mảng GND trên F.Cu, gồm 4 ở khối motor, 1 bên trái M1 và 1 cạnh R42, tổng 157,73 mm². Giữ vùng GND nối pad 41 của M1. Đã kiểm đường hồi của 35 net gần vùng sửa sau khi phủ. Phép đo polygon nguồn trên cả bản đầu và bản sau ghi nhận hai hành lang dưới mức đã duyệt: +24 B.Cu khoảng 0,60/2 mm và +5 In2.Cu khoảng 4,42/5 mm. [Số đo nguồn](verification/local-ground-336052884683/rail-comparison.json). DRC có 0 vi phạm, 0 kết nối hở và 0 sai khác schematic–PCB. Hai lần phủ cho cùng SHA-256. KiCad báo chưa hội tụ sau 8 vòng. [Gerber hiện hành](fab/336052884683/Printer-Gerber.zip) · [DRC khi xuất](fab/336052884683/DRC.json). [So sánh](previews/motor-m1-r42.png) · [Ảnh 4 lớp](previews/board-4-layers.png) · [Kết quả E03](verification/local-ground-336052884683/E03-confirmed.json) · [DRC](verification/local-ground-336052884683/DRC.json).

## Lần bàn giao trước

**PCB phiên bản trước `b3189af9af30`**. Đã dọn mảng GND 36,70 mm² trên F.Cu cạnh B1 từ bản người dùng lưu `a39e8ce34304`. Giữ bốn via GND. Đã kiểm đường hồi của 10 net gần vùng sửa trước và sau. DRC có 0 vi phạm, 0 kết nối hở và 0 sai khác schematic–PCB. Hai lần phủ cho cùng SHA-256. KiCad báo chưa hội tụ sau 8 vòng. Gerber đã xuất trước lần sửa này. [So sánh](previews/b1-ground-detail.png) · [Ảnh 4 lớp](previews/board-4-layers.png) · [Kết quả E03](verification/local-ground-b3189af9af30/E03-after.json) · [DRC](verification/local-ground-b3189af9af30/DRC.json).

## Lần bàn giao trước

**PCB phiên bản trước `ec028ba2b981`**. Đã dọn 3 mảng GND trên F.Cu cạnh U2, R42 và U3.13, tổng 79,28 mm². Pad xuyên lỗ U3.13 vẫn tiếp xúc GND trên In1.Cu, In2.Cu và B.Cu. Đạt E03 cho 22/22 net tín hiệu trong phạm vi rà. Phép quét mở rộng có kết quả 33/35 cả trước lẫn sau. Hai net tải/nguồn A2 và VREG_5V còn vị trí chưa đủ bằng chứng theo phép quét này. Đủ 6/6 hành lang nguồn, 177 pad GND cùng cụm. DRC có 0 vi phạm, 0 kết nối hở và 0 sai khác schematic–PCB. Hai lần phủ cho cùng SHA-256. KiCad báo chưa hội tụ sau 8 vòng. Gerber đã xuất trước lần sửa này. [So sánh](previews/three-ground-detail.png) · [Ảnh 4 lớp](previews/board-4-layers.png) · [Kết quả E03](verification/local-ground-ec028ba2b981/E03-after.json) · [DRC](verification/local-ground-ec028ba2b981/DRC.json).

## Lần bàn giao trước

**PCB phiên bản trước `09875c8ed76e`**. Đã dọn 5 mảng GND trên F.Cu cạnh R118 và R126–R130, tổng 62,78 mm². Các via GND vẫn nối lớp trong. Đã kiểm đường hồi E03 của 20 net gần vùng sửa trước và sau. DRC có 0 vi phạm, 0 kết nối hở và 0 sai khác schematic–PCB. Hai lần phủ cho cùng SHA-256. KiCad báo chưa hội tụ sau 8 vòng. Gerber đã xuất trước lần sửa này. [So sánh](previews/motor-ground-detail.png) · [Ảnh 4 lớp](previews/board-4-layers.png) · [Kết quả E03](verification/local-ground-09875c8ed76e/E03-after.json) · [DRC](verification/local-ground-09875c8ed76e/DRC.json).

## Lần bàn giao trước

**PCB phiên bản trước `e63d6de97d5f`**. Đã phủ lại toàn bộ vùng đồng trên bản người dùng lưu `e18df5bcb7bf`. Hai lần phủ cho cùng SHA-256. KiCad báo đạt giới hạn 8 vòng lặp. DRC mỗi lần có 0 vi phạm, 0 kết nối hở và 0 sai khác schematic–PCB. [DRC](verification/refill-e63d6de97d5f/DRC.json) · [Ảnh bốn lớp](previews/board-4-layers.png). Gerber đã xuất trước lần phủ này.

## Kết quả của phiên bản trước

**PCB phiên bản trước `1dd7e38f1314`.** Đã sửa và rà E05, E05a, E08e, E13. 29/36 quy tắc đạt, 6 mục bỏ qua theo quyết định của người dùng, chỉ còn E12 cần xác minh. [Báo cáo kiểm trên PCB](RA-4-RULE.md) · [Bảng cần xác minh](CAN-XAC-MINH.md) · [Ảnh bốn lớp](previews/board-4-layers.png). [Kiểm tra IO0 và IO6 sau khi đổ đồng](IO0-IO6.md). [Cập nhật mặt top, overlay và Gerber](TOP-GND-OVERLAY.md).

## Lần cập nhật schematic trước đó

Đã khôi phục nhãn cho 11 net đầu in và 8 net Ethernet theo lựa chọn của người dùng. Bộ quy tắc hiện hành có 36 mã sau khi rút E11.

KiCad 10.0.6 xuất cùng danh sách 268 linh kiện, 218 net và 821 chân nối trước và sau khi sửa. ERC trên 4 sheet, DRC, số kết nối hở và số sai khác schematic–PCB đều bằng 0 theo cấu hình dự án. SHA-256 của PCB là `f7afc61f8cc6e4e20688c2ad2301481cd60d9319889096f43dc65b6d5f73356a`.

[Schematic PDF](schematic-preview.pdf) · [Dữ liệu đối chiếu](verification/schematic-net-labels.json) · [Bộ quy tắc chung](PCB_RULES.md) · [Bảng kiểm theo phiên bản](verification/pcb-rules-current.csv)
