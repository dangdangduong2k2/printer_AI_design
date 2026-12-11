# PCB máy in 120 × 115 mm · MOTOR-01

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

Đã khôi phục nhãn cho 11 net đầu in và 8 net Ethernet theo lựa chọn của người dùng. Bộ quy tắc hiện hành có 36 mã sau khi rút E11. [Xem schematic](schematic-preview.pdf) · [Bảng 36 quy tắc của bo](verification/pcb-rules-current.csv) · [Kết quả kiểm tra](result.md)

[Bản sửa theo report.md ngày 10/12/2026](SUA-THEO-REPORT.md) · [Ảnh đồng bốn lớp](previews/board-4-layers.png)

[Bản sửa RB_SET, G1_SET và G2_SET](CAM-BIEN-SET.md) · [Cận cảnh trước và sau](previews/RB-SET-truoc-sau.png)

[Rà soát và tối ưu toàn bo theo E08e](TOI-UU-TOAN-BO.md) · [Ảnh bốn lớp đồng](previews/board-4-layers.png)

[IO7 sau khi bỏ nhánh cụt](previews/IO7-truoc-sau.png) · [PCB hiện hành trên bốn lớp](previews/board-4-layers.png)

[Đường EN sau khi bỏ nhánh vòng](EN-RESET.md) · [Ảnh toàn bo trên 4 lớp](previews/board-4-layers.png)

[Thay đổi gần nhất ở nguồn RFID P1](P1-CONNECTOR.md#đồng-cấp-nguồn-và-đường-hồi-tại-p1) · [Bốn lớp đồng của PCB hiện tại](previews/board-4-layers.png)

[Kết quả sửa và rà lại 37 rule](RULE37-REPAIR.md) · [Ảnh cả bốn lớp](previews/board-4-layers.png)

Các mốc bên dưới ghi lại từng lần đi dây trước bản này.

Đã nắn cặp D+/D− từ cổng USB‑B qua D12/D13. [Ảnh trước và sau cùng số đo](USB-B-REVIEW.md)

[Rà soát đường mạch trên cả bốn lớp và hình đối chiếu](ROUTING-REVIEW.md)

Đã đi dây TB6600HG, đầu cắm motor P2, đường điều khiển trực tiếp từ ESP32-S3 và các chân chế độ của TCA9535. Toàn bo còn 217 kết nối chưa đi.

[Khối TB6600HG](MOTOR-ROUTING.md) · [Bốn lớp khối motor](previews/motor-4-layers.png) · [Bốn lớp toàn bo](previews/board-4-layers.png) · [DRC hiện hành](verification/motor-drc.json) · [Khôi phục PCB](routing-build/README.md)

## Mốc USB-01 · CH340X và ESP32-S3

Đã đi các khối nguồn, đầu in, Ethernet W5500 và cầu USB–UART CH340X tới ESP32-S3. R28 là 4,7 kΩ và R134 là 1 kΩ trong mạch nạp tự động. Toàn bo còn 282 kết nối chưa đi.

[Khối CH340X](CH340-ROUTING.md) · [Ảnh đủ bốn lớp](previews/ch340-4-layers.png) · [Toàn bo bốn lớp](previews/board-4-layers.png) · [Schematic hiện hành](schematic-preview.pdf) · [DRC hiện hành](verification/ch340-drc.json) · [Khôi phục PCB](routing-build/README.md)

## Mốc ETH-02 · Khối Ethernet W5500

Mở `schematic.kicad_pro` bằng KiCad. Bản PCB bốn lớp đã có đường nguồn, tín hiệu đầu in và Ethernet. Hai lỗ M3 và hàng cổng giữ vị trí đã chốt. P1 ở cạnh trái, dùng F-FPC1M12P-B310 để nối FFC tới module ZK ngoài bo.

[Báo cáo Ethernet và các điểm cần xác nhận](ETHERNET-ROUTING.md) · [Đường mạch đủ bốn lớp](previews/board-4-layers.png) · [Kiểm tra DRC](verification/ethernet-drc.json) · [Khôi phục PCB đúng phiên bản](routing-build/README.md)

[Bố trí cơ khí](PCB_LAYOUT.md) · [Mô hình 3D ở giai đoạn bố trí](pcb-previews/board-3d.png) · [Bản in 1:1 A4](pcb-previews/schematic_fit_check_1to1_A4.pdf) · [P1](P1-CONNECTOR.md) · [Khoảng cách](SPACING-CHECK.md) · [BOM](bom-current.csv)

---

# Project chính: một TCA9535 + TB6600HG + cảm biến digital

Bản hiện tại dùng **một U9 TCA9535PWR,16 I/O, địa chỉ0x26** để thay cả PCF8574 và TCA9534. Có11 I/O đang dùng và5 dự phòng. **PULSE/DIR vẫn nối trực tiếp ESP32 → TB6600HG**.

Mở `schematic.kicad_pro`. Project/PDF tổng có4 trang: trang chính, optical, motor, **ONE16-BIT IO EXPANDER**. Các linh kiện nối dây trực tiếp trong từng khối; liên kết qua trang dùng chân phân cấp.

- Bảng chân và firmware: [IO-SINGLE-TCA9535.md](IO-SINGLE-TCA9535.md).
- Dòng motor/đấu cuộn dây: [MOTOR-TB6600.md](MOTOR-TB6600.md).
- Tại lần cập nhật motor/I/O, ba trang motor, I/O và optical đạt ERC 0 lỗi, 0 cảnh báo. Kết quả ERC của phiên bản Ethernet nằm trong [báo cáo kiểm tra](verification/ethernet-erc.json).
- Bản motor/I/O khi đó có 265 vị trí, gồm 4 cảm biến ngoài bo và 11 trở DNP. Dòng motor thực tế còn chờ xác nhận.

Báo cáo lúc đổi sang TCA9535 nằm trong `verification/io-verification.json`. Các thư mục `before-*` lưu các mốc trước đó. Phần dưới mô tả cách đấu và hiệu chỉnh cảm biến.

---

# Schematic cảm biến digital — 08/12/2026

Mở `schematic.kicad_pro` bằng KiCad 10. Trang chính chứa khối **OPTICAL DIGITAL SENSORS**; mở khối này để xem mạch GAP1/GAP2/ribbon. `schematic-preview.pdf` hiện có bốn trang, `optical-digital.pdf` chỉ có mạch cảm biến. Đây là bản sửa từ project đã đổi RFID sang ZK-7180M; project trước vẫn được giữ riêng.

## Cấu hình đã thực hiện

| Kênh | Cảm biến ở ngoài bo chính | Đầu cắm cũ giữ lại | Tín hiệu về ESP32-S3 |
|---|---|---|---|
| GAP1 | LED TSAL4400 + phototransistor TEFT4300, đặt đối diện qua đường giấy | P7: HY2.0 2P phát; P8: HY2.0 2P thu | Gap1 → M1 chân 17, GPIO9 |
| GAP2 | ITR8307/TR8, thu phát chung, phản xạ | P5: HY2.0 4P | Gap2 → M1 chân 18, GPIO10 |
| Ribbon | ITR8307/TR8, thu phát chung, phản xạ | P6: HY2.0 3P | RB → M1 chân 4, GPIO4 |

TSAL4400/TEFT4300 là cặp tham chiếu được chọn cho GAP1 vì chưa có mã mắt thu/phát riêng của người dùng. Nếu dùng linh kiện khác, cần đối chiếu lại cực, bước sóng và dòng quang.

**Cảm biến không lắp trên bo chính.** D17/Q7/U16/U17 chỉ biểu diễn đầu cảm biến và dây nối ngoài; đã đặt `Exclude from board`. Bo chính chỉ chứa đầu cắm, mạch cấp LED, lọc và comparator. BOM có cột `Assembly` phân biệt `MAIN_BOARD` với `EXTERNAL_SENSOR`.

Mỗi kênh dùng TLV7031DBVR cấp 3,3 V, ngõ ra push-pull → điện trở 100 Ω → GPIO cũ. Ngõ vào đảo đọc mắt thu; ngõ không đảo nhận ngưỡng chỉnh bằng biến trở và hồi tiếp dương. Không cần ADC hoặc GPIO điều khiển LED bổ sung.

## Đấu dây: giữ số chân và vai trò đầu cắm cũ

ITR8307/TR8 có **chân 1 = K, 2 = A, 3 = C, 4 = E**. Số chân cảm biến và số chân đầu cắm là hai hệ riêng; đấu theo bảng, không nối 1–1 tùy ý.

| Đầu cắm bo chính | Chân | Nối ở đầu cảm biến ngoài |
|---|---:|---|
| P7 — GAP1 phát | 1 | K LED, GND |
| P7 | 2 | A LED, nguồn đã hạn dòng |
| P8 — GAP1 thu | 1 | E phototransistor, GND |
| P8 | 2 | C phototransistor, tín hiệu thu |
| P5 — GAP2 | 1 | ITR8307 chân 1, K |
| P5 | 2 | ITR8307 chân 4, E |
| P5 | 3 | ITR8307 chân 3, C |
| P5 | 4 | ITR8307 chân 2, A |
| P6 — ribbon | 1 | **Nối chung ITR8307 chân 1 (K) và chân 4 (E)** tại đầu cảm biến |
| P6 | 2 | ITR8307 chân 3, C |
| P6 | 3 | ITR8307 chân 2, A |

P6 vẫn là đầu **3 chân**, không đổi sang 4 chân. Có một thay đổi điện bên trong bo cần lưu ý: bản cũ đưa chân 1 về GND qua R41 và chân 3 thẳng +3.3; bản mới đưa chân 1 thẳng GND, chuyển R41 cùng biến trở hạn dòng sang nhánh cấp chân 3. Vì vậy chân 3 là **nguồn LED đã hạn dòng**, không dùng để cấp cho một module điện tử khác. Cách này giữ vai trò dây 1/2/3 và giúp emitter của mắt thu có mốc GND ổn định.

Với TSAL4400/TEFT4300, số chân trong symbol ngoài bo chỉ là số logic dùng cho dây nối: D17 1=K, 2=A; Q7 1=E, 2=C. Nhận diện cực vật lý theo bản vẽ hãng khi hàn, không suy số từ chiều nhìn.

P2–P8 đã gán HY2.0 đứng xuyên lỗ theo lựa chọn của người dùng và bản vẽ Thế Giới IC. Không đổi pinout dây cảm biến. P2–P8 đã có model HY cùng họ từ nhà cung cấp, căn đúng hàng chân. Offset vỏ/ngàm chưa chứng nhận giống hàng TGIC; courtyard bảo thủ được giữ nguyên. Xem MODELS-3D.md.

## Linh kiện xử lý và hiệu chỉnh

| Chức năng | GAP1 | GAP2 | Ribbon | Giá trị |
|---|---|---|---|---|
| Comparator | U13 | U14 | U15 | TLV7031DBVR, SOT-23-5 |
| Chỉnh ngưỡng | RV1 | RV2 | RV3 | Bourns 3386P-1-103LF, 10 kΩ |
| Chỉnh dòng LED | RV4 | RV5 | RV6 | Bourns 3386P-1-102LF, 1 kΩ |
| Hạn dòng LED cố định | R36 | R31 | R41 | 100 Ω, 0805, 1%, ≥0,125 W |
| Tải collector | R34 | R35 | R33 | 10 kΩ |
| Lọc tín hiệu | R100/C70 | R103/C71 | R106/C72 | 1 kΩ / 22 nF |
| Cách ly ngưỡng / hồi tiếp | R101/R102 | R104/R105 | R107/R108 | 22 kΩ / 1 MΩ, 1% |
| Nối GPIO | R37 | R32 | R38 | 100 Ω |
| Tụ sát nguồn comparator | C67 | C66 | C65 | 100 nF |

### Điện trở dán thay biến trở sau khi tune

Đã thêm **9 vị trí điện trở 0805**, đấu vào đúng các nút của biến trở, mặc định **DNP** (không lắp). Giá trị `TUNE` là chỗ để điền giá trị sau hiệu chỉnh, không phải trị số để mua hoặc lắp ngay. Footprint được giữ trên bo khi triển khai PCB.

| Kênh | Biến trở cầu phân áp | Điện trở trên: +3.3 → SET | Điện trở dưới: SET → GND | Biến trở nối tiếp LED | Một điện trở thay thế |
|---|---|---|---|---|---|
| GAP1 | RV1 | R109 | R110 | RV4 | R111 |
| GAP2 | RV2 | R112 | R113 | RV5 | R114 |
| Ribbon | RV3 | R115 | R116 | RV6 | R117 |

**Khi tune:** lắp RV1–RV6, bỏ trống R109–R117. Sau khi tune xong từng vị trí, tắt nguồn, giữ nguyên vị trí núm và tháo biến trở khỏi mạch trước khi đo ohm để tránh ảnh hưởng của đường song song.

- Với RV1/RV2/RV3: đo chân **1–2** để chọn điện trở trên, đo **2–3** để chọn điện trở dưới. Dùng hai giá trị gần số đo, dung sai 1%; tổng sẽ gần điện trở thực của biến trở 10 kΩ. Giữ cả giá trị tuyệt đối và tỷ lệ, vì trở kháng nguồn ngưỡng ảnh hưởng tới hysteresis. Không chỉ lấy cùng tỷ lệ rồi tăng/giảm cả hai tùy ý.
- Với RV4/RV5/RV6: đo giữa chân **1** và nhóm chân **2+3** đang nối chung; thay bằng một điện trở R111/R114/R117 tương ứng, 0805, 1%, công suất ≥0,125 W. Giá trị này chỉ thay phần biến trở; **giữ R36/R31/R41 = 100 Ω** hạn dòng cố định.
- Mỗi vị trí chỉ lắp **biến trở hoặc bộ điện trở thay thế**, không lắp cả hai. Trong bản lắp cố định, đánh dấu biến trở đã tháo là DNP, bỏ DNP cho điện trở thay thế và cập nhật Value/MPN trong schematic/BOM.
- Sau khi lắp điện trở chuẩn gần nhất, đo và chạy thử lại hai trạng thái giấy/ribbon ở tốc độ thực. Sai số trị số có thể làm lệch ngưỡng hoặc dòng LED; chưa có giá trị đo nên chưa thể chốt số ohm cụ thể.

`sensor-bom.csv` có cột `DNP`, `Assembly_Option`, `Replaces` và `Replace_With`. Có thể ghi kết quả đo vào `fixed-resistor-tuning.csv` trước khi cập nhật giá trị linh kiện.

TLV7031DBVR đúng biến thể NW có pin 1 OUT, 2 V−, 3 IN+, 4 IN−, 5 V+. Không thay bằng biến thể S/L khác pinout hoặc TLV7041 ngõ ra open-drain mà không sửa thiết kế.

1. Đấu đúng dây khi chưa cấp nguồn. Đặt biến trở LED ở điện trở lớn nhất; wiper đã nối với đầu cuối để giảm nguy cơ mất hạn dòng khi tiếp xúc wiper hở.
2. Lắp mắt ở vị trí cơ khí thật, dùng đúng giấy, liner và ribbon dự kiến. GAP1 đặt thu/phát đối diện; GAP2/ribbon đặt cùng phía nhìn bề mặt phản xạ.
3. Đo điện áp `G1_SENSE`, `G2_SENSE`, `RB_SENSE` khi có và không có vật liệu cần phân biệt. Chỉnh dòng LED để hai trạng thái tách rõ và tránh bão hòa mắt thu. Ở 3,3 V, Vf LED khoảng 1,2 V, dải dòng danh định khoảng 1,9–21 mA; dòng thực phụ thuộc Vf và dung sai.
4. Chỉnh RV1/RV2/RV3 để ngưỡng ở giữa hai mức đo được. Hysteresis hồi tiếp ngoài khoảng 71–79 mV danh định, cộng hysteresis nội của IC; chênh lệch hai trạng thái phải đủ lớn hơn dải này và nhiễu thực tế.
5. Kiểm tra cả hai chiều di chuyển qua mép nhãn/ribbon. Ngõ ra **HIGH khi nhận nhiều sáng hơn, LOW khi ít sáng hơn**. Gán trạng thái giấy/gap/ribbon trong firmware dựa trên phép thử thực tế; phản xạ không bảo đảm cực tính giống xuyên giấy.
6. GPIO9/10/4 cấu hình input digital, không bật ADC và không cần pull-up ngoài. Bỏ qua giai đoạn khởi động/ổn định quang ban đầu. Khi chạy 60 mm/s, thử gap nhỏ nhất và kiểm tra không bỏ sót hoặc phát nhiều cạnh.

Hằng số RC phía thu khi tối là `(10k + 1k) × 22nF = 242 µs` danh định; tương đương 0,0145 mm di chuyển ở 60 mm/s cho một hằng số thời gian. Đây không phải độ chính xác phát hiện hay thời gian đáp ứng toàn hệ thống. Ví dụ gap dài 1 mm đi qua trong 16,7 ms; gap nhỏ nhất thực tế chưa được cung cấp. Đáp ứng còn phụ thuộc mắt quang, độ bão hòa, vị trí ngưỡng và cơ khí.

GAP1 xuyên giấy là kênh chính để phân biệt lớp nhãn/liner. ITR8307 là cảm biến phản xạ: GAP2/ribbon chỉ phân biệt được khi hai trạng thái có đủ tương phản ở 940 nm; cần thử vật liệu thật, khoảng cách, mặt nền và ánh sáng môi trường. Mạch digital không tự tạo tương phản quang nếu vật liệu không có.

## Kết quả kiểm tra tại mốc chuyển mạch cảm biến

- KiCad 10.0.6 đã xuất netlist, PDF và chạy ERC. Trang cảm biến: **0 lỗi, 0 cảnh báo**.
- Kiểm tra đủ 122 chân của 50 linh kiện trên trang mới; xác nhận GPIO, hồi tiếp, đầu cắm, 9 điện trở DNP và cờ loại cảm biến khỏi PCB.
- Giữ nguyên kết nối, giá trị và footprint của 197 linh kiện ngoài phần sửa; giữ 1.509 đối tượng của trang gốc, gồm khối RFID. Hai đường phân khối được thu ngắn để đặt trang con.
- Kết quả lịch sử trước khi đổi motor/I/O (không phải bản hiện tại): toàn project có 247 vị trí linh kiện: 243 thuộc bo chính (gồm 9 điện trở DNP), 4 là cảm biến ngoài. Bản tune lắp 234 linh kiện trên bo; sau khi thay đủ 6 biến trở bằng 9 điện trở sẽ lắp 237 linh kiện trên bo. Còn **35 lỗi và 1.172 cảnh báo ERC từ sơ đồ gốc**; trước sửa là 35 lỗi, 1.237 cảnh báo. Không coi toàn project là ERC sạch.
- Tại mốc này còn 19 footprint cần đối chiếu, gồm bốn đầu HY2.0 cảm biến. Phần đầu nối P2–P8 đã cập nhật ở mốc chọn HY2.0 đứng. Footprint ITR8307 trong thư viện là tham chiếu cho đầu quang ngoài.
- Thử phần cứng còn cần đo nguồn 3,3 V khi LED hoạt động, nhiễu từ motor/đầu in và thời gian phát hiện thực.
- Phần RFID giữ nguyên bản trước, bao gồm vấn đề chưa xác nhận cơ khí P1 và ngân sách nguồn cho ZK-7180M. Xem ghi chú lịch sử trong `verification/rfid-baseline/`.

`sensor-bom.csv` lưu BOM phần cảm biến. `verification/erc.json` và `verification/sensor-verification.json` lưu kiểm tra tại mốc đó. `verification/rfid-baseline/` lưu mốc RFID ban đầu.

## Tài liệu đối chiếu

- [TI TLV7031/TLV7041 — pinout, nguồn, ngõ ra và hysteresis](https://www.ti.com/lit/ds/symlink/tlv7031.pdf)
- [Everlight ITR8307/TR8 — loại phản xạ, cực và đặc tính quang](https://www.everlighteurope.com/custom/files/datasheets/DRX-0000319.pdf)
- [Vishay TSAL4400 — LED IR](https://www.vishay.com/docs/81006/tsal4400.pdf)
- [Vishay TEFT4300 — mắt thu và cặp phát phù hợp](https://www.vishay.com/docs/81549/teft4300.pdf)
- [Bourns 3386 — biến trở hiện tại](https://www.bourns.com/docs/product-datasheets/3386.pdf)

Chân địa chỉ U9: R13110 kΩ kéo A0 xuống GND; R132/R13310 kΩ kéo A1/A2 lên3,3 V. Địa chỉ I²C vẫn0x26.


Vị trí R57/U5 và lần chỉnh chữ trên bo được ghi trong [báo cáo overlay](OVERLAY.md).


Xem [cơ khí DB9 và mặt bấm SW1](CONNECTOR-REVISION.md) và [đánh giá placement trước khi đi dây](ROUTING-READINESS.md).

## Mốc đi dây đầu in trước khi thêm Ethernet

Hình và số đo của lần đi dây đầu in nằm trong [báo cáo đầu in](PRINTER-ROUTING.md) và [hình theo lớp tại mốc đó](previews/printer-routing.png). Hình bốn lớp ở đầu tài liệu thể hiện bản PCB sau khi thêm Ethernet.

Cụm via nguồn vào và ra Q1 ở mốc duyệt được ghi trong `previews/q1-power-vias.png` và `verification/q1-via-copper.json`.
