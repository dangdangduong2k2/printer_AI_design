# Ethernet W5500 · bản ETH-02

Các số đo và hình minh họa bên dưới ghi nhận mốc đi dây của khối. Đường mạch đã chỉnh sau mốc này có trong [bản rà soát bốn lớp](ROUTING-REVIEW.md).

Khối W5500 đã nối đủ TX/RX tới MagJack HanRun HR911105A, SPI tới ESP32, RESET, IRQ, hai LED LINK/ACT, thạch anh và mạng phân cực. KiCad xác nhận 30 net trong phạm vi kiểm tra mỗi net liền một nhóm pad. Bản mạch hiện dùng stackup JLCPCB bốn lớp, dày danh định 1,6 mm.

[So sánh trước và sau tại RX và R71](previews/ethernet-rx-tx-before-after.png) · [Hình khối Ethernet trên bốn lớp](previews/ethernet-4-layers.png) · [Chi tiết TX/RX](previews/ethernet-mdi.png) · [Toàn bo bốn lớp](previews/board-4-layers.png)

## Các cặp từ PHY tới jack

| Cặp | Ánh xạ | Chiều dài nhánh + / nhánh − | Độ lệch trong cặp | Via |
|---|---|---:|---:|---:|
| TX | U12.2 → J4.1 (+), U12.1 → J4.2 (−) | 16,762 / 16,762 mm | < 0,001 mm | 0 |
| RX | U12.6 → C36 → J4.3 (+), U12.5 → C30 → J4.6 (−) | 17,754 / 17,699 mm | 0,055 mm | 0 |

ETH-02 bỏ đoạn RX− gấp ngược ở U12.5 và đưa cả hai nhánh RX ra khỏi IC theo cùng hướng trước khi tách về C36/C30. C30 dịch sang phải 1,990 mm và R60 sang trái 2,100 mm để đổi chỗ trong cụm. R67 dịch trái 0,366 mm. Cặp TX đi xuyên tâm pad tín hiệu R71.1 và R67.2, với hai vai vát ở mỗi đầu pad.

Cả bốn đường đi trên F.Cu và đổi hướng 45°. Số đo theo tim đường từ tâm pad đến tâm pad. RX tính cả khoảng cách 1,90 mm giữa hai pad của mỗi tụ ghép. Chiều dài trong bảng tính trên đường từ PHY tới jack. Nhánh rẽ dẫn tới điện trở phân cực nằm ngoài đường này được loại khỏi phép cộng. Khoảng hở đồng nhỏ nhất giữa hai cặp TX và RX là **0,523 mm** sau refill, tính cả pad và phần đồng vát.

Đoạn đi cặp dùng bề rộng 0,215 mm và khe danh định 0,200 mm. Tổng đoạn song song có khe từ 0,185 đến 0,254 mm là **7,587 mm ở TX** và **5,659 mm ở RX**. Hai dây tách ra quanh các chân W5500, tụ 0805, mạng 49,9 Ω và chân xuyên lỗ của jack. Các khoảng hở dưới 0,508 mm giữa đồng MDI và pad khác của jack gồm J4.4 0,203 mm, J4.5 0,223 mm, J4.7 0,412 mm, J4.8 0,223 mm. ETH-02 từng ghi 0,743 mm giữa EXRES1 và RX+. Bản đo trước đợt sửa 37 quy tắc cho 0,4855 mm. Khi kiểm bo hiện hành, dùng [số đo theo phiên bản PCB](verification/rule37-repair.json). Khoảng hở từ nhánh RX+ đến pad nguồn C17.2 đã đạt 0,582 mm. [Hướng dẫn layout WIZnet](https://docs.wiznet.io/Design-Guide/hardware_design_guide)

## Trở kháng và đường hồi

Stackup đã chọn là **JLC04161H-7628**, đồng mặt ngoài 35 µm và điện môi F.Cu–In1.Cu dày 0,2104 mm, Dk 4,4. Mô hình vi sai tĩnh điện hai chiều, có solder mask, ước tính **100,4 Ω** trên tiết diện đều có GND bên dưới. Khi đặt gia công, chọn *controlled impedance*, ghi mục tiêu **100 Ω vi sai** và xác nhận W/S với JLCPCB theo stackup thực tế. Coupon/TDR xác nhận kết quả chế tạo. [Stackup và trở kháng JLCPCB](https://jlcpcb.com/impedance)

In1.Cu nối các chân AGND/GND của U12, vỏ thạch anh, tụ lọc và bộ ổn áp với pad GND M1.41 của ESP32. Vùng cấm đổ đồng dưới thân J4 áp dụng cả bốn lớp, kiểm tra diện tích đồng GND/nguồn đã đổ trong vùng bằng 0 trên từng lớp. Ở sát lối vào jack, khoảng cách ly vỏ tạo hai đoạn RX dài khoảng 0,714 và 0,209 mm nằm ngoài hình chiếu của GND. Shield J4.8/SH1/SH2 dùng net ETH_CHASSIS và nối sang GND qua C73 1 nF/2 kV.

SCLK dài 26,77 mm, dùng hai via. Đoạn B.Cu dài 17,85 mm có 16,85 mm nằm trên GND của In2.Cu. Phần hở là khoảng cách điện quanh các via chuyển lớp. Đã thêm via GND nối các lớp tham chiếu. Với CS, MISO, MOSI, IRQ và RESET, các đoạn trống GND lân cận, lớn nhất theo thứ tự khoảng 2,00 / 2,31 / 3,94 / 5,80 / 4,21 mm, được ghi theo từng lớp. Tốc độ SPI vận hành cần được kiểm thử trên bo. [Hình chiếu đường hồi đã đo](verification/ethernet-reference.json)

## Những thay đổi để lắp đúng linh kiện

| Vị trí | Linh kiện trên bản này | Chức năng |
|---|---|---|
| C39 / C37 | 22 nF / 10 nF | Lọc hai chân giữa TXCT / RXCT của biến áp |
| C30 / C36 | 6,8 nF | Ghép nối tiếp hai nhánh thu |
| R60, R62, R67, R71 | 49,9 Ω, 1% | Phân cực và kết cuối các cặp tín hiệu |
| R68 / R61 | 10 Ω, 1% / 12,4 kΩ, 1% | Cấp TXCT / đặt dòng chuẩn cho EXRES1 |
| L4 / C74 | Fenghua CBG201209U101T, 100 Ω tại 100 MHz / 10 µF | Lọc nguồn analog, tụ nằm ngay phía 3.3VA sau hạt ferrite |
| C73 | KEMET C1812C102JGGACTU, 1 nF/2 kV, C0G | Ghép vỏ jack với GND hệ thống |
| U5 | Abracon ABM8-25.000MHZ-D2Y-T, JLCPCB C179643 | Thạch anh 25 MHz, tải 18 pF, ±20 ppm ban đầu, chân 1/3 dao động và chân 2/4 nối GND |

BOM ban đầu ghi U5 là XXACBCNANF-25MHZ có tải 8 pF. Bản này chọn thạch anh tải 18 pF theo datasheet W5500. R57 1 MΩ nằm trước U5 theo chiều xem bo. Đường từ W5500 đến hai chân dao động dài 8,60 mm và 4,84 mm trên F.Cu. C29/C32 22 pF là giá trị lắp thử. Cặp 22 pF cho 11 pF nối tiếp trước khi cộng điện dung ký sinh. Cần đo tần số và khả năng khởi động để chốt giá trị lắp hàng loạt. [Datasheet W5500](https://docs.wiznet.io/assets/files/W5500_ds_v110e-226ffec190c588b69f88d629789585e1.pdf) · [Datasheet Abracon](https://abracon.com/Resonators/abm8.pdf) · [Sơ đồ tham chiếu có MagJack](datasheets/W5500-ethernet-MagJack.pdf)

Ba chân PMODE kéo lên 3,3 V qua R54/R56/R58, chọn tự thương lượng 10/100 Mb/s. Chân 23 qua R72 0 Ω xuống GND. Chân TOCAP U12.20 nối C41 4,7 µF. Chân 1V2O U12.22 nối C40 10 nF. Đã kiểm tra 19 pad của rail analog và 11 pad của rail digital nối thành hai nhóm riêng qua L4. Ba đường tín hiệu đầu in IO38, IO6 và IO42 đã được dời để chừa hành lang PHY–jack. Sáu hành lang cấp nguồn đã duyệt vẫn liên tục theo phép đo bề rộng. [Số đo nguồn và thạch anh](verification/ethernet-power-and-crystal.json)

## Kiểm tra KiCad

DRC sau khi nạp lại file và refill cả bốn lớp còn **34 lỗi và 2 cảnh báo** kế thừa về footprint/pad. Đối chiếu từng mục DRC và đối chiếu schematic với ETH-01 cho kết quả giống nhau. KiCad cũng ghi nhận cùng nhóm pad kết nối trên cả 218 net của hai bản. Bốn cảnh báo đối chiếu schematic–PCB là thuộc tính BOM cũ của TP1–TP4. Toàn bo còn **317 kết nối chưa đi**, trước bước Ethernet là 387. ERC toàn project còn 33 lỗi và 935 cảnh báo, trước đó là 33 và 967. Khâu xác nhận trên bo mẫu gồm link 10/100 Mb/s, truyền nhận hai chiều qua cáp, clock 25 MHz và ESD tại jack. [DRC](verification/ethernet-drc.json) · [ERC](verification/ethernet-erc.json) · [Kết nối đã đối chiếu](verification/ethernet-routing.json)

## Kiểm tra cơ khí

Đường bao bo là 120 × 115 mm. Cả 265 footprint nằm trên F.Cu. Đã sửa 196 đường dẫn model bị lặp trong bản cũ. KiCad xuất được 259 mô hình, tương ứng 54 file. Bốn test point và hai lỗ bắt vít dùng hình học trực tiếp của PCB. Kiểm tra 33.411 cặp hộp bao mô hình cho thấy đủ khoảng hở. C29 cách IC2 khoảng 0,725 mm, R62 cách J4 khoảng 0,775 mm và C17 cách R61 khoảng 0,825 mm. Đây là khoảng cách theo mô hình trong project. [Chi tiết đo cơ khí](verification/3d-spacing.json)
