# Quyết định thiết kế của bo máy in

## Áp dụng bộ quy tắc hiện hành ngày 10/12/2026

Bảng dưới ghi thông số, vị trí và cách kiểm tra riêng của bo máy in. Mã ở cột thứ hai dẫn về [bộ quy tắc dùng chung](PCB_RULES.md). Các kích thước còn chờ xác nhận được ghi rõ tại từng vị trí.

Theo lựa chọn của người dùng ngày 10/12/2026, dùng nhãn net nội khối cho 11 net đầu in (CLK, DI1, DI2, DO2, LAT, STB1, STB2, STB3, STB4, STB_5V, TM1) và 8 net Ethernet (XI, XO, ACT, LINK, RX-, RX+, TX-, TX+). Khối motor dùng dây trực tiếp đến chân IC. [Kết quả đối chiếu](verification/schematic-net-labels.json).

### Nguồn, tín hiệu và hình dạng đường đồng

| Mã cũ | Mã đã chốt | Áp dụng trên bo này |
|---|---|---|
| E01 | E01 | Lấy `schematic.kicad_sch` và các sheet con làm chuẩn đối chiếu chức năng, pinout và đường dòng. Trong khối motor, vẽ dây đến chân IC để có thể lần mạch trực tiếp. |
| E02, E03 | E02, E03 | Đi nguồn **24 V → 5 V → 3,3 V** trên toàn bo. Người dùng đã duyệt phần nguồn ngày 08/12/2026. Sau đó đi tín hiệu theo khối và hoàn thiện GND cuối. Dành In1.Cu cho GND và đường hồi từ lúc đặt linh kiện. Khi đồng GND trên lớp đang xét bị ngắt, đường hồi có thể chuyển sang In1.Cu hoặc vùng GND phù hợp ở lớp khác theo E03. Với DIR, đã kiểm được via GND nối In1.Cu và In2.Cu gần via tín hiệu. Các via GND này được đếm riêng khỏi giới hạn via tín hiệu theo E08e. [Kiểm tra đường hồi DIR và PULSE](verification/rfid-p1-motor-return.json) · [Bản duyệt nguồn](POWER-REVIEW.md) |
| E04 | E04 | Rà các polygon nguồn đến đầu in, motor và ESP32 trên đồng sau khi đổ lại. Dùng đường cấp 5 V đã chỉnh tay làm mốc đối chiếu. Khi tối ưu tuyến lân cận theo E08e, được chỉnh dây, via và polygon của nhánh 5 V với điều kiện vẫn đạt thứ tự cấp nguồn, tiết diện đồng, khả năng tải và đường hồi đã chốt. Kiểm lại các điều kiện này trên đồng sau khi đổ. [Tổng quan polygon nguồn](previews/power-polygons-overview.png) |
| E04a | E04b, E05a | **VIN U1.** Từ SW1.2, đường +24 V trên B.Cu tới **10 via Ø0,8 mm, khoan Ø0,4 mm**. Polygon đặc trên F.Cu nối cụm via với C9.2, C10.2 và U1.7. Giữ bề rộng liên tục **1,20 mm** đến sát pad VIN rộng 0,60 mm. Chừa đường GND ngắn cho U1 và hai tụ đầu vào. [Hình VIN](previews/buck-vin-polygon.png) |
| E04b | E04b | **MOSFET Q1 cấp đầu in.** Dùng polygon đặc riêng cho +24 V ở Q1.3 và /VH ở Q1.2. Mỗi lần chuyển lớp chịu tải ở mỗi nhánh dùng **ít nhất 10 via** xuyên F.Cu–B.Cu, ngoài pad hàn. Kiểm tra từng vành via tiếp xúc đặc trên cả hai mặt, đường cấp tới Q1.3 và đường từ Q1.2 tới H1.1–H1.8. Hai net tách nhau qua Q1. [Kiểm tra cụm via Q1](verification/q1-via-copper.json) |
| E04c | E04c | **Đầu vào +24 V của Q1 trên B.Cu.** Lấp phần lõm bằng đồng +24 V, từ trục cấp dọc đến cạnh trên cụm via. Biên đồng tạo một cạnh chéo 45° liên tục và hai góc tù 135°, giữ khoảng hở với đồng lân cận. [Biên đồng đã duyệt](previews/q1-24v-bevel.png) |
| E05, E05a | E05, E05a | **Hai nhánh VMOTOR.** Từ In2.Cu, mỗi nhánh lên F.Cu qua cụm 12 via hiện có. Polygon nhánh thứ nhất đi qua pad C26.1 tới U3.6, nhánh thứ hai qua C50.1 tới U3.20. Rà cả vùng hẹp tại pad và tiếp xúc từng via trên hai lớp. [Hình C26 và C50](previews/motor-vcc-before-after.png) · [Kiểm tra đường cấp](verification/motor-current.json) |
| E06 | E05a | **ESP32.** Nguồn đi qua pad C13 (10 µF), pad C14 (100 nF), rồi tới M1.2. Hai tụ mắc song song giữa nguồn và GND. Rà mọi lớp để phát hiện nhánh cấp tắt từ plane hoặc via vào M1.2. [Đường cấp ESP32](previews/esp32-decoupling.png) |
| E07 | E07 | Hai phía hạt ferrite L4 của W5500 giữ net riêng. F1 nằm giữa +24 V và VMOTOR. Kiểm tra các polygon ở cả hai phía của mỗi linh kiện. |
| E08a | E08a | Đường nguồn đổi hướng dùng đoạn chéo 45° thay cho góc vuông, vát cả biên trong và ngoài như mẫu người dùng đã duyệt. [Góc đổi hướng](previews/power-corners-45.png) |
| E08b | E08b | Nhánh từ trục L1.2–C3.1 rẽ tới C2.1 chêm kín cả hai góc lõm của chữ T. [Nhánh chữ T](previews/marked-power-junction.png) |
| E08c, E08d | E08c, E08d | Kiểm tra hai vai đường đồng tại C31.2, U12.28 và L1.2. Tại C31.2, nhánh tới U12 ra giữa cạnh phải, nhánh xuống via ra giữa cạnh dưới. [C31.2](previews/c31-pad-exit.png) · [Danh sách pad đã rà](verification/pad-exit.json) |
| E08e | E08e | Các vị trí đối chiếu cho đường đi trực tiếp vào pad và điểm rẽ tách khỏi via gồm [MOTOR_EN tại U9.13](previews/motor-en-pad13.png), [M2 tại U9.4](previews/motor-m2-pad4.png) và [via MOTOR_EN](previews/motor-en-via.png). Cặp D+/D− tại [USB-B PUSB1](USB-B-REVIEW.md) cũng áp dụng nguyên tắc này. Tuyến DIR do người dùng chỉnh là ví dụ kiểm tra toàn tuyến. Đoạn vòng được rút gọn khi vẫn giữ các kết nối chức năng và hành lang hồi GND. Mỗi đường tín hiệu giữa hai chân dùng tối đa **5 via tín hiệu**. Từ via thứ sáu, tuyến vi phạm E08e. Với net phân nhánh, áp dụng từ chân phát tới từng chân nhận. Via stitching GND và via chia dòng nguồn được đếm riêng. **E03 có ưu tiên cao hơn**. Nếu chưa tìm được đường đáp ứng đồng thời giới hạn 5 via và đường hồi GND liên tục, ghi nhận tuyến chưa đạt và trình vị trí xung đột trước khi duyệt. [Rà toàn bo theo giới hạn 5 via](verification/37-rule-5-via/bao-cao.html). |
| E09 | E09 | VREG tại U3.24 của TB6600HG dùng rail nội bộ riêng, tách khỏi +5 V. Đường đồng đi qua C51 rồi cấp nhánh R5/R7, tránh vòng chéo ở cụm này. [Đường VREG](previews/tb6600-vreg-fix.png) |
| E10 | E10 | Theo người dùng, **đầu vào 24 V tối đa khoảng 2 A**. Dòng định mức từng pha của motor thực vẫn cần xác nhận. [Thông số mạch motor](MOTOR-ROUTING.md) |
| E12 | E12 | **W5500, cặp MDI TX± và RX±.** Đi trên F.Cu từ PHY đến MagJack theo mạch tham chiếu, 0 via, góc 45°, ưu tiên mỗi đường dưới 25 mm và hai dây mỗi cặp gần bằng chiều dài. Giữ khoảng hở ít nhất 0,508 mm giữa hai cặp và tới đường khác ở đoạn song song. Ghi riêng khoảng hở tại vùng bó chân cố định. Trở kháng mục tiêu 100 Ω vi sai, bề rộng track 0,215 mm và khe danh định 0,200 mm trên stackup JLCPCB JLC04161H-7628 dày 1,6 mm. Xác nhận trở kháng chế tạo với xưởng. [Báo cáo Ethernet](ETHERNET-ROUTING.md) |
| E13 | E13 | Chừa vùng dưới biến áp và thân RJ45 khỏi plane nguồn/GND trên cả bốn lớp. Vỏ J4 nối ETH_CHASSIS, khoảng hở tối thiểu với GND hệ thống trong DRC là 2,04 mm. Giữ GND tham chiếu phía PHY, đường hồi ngắn cho tụ, thạch anh sát IC và nguồn analog sau L4. Kiểm tra đường hồi SPI khi chuyển lớp. [Rule DRC của bo](schematic.kicad_dru) · [Hướng dẫn WIZnet](https://docs.wiznet.io/Design-Guide/hardware_design_guide) · [Sơ đồ W5500 với MagJack](https://docs.wiznet.io/img/products/w5500/w5500_sch_v110_use_mag_.pdf) |

### Cơ khí, linh kiện và bàn giao

| Mã cũ | Mã đã chốt | Áp dụng trên bo này |
|---|---|---|
| M01 | M01 | Bo chính **120 × 115 mm, bốn lớp**, toàn bộ linh kiện lắp mặt trên để thuận tiện cho SMT. Dây và vùng đồng dùng được cả bốn lớp. |
| M02 | M02 | Giữ thứ tự cổng ở mép trên từ trái sang phải **USB Host, DB9, RJ45, USB-B, DC, công tắc**. Mặt bích DB9 chạm mép bo. SW1 dùng model chân gập 90° minh họa, mặt nhấn hướng ra cạnh trên. Chiều cao model 15 mm chưa được xác nhận. [Bản chỉnh cơ khí cổng](CONNECTOR-REVISION.md) |
| M03 | M03 | Hai lỗ M3 khoan Ø3,2 mm. Lỗ phải tại (115,5 mm, 29,7 mm). Lỗ trái tại X = 17 mm, cách tâm lỗ phải 98,5 mm theo phương ngang. Y = 20 mm là vị trí đang dùng và còn chờ xác nhận. Tọa độ tính từ góc trên trái bo. |
| M04 | M01, M02 | Bo chính giữ nguyên biên đã duyệt sau khi bỏ phần nhô và lỗ gá module ZK. P1 ở cạnh trái, miệng cắm hướng ra ngoài. M2,5 là cỡ vít của module nếu thiết kế một gá riêng trong tương lai. |
| M05, M06 | M05 | Xếp nguồn và motor về phía phải, cảm biến về phía trái dưới, chừa khoảng thao tác ở cổng và trụ. Giữ **R57 phía trước U5** theo hướng nhìn từ mặt linh kiện, hàng cổng ở trên. |
| M07, M08 | M07, M08 | Giữ chữ in, dấu chân 1, cực tính và tên cổng dễ đọc. Khung schematic gọn, khung Altium cũ đã bỏ. Preview 3D phải thể hiện L1 và P1–P8 bên cạnh các linh kiện còn lại. Ghi rõ model nào chỉ minh họa cơ khí. [Tình trạng model 3D](MODELS-3D.md) |
| C01, C02 | C01, C02 | Đối chiếu BOM, bản vẽ chân và mã mua. Với AOD407 dùng chân 1 = G, 2 = D, 3 = S và tab = D. Ưu tiên Thế Giới IC với các mã còn thiếu cơ khí, riêng P1 theo module ZK. Liệt kê từng vị trí cần người dùng bổ sung thông số. |
| C03 | C03 | P2–P8 dùng HY2.0 thẳng đứng, xuyên lỗ. P4/P7/P8 có 2 chân, P6 có 3, P2/P5 có 4, P3 có 5. P1 dùng **F-FPC1M12P-B310**, 12 chân, map theo ZK-7180M. [Đầu nối P1](P1-CONNECTOR.md) |
| C04 | C02 | SW1 giữ **C61030 / 601-10211BB-W**. C28 dùng loại 470 µF, 35 V, Ø10 mm, bước chân 5 mm và chừa cao 20 mm. |
| C05 | C05 | **GAP1** dùng mắt phát và thu riêng. **GAP2 và ribbon** dùng ITR8307/TR8 tích hợp thu/phát. Cảm biến nằm ngoài bo. Giữ pinout đầu cắm cũ và tín hiệu digital về ESP32. Tốc độ kéo nhãn tối đa 60 mm/s. |
| C06 | C06 | Dùng biến trở thấp 3386P. Với cầu phân áp, chừa hai điện trở dán thay biến trở sau khi tune. Với biến trở chỉnh một giá trị, chừa một điện trở dán. Các vị trí thay thế được đánh dấu DNP để chọn một phương án lắp. |
| C07 | C07 | Motor dùng **TB6600HG / C66042**. Dùng một IC mở rộng TCA9535, giữ các điện trở kéo A0/A1/A2, giao tiếp I²C và ánh xạ GPIO đã thiết kế. STEP/DIR đi trực tiếp từ ESP32. [Điều khiển motor](MOTOR-ROUTING.md) |
| V01, V02 | V01, V02 | Dùng các skill KiCad phù hợp cho placement, routing và kiểm tra. Rà đồng sau refill, net/pin, DRC, đối chiếu schematic–PCB, overlay, courtyard và thân 3D. Ảnh duyệt đường đồng thể hiện đủ bốn lớp, cùng hướng, cùng tỷ lệ và phân màu theo khối. [Ảnh toàn bo](previews/board-4-layers.png) |
| V03, V05 | V03, V05 | Tra lỗi DRC, cảnh báo, kết nối hở và các phép kiểm theo từng lần xuất. Báo cáo ghi rõ giới hạn của phép đo hình học, 3D và những thông số cần đo trên mẫu. [Kiểm tra KiCad hiện hành](verification/report10/drc.json) · [Hồ sơ kiểm tra](verification/) |
| V04 | V04 | Sao lưu trước khi ghi PCB chính. Giao đồng bộ `schematic.kicad_pcb`, hình duyệt, báo cáo và ZIP. Bản PCB khôi phục từ snapshot phải có cùng SHA-256 với PCB chính. [Lệnh khôi phục](routing-build/README.md) |
| V06 | V06 | Khi có phản hồi về một vị trí, rà các trường hợp cùng dạng trong phạm vi đã giao. Cập nhật nguyên tắc đã chốt trong `PCB_RULES.md` và ghi vị trí áp dụng cùng hình đối chiếu của bo tại đây. [Rà soát bốn lớp](ROUTING-REVIEW.md) |

## Lịch sử đối chiếu 42 mã cũ với 37 mã ngày 09/12/2026

Năm mã được gộp. Mỗi dòng cho biết yêu cầu trước đây, mã và phạm vi áp dụng ở ngày đối chiếu. E11 đã được rút ngày 10/12/2026.

### 1. Nguyên lý, nguồn và tín hiệu

| Mã cũ | Trước khi sửa | Quy tắc đã chốt và phạm vi áp dụng |
|---|---|---|
| E01 | Đi theo nguyên lý, dòng tải và đường hồi. | **E01.** Lần đường cấp từ nguồn qua các phần tử đến tải và lần đường hồi, kể cả khi mạch đổi lớp. |
| E02 | Đi 24 V → 5 V → 3,3 V, duyệt nguồn rồi đi tín hiệu theo khối. | **E02.** Đi nguồn trước tín hiệu. Theo sơ đồ của từng bo, đi từ đầu vào qua các tầng cấp nguồn đến tải. Giữa các nhánh độc lập, ưu tiên nhánh điện áp cao trước. Sau khi duyệt nguồn, đi tín hiệu theo khối. |
| E03 | GND hoàn thiện cuối, giữ In1.Cu cho GND. | **E03.** Dành mặt phẳng tham chiếu và đường hồi ngay từ placement. Thời điểm hoàn thiện GND và lớp đồng cụ thể theo quyết định của từng bo. |
| E04 | Ưu tiên polygon nguồn, rà chỗ thắt, thermal và via. | **E04.** Chọn polygon cho đoạn phân phối nguồn theo dòng tải và đặc tính nút mạch. Kiểm tra chỗ thắt, đoạn gián đoạn và tiếp xúc trên đồng sau refill. |
| E04a | VIN U1 nhận +24 V qua 10 via Ø0,8/0,4 mm, polygon rộng 1,20 mm đến C9, C10 và chân VIN. | **Gộp vào E04b và E05a.** E04b định cỡ phần chuyển lớp mang tải. E05a quy định đường cấp qua pad tụ tới chân nguồn khi topology yêu cầu. Số via, bề rộng và chân cụ thể ở bảng áp dụng. |
| E04b | +24 V vào Q1 và /VH ra Q1 có polygon riêng, mỗi lần chuyển lớp chịu tải ít nhất 10 via. | **E04b.** Mỗi chỗ nguồn chuyển lớp mang dòng tải phải có đủ đồng và via theo tải, sụt áp, nhiệt và quy trình chế tạo. Với phần tử đóng cắt, định cỡ và kiểm tra từng net ở hai phía riêng. Mức tối thiểu 10 via thuộc các nhánh đã chốt của bo này. |
| E04c | Vát vùng +24 V trên B.Cu tại cụm via của Q1. | **E04c.** Khi đường cấp nhập polygon hoặc cụm via và để lại khe nhọn, lấp bằng đồng cùng net tới một mép vát 45° liên tục. Kiểm tra hai góc tù, tiết diện và khoảng hở sau refill. |
| E05 | Tụ bypass sát chân IC, đường cấp tới vùng pad tụ trước chân IC. | **E05.** Đặt tụ theo cặp chân nguồn và chân hồi cần phục vụ. Bố trí đường cấp và đường hồi sao cho vòng dòng cục bộ ngắn theo mạch ứng dụng. |
| E05a | Polygon liền từ cụm via qua pad tụ tới chân nguồn IC công suất. Hình mẫu ở C26/C50. | **E05a.** Khi nhánh được cấp qua via và cần đi qua pad bypass, giữ polygon liền theo thứ tự cụm via → pad tụ → chân tải. Nếu topology quy định nhiều pad tụ, giữ đúng thứ tự đó và rà nhánh cấp tắt trên mọi lớp. |
| E06 | ESP32 nhận nguồn qua pad C13 → pad C14 → M1.2, hai tụ mắc song song. | **Gộp vào E05a.** Thứ tự đi qua nhiều pad chỉ áp dụng khi thiết kế yêu cầu. C13, C14, trị số và chân M1.2 là cách áp dụng ở bo máy in. |
| E07 | Polygon không được nối tắt lọc hoặc cầu chì, đặc biệt hai phía L4. | **E07.** Giữ tách hai phía của mỗi phần tử lọc, bảo vệ hoặc cách ly đúng theo schematic. Kiểm tra pad, trace, plane và via có thể nối tắt. |
| E08a | Góc đổi hướng ngang → chéo 45° → dọc, giữ đều bề rộng. | **E08a.** Giữ đoạn chéo 45° cùng bề rộng và vát cả biên trong lẫn biên ngoài của chỗ rẽ. |
| E08b | Nhánh chữ T có trục chính thẳng và chêm 45° cả hai vai. | **E08b.** Giữ hình dạng này ở cả nhánh trace và nhánh nhập polygon. Kiểm tra hai vai đều kín đồng và đủ khoảng hở. |
| E08c | Nối pad/via theo trục, chỉ chêm góc còn lõm. | **E08c.** Căn trục nhánh, chêm tại phần biên thực còn lõm và kiểm tra kết nối sau refill. Giữ vị trí pad và đường cấp đã chốt. |
| E08d | Vát hai vai tại miệng pad thành góc tù 135°. Ví dụ C31.2, U12.28, L1.2. | **E08d.** Ở chỗ dây hẹp nhập pad rộng, vát 45° mỗi vai để được góc tù 135°. Đo khoảng hở và bề rộng cổ dây. Các vị trí mẫu chuyển sang bảng áp dụng. |
| E08e | Khi đủ chỗ, vào pad theo trục hoặc với một lần đổi hướng 45°. Dời điểm rẽ tạo khe nhọn khỏi via. | **E08e.** Giữ cách đi trực tiếp và vát hai vai ở điểm rẽ. Kiểm tra cả khoảng hở, hình đồng và ràng buộc điện của tín hiệu. Ví dụ motor và USB-B thuộc bo máy in. |
| E09 | VREG của TB6600 tách khỏi +5 V, bỏ vòng ở U3.24/R5/R7. | **E09.** Với đầu ra ổn áp nội của IC, giữ đúng tụ, tải và cách nối do datasheet quy định. Kiểm tra nhánh tới tải và khả năng nối nhầm sang rail ngoài. |
| E10 | Đầu vào 24 V khoảng 2 A. Dòng pha motor cần xác định riêng. | **E10.** Định cỡ đồng và via theo dòng của từng nhánh. Phân biệt dòng vào nguồn, dòng sau chuyển đổi và dòng pha khi có tải theo pha. |
| E11 | Ưu tiên dây trực tiếp trong khối schematic. | **E11.** Dùng dây để dễ lần tín hiệu đến chân IC trong một khối. Dùng nhãn để thể hiện rõ các kết nối xa hoặc liên khối. |
| E12 | Hai cặp MDI W5500 đi đồng lớp, 0 via, ưu tiên dưới 25 mm, chừa 0,508 mm, mục tiêu 100 Ω. | **E12.** Với cặp vi sai, chọn lớp, lớp tham chiếu, bề rộng, khe, khoảng cách tới mạch khác và giới hạn lệch chiều dài theo giao tiếp và stackup. Kiểm tra các đại lượng này trên đồng thực. Các trị số W5500 thuộc bo máy in. |
| E13 | Chừa plane dưới MagJack cả bốn lớp, vỏ jack về chassis, duy trì đường hồi phía PHY và lọc qua L4. | **E13.** Với cổng có biến áp cách ly, xác định ranh giới cách ly, vùng cấm đồng, nối vỏ và đường hồi theo mạch tham chiếu. Phạm vi keepout, chi tiết lọc và kiểu nối vỏ thuộc bo áp dụng. |

### 2. Cơ khí, bố trí và chữ in

| Mã cũ | Trước khi sửa | Quy tắc đã chốt và phạm vi áp dụng |
|---|---|---|
| M01 | Bo 120 × 115 mm, bốn lớp, lắp linh kiện mặt trên. | **M01.** Chốt biên bo, số lớp, mặt lắp, phần nhô và lỗ gá theo phương án cơ khí hiện hành trước khi placement. Kích thước và số lớp cụ thể thuộc bo áp dụng. |
| M02 | Cổng theo bản vẽ, mặt bích DB9 chạm mép bo, công tắc hướng nhấn ra cạnh. | **M02.** Lấy mặt chuẩn, hướng cắm/nhấn và khoảng thao tác của cổng hoặc công tắc từ bản vẽ lắp. Đo từ đúng mặt chuẩn đến mép bo. |
| M03 | Hai lỗ M3 Ø3,2 mm. Y của lỗ trái chưa xác nhận. | **M03.** Chọn lỗ theo vít, trụ và dung sai lắp. Đo tâm lỗ so với mặt chuẩn, chừa chỗ cho đầu vít và ghi rõ kích thước còn giả định. |
| M04 | Hủy phần nhô và lỗ module ZK, giữ P1 dễ cắm. | **Gộp vào M01 và M02.** M01 giữ biên bo và lỗ gá của phương án cơ khí đã duyệt. M02 giữ hướng và khoảng thao tác cắm/rút. Quyết định về ZK và P1 nằm ở bo máy in. |
| M05 | Xếp linh kiện theo khối, chừa đường đi dây và khoảng thao tác. | **M05.** Xếp theo chức năng và đường tín hiệu, kiểm thân thật, chiều cao, trụ và hành trình đầu cắm. Bảo toàn vị trí tương đối đã chốt với linh kiện nhạy bố trí. |
| M06 | R57 đặt trước thạch anh U5 theo hướng nhìn hiện tại. | **Gộp vào M05.** Ghi hướng nhìn và quan hệ vị trí khi một cặp linh kiện có ràng buộc bố trí. Cặp R57/U5 thuộc riêng bo này. |
| M07 | Chữ in rõ ref, cổng, chân 1, cực tính. Khung gọn, bỏ khung Altium. | **M07.** Chừa khoảng hở cho chữ in, kiểm dấu định hướng và khung schematic. Tên khung cũ chỉ cần trong quyết định của bo. |
| M08 | Hiện đủ model 3D, đặc biệt L1 và P1–P8. | **M08.** Đối chiếu model với danh sách linh kiện lắp, ưu tiên chi tiết quyết định việc lắp cơ khí. Ghi rõ nguồn và độ tin cậy của model trước khi dùng kích thước. |

### 3. Linh kiện, giao tiếp và lắp ráp

| Mã cũ | Trước khi sửa | Quy tắc đã chốt và phạm vi áp dụng |
|---|---|---|
| C01 | Kiểm map footprint, riêng AOD407 kiểm G/D/S. | **C01.** Đối chiếu chức năng, số chân, hướng nhìn và tab/pad tản nhiệt giữa datasheet, symbol và footprint. |
| C02 | Đối chiếu BOM và mã mua, ưu tiên Thế Giới IC, P1 theo ZK. | **C02.** Xác minh đúng mã đặt hàng và biến thể điện/cơ khí, kể cả linh kiện thay thế và đầu ghép. Ghi từng dữ kiện còn thiếu trước khi chốt footprint. |
| C03 | P2–P8 dùng HY2.0 thẳng đứng THT, P1 dùng F-FPC1M12P-B310 với ZK-7180M. | **C03.** Chọn đầu nối theo số cực, bước chân, hướng cắm, cách lắp và tiếp điểm. Kiểm chân 1, chiều đánh số và pinout ở cả hai đầu cáp. |
| C04 | Giữ mã SW1 đã chọn và kích thước, bước chân, chiều cao C28. | **Gộp vào C02.** Với mã đã chốt hoặc linh kiện thay thế, đối chiếu cả đặc tính điện, footprint và khoảng trống lắp. Mã SW1 và giá trị C28 vẫn lưu tại bo này. |
| C05 | GAP1 thu/phát riêng, GAP2 và ribbon dùng ITR8307/TR8. Tín hiệu digital, tối đa 60 mm/s. | **C05.** Xác định cấu hình cảm biến ngoài bo, pinout cáp, dạng tín hiệu, mức logic và tốc độ theo ứng dụng. Lần đường từ đầu nối đến chân nhận. |
| C06 | Dùng biến trở thấp, chừa hai trở dán cho phân áp hoặc một cho biến trở hai cực. | **C06.** Khi thiết kế cho phép thay biến trở sau khi tune, chọn số điện trở theo cấu hình điện và ghi rõ phương án lắp/DNP. Kiểu và chiều cao biến trở theo bo áp dụng. |
| C07 | TB6600HG, một IC mở rộng I/O, A0/A1/A2 có trở kéo. | **C07.** Chọn driver, số I/O và giao tiếp theo tải, số tín hiệu và yêu cầu định thời. Ấn định mức logic của chân địa chỉ theo datasheet và cách kéo đã chọn. |

### 4. Kiểm tra và bàn giao

| Mã cũ | Trước khi sửa | Quy tắc đã chốt và phạm vi áp dụng |
|---|---|---|
| V01 | Dùng skill KiCad phù hợp và tra datasheet khi cần. | **V01.** Chọn công cụ cho từng công việc. Đối chiếu kết quả tự động với chức năng mạch và datasheet khi đổi linh kiện. |
| V02 | Kiểm net/pin, refill, DRC, schematic–PCB, overlay, courtyard và 3D. | **V02.** Sau khi sửa, kiểm lại các kết nối, đồng thực, hình học và cơ khí bị ảnh hưởng. Ghi cả lỗi lẫn cảnh báo ở từng bước. |
| V03 | Giữ clearance và footprint đã xác nhận, phân biệt lỗi mới với lỗi cũ. | **V03.** Giữ ràng buộc khi sửa, báo các lỗi còn lại, kết nối hở và điểm chưa đủ căn cứ để xuất sản xuất. |
| V04 | Sửa trên bản sao, giữ bản chính và ZIP đồng bộ. | **V04.** Bảo vệ bản đang mở, sao lưu trước khi cập nhật. Kiểm PCB, hình duyệt, báo cáo, dữ liệu khôi phục và gói bàn giao cùng phiên bản. |
| V05 | Có bằng chứng cho từng kết luận đã sửa hoặc đã kiểm. | **V05.** Dẫn tới file hoặc kết quả tương ứng. Phân biệt phạm vi kiểm hình học, tính toán, mô phỏng và đo trên phần cứng. |
| V06 | Tìm và xử lý các lỗi cùng dạng, lưu rule khi đã chốt. | **V06.** Rà các vị trí tương tự trong phạm vi được giao. Lưu điều kiện, cách xử lý và phép kiểm vào quy tắc chung, lưu linh kiện và thông số riêng ở hồ sơ của từng bo. |

## Nhật ký quyết định từ 08/12/2026

Nguồn điện và sơ đồ: project chính `schematic.kicad_sch`, bản một TCA9535, TB6600HG và cảm biến digital ngoài bo. Không thay pinout đầu cắm trong bước layout.

## A. Yêu cầu và lựa chọn

| Mục | Người dùng đã quyết định | Phương án đang dựng |
|---|---|---|
| Công việc | Layout PCB, thêm 2 lỗ ốc, cổng theo ảnh | Bản bố trí để duyệt trước đi dây |
| Số lớp | 4 lớp, ưu tiên chống nhiễu | F.Cu tín hiệu/linh kiện; In1.Cu GND; In2.Cu nguồn/GND; B.Cu tín hiệu |
| Bề ngang | Theo ảnh: 120 mm | 120 mm |
| Chiều cao bo chính | Người dùng chọn120×115mm |115 mm; không phần nhô |
| Lỗ ốc | M3 | Hai lỗ NPTH Ø3,2 mm, chừa vùng đầu vít |
| Lỗ phải | Kích thước đọc từ ảnh | x=115,5 mm; y=29,7 mm |
| Lỗ trái | Khoảng cách ngang theo ảnh 98,5 mm; chưa có tọa độ y | x=17 mm tính từ 115,5−98,5; **y=20 mm là đề xuất, chưa xác nhận** |
| Cổng, trái → phải | Theo ảnh | USB Host / DB9 / RJ45 / USB-B / DC / công tắc |
| Cảm biến | Nằm ngoài bo | D17/Q7/U16/U17 không có footprint trên PCB chính |
| Điện trở thay biến trở | Theo các quyết định schematic trước | Giữ đủ 11 vị trí DNP |
| Kiểu bố trí | Ưu tiên chống nhiễu | Phân vùng; đặt nguồn và motor phía phải; cảm biến ở phía trái dưới |

Gốc tọa độ bo ở góc trên trái, x sang phải và y xuống dưới; cổng hướng ra mép trên. Kích thước ngang cổng là tâm giao diện, không mặc định là tọa độ pad1.

## B. Phạm vi mạch

Giữ mạch đã thống nhất trong schematic. Không bổ sung hay thay đổi linh kiện điện trong lần bố trí này. Mounting holes là linh kiện cơ khí board-only, không nối GND. Các footprint chưa xác định được thể hiện bằng vùng giữ chỗ, không tự đoán pad để xuất sản xuất.

## C. Kiểm tra trong bước bố trí

- Đối chiếu pad/net của mọi footprint thật với netlist KiCad hiện tại.
- Kiểm tra trùng courtyard, vùng đầu vít, hướng cắm và vị trí tâm cổng.
- Xuất bản in 1:1, sơ đồ mặt trên và danh sách footprint còn thiếu.
- Native DRC dùng để phát hiện lỗi hình học; các net chưa đi dây được báo rõ.
- ERC hiện tại còn 33 lỗi/967 cảnh báo từ trang chính; không tuyên bố project sẵn sàng sản xuất.
- Chưa tính dòng/độ rộng copper khi dòng motor thực chưa xác nhận. Chưa chốt stackup nhà sản xuất hay trở kháng USB/Ethernet.

## D. Mốc kiểm tra

| Mốc | Trạng thái |
|---|---|
| Cơ khí cổng | Theo ảnh, cần đối chiếu chiều nhô và chân đầu cắm thực tế |
| Lỗ trái | Chưa chốt y |
| Footprint chưa có | Không còn;P1=F-FPC1M12P-B310 |
| CP4: bản bố trí và bản in 1:1 | Chưa duyệt |
| Đi dây | Chưa thực hiện |
| Xuất sản xuất | Chưa thực hiện |

## E. Nhật ký

- 08/12/2026: Người dùng yêu cầu bố trí cổng theo ảnh, hai lỗ ốc, cho phép tự chọn chiều cao, chọn 4 lớp và vít M3.
- 08/12/2026: Trợ lý chọn chiều cao thử 100 mm, đề xuất lỗ trái y=20 mm; tọa độ này chưa được người dùng xác nhận.

## Nguồn kỹ thuật cho bước sau

- https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html
- https://docs.wiznet.io/Design-Guide/hardware_design_guide

Với USB/Ethernet, các quy tắc chung của skill PCB chưa đủ để xác nhận trở kháng: cần stackup và kiểm tra theo tài liệu hãng trước đi dây/sản xuất.

## Cập nhật theo yêu cầu tiếp theo

- Người dùng chọn HY2.0 thẳng đứng xuyên lỗ choP2–P8; đồng ýC28 D10,H20.
- Người dùng giữSW1 C61030(601-10211BB-W), không đổi sangC52125294.
- Người dùng yêu cầu giãn các khối; trợ lý tăng chiều cao từ115 lên175mm, giữ bề ngang120mm và hàng cổng/lỗ hiện tại. Không phải xác nhậnY20 củaMH1.
- Người dùng chọnL1 theo Thế Giới IC; đã dùng pad theoPDF shop đính kèm. Chênh lệch dòng3,6A(shop)/2,9A(PDF) được ghi rõ.
- Người dùng yêu cầuP1 theoZK; giữ đúng pinout12 chân. Chưa có dữ liệu cơ khí để xác nhận đầu cắm.
- Q1/AOD407: giữG1/D2/S3, đổi footprint và3D sangTO-252-2 đúng hai chân dài/tabD.
- Biến trở dùng3386P thấp, giữ các padtrởDNP thay sau tune. Mạch điện không đổi trong lần bố trí này.

## Cập nhật kích thước và gá ZK — 08/12/2026

- Người dùng chọn trở về bo chính120×115mm, hủy chiều cao175mm.
- Người dùng chọnP1 F-FPC1M12P-B310; đã gán land pattern theoPDFCKMTW vàCADđúngmã.
- Người dùng yêu cầu phần bo nhô bắt moduleZK và đặtP1 dễ cắm; chọnvítM2.5 cho4lỗmodule.
- Trợ lý bố trí tab77×50 bên trái,4NPTHØ2.7, pitch51×30.8 theoZK; giữ hai lỗM3 cũ. Bao ngoài197×115mm. Modulexoay180°,P1miệnghướngtrái,có~18mmkhecáp.
- Trụ cách điện6mm là đề xuất; cần thửlắp/tản nhiệt và xác minhFFC1→1/dòng chịu tải. Chưa duyệtCP4 hoặcđi dây.

## Cập nhật kích thước và gá ZK — 08/12/2026

- Người dùng chọn trở về bo chính120×115mm, hủy chiều cao175mm.
- Người dùng chọnP1 F-FPC1M12P-B310; đã gán land pattern theoPDFCKMTW vàCADđúngmã.
- Người dùng yêu cầu phần bo nhô bắt moduleZK và đặtP1 dễ cắm; chọnvítM2.5 cho4lỗmodule. Sau bản nhô bên hông, người dùng yêu cầu chuyển xuống dưới; đã chuyển cảmodule/P1 xuống tab dưới.
- Trợ lý bố trí tab96×48 phía dưới,4NPTHØ2.7, pitch51×30.8 theoZK; giữ hai lỗM3 cũ. Bao ngoài120×163mm. Modulexoay180°,P1miệnghướngtrái,có~18mmkhecáp.
- Trụ cách điện6mm là đề xuất; cần thửlắp/tản nhiệt và xác minhFFC1→1/dòng chịu tải. Chưa duyệtCP4 hoặcđi dây.

## Quyết định cuối: bỏ phần nhô

- Người dùng hủy phần bo nhô và gá moduleZK. Bo trở về120×115mm; khônglỗM2.5/modulemount/rulearea dưới module.
- P1 ở cạnh trái bo chính như hìnhtrước, miệng cắm ra ngoài, giữF-FPC1M12P-B310 vàmodel3D.
- Giữhai lỗM3/hàngcổng cũ. Y20MH1chưa xácnhận. Các phươngán nhô bênhông/xuốngdưới phía trên là lịch sử đãhủy.
- Theo yêu cầu ràva chạm, nớiC35/C58–H1 vàR11–R12; ràcourtyard, pad/net, DRC và257model3D. Chưa đi dây.


## Overlay và R57 — 08/12/2026

- Người dùng yêu cầu hoàn thiện overlay: mã linh kiện, nhãn cổng, dấu chân 1/cực tính; sửa nét cắt mép. Đã thêm bảng chân ở mặt dưới và đặt mã linh kiện ở mặt trên.
- Người dùng yêu cầu đưa R57 lên trước thạch anh. R57 chuyển (55;41,5) → (55;36,3); U5 xuống 0,7 mm thành (55;39,2) để chừa khoảng hở. Hai tụ tải và các linh kiện khác giữ vị trí.
- Tăng quy tắc khoảng cách silkscreen từ 0 lên 0,15 mm; native DRC không còn lỗi silkscreen. Không thay net, pad, pinout hoặc model 3D.


## DB9, SW1 và kiểm tra placement điện — 08/12/2026

- Người dùng xác nhận mặt bích DB9 chạm cạnh PCB: giữ X27,5, dịch origin Y9,70 → 6,35 mm.
- Người dùng phản ánh model công tắc đứng: sửa mặt bấm hướng ra cạnh trên, giữ C61030; vẫn model minh họa, không chứng nhận chiều cao vỏ.
- Người dùng hỏi có xét đi dây chưa: đã kiểm tra pad/net và đo khoảng cách; phát hiện nguồn buck, tụ W5500, điện trở USB cần bố trí lại. Chưa đạt để chốt routing, chưa có track/via/zone. Báo cáo ROUTING-READINESS.md ghi rõ việc còn lại.


## Đường nguồn và lắp một mặt — 08/12/2026

- Người dùng cho phép đi dây; ưu tiên 24 V → 5 V → 3,3 V, gửi duyệt đường nguồn toàn bo trước, chưa đi tín hiệu. Tín hiệu sau đó đi theo khối.
- Người dùng xác nhận đầu vào 24 V khoảng 2 A tối đa. Không suy ra dòng pha motor từ dòng nguồn vào.
- Người dùng yêu cầu GND cuối: bản duyệt hiện chưa thêm track/via/zone GND; giữ In1 dành cho GND và dành đường hồi khi hoàn thiện.
- Người dùng yêu cầu toàn bộ linh kiện một mặt: tất cả F.Cu, không linh kiện B.Cu; các tụ motor cũng ở mặt trên. Dây đồng vẫn dùng các lớp của bo 4 lớp.
- Tại lần kiểm tra này phần nguồn được gửi duyệt; ngày 08/12/2026 người dùng đã duyệt. Xem POWER-REVIEW.md và verification/power-routing.json. Chưa được xem là bản sản xuất.


## Vùng đồng nguồn và tụ lọc — 08/12/2026

- Theo phản hồi người dùng, thay cách nối nguồn chỉ dựa vào cùng net bằng đường cấp có thứ tự: nguồn tới tụ lọc rồi tới chân IC; kiểm tra cả vị trí GND dự kiến.
- ESP32 dùng C13 10 µF và C14 100 nF mắc song song. Đường đồng cấp đi qua pad nguồn C13, pad nguồn C14 rồi M1.2, không có nhánh cấp tắt.
- Phân phối nguồn bằng 9 vùng đồng; giữ In1.Cu dành cho GND. Tất cả linh kiện mặt trên, kích thước/cổng/lỗ giữ nguyên.
- Loại bỏ vòng VREG tại TB6600 trong ảnh người dùng chỉ ra; giữ đường U3.24–C51 và nhánh đơn cấp R5/R7.
- Kiểm tra: 0 hở nguồn, 0 lỗi DRC mới, 0 lỗi silk; 36 lỗi footprint cũ và 4 cảnh báo parity BOM testpoint còn tồn tại. Tín hiệu/GND chưa đi.
- Người dùng đã duyệt phần nguồn. Báo cáo mới tại POWER-REVIEW.md thay thế số tính đường track cũ.


## Căn đường và vát góc 45°, quy tắc lưu bền — 08/12/2026

- Người dùng yêu cầu đường dọc căn thẳng, chêm kín đồng ở góc vuông theo hình minh họa; áp dụng cho mọi chỗ tương tự, gồm góc nguồn 5 V.
- Đã rà 19 góc, chêm 17 vị trí; 2 vị trí đã kín bởi pad/đồng. Không tạo tam giác rỗng; native DRC không phát sinh lỗi mới.
- Người dùng yêu cầu lưu mọi lỗi đã chỉ ra và các dặn dò thành rule. Đã tạo PCB_RULES.md trong project và AGENTS.md ở workspace/project để các lần sửa sau tự đọc.
- Đã duyệt phần nguồn. Tín hiệu và GND được xử lý ở các giai đoạn sau.


## Làm rõ mẫu góc và giữ bản chỉnh tay — 08/12/2026

- Góc chỉ đổi hướng phải vát cả mép ngoài, giữ bề rộng đều; không chỉ lấp hốc trong. Nhánh chữ T chêm kín ở cả hai góc lõm.
- Đã lưu bản người dùng đang chỉnh trước khi đóng KiCad; giữ đường cấp 5 V mới của người dùng.
- Sửa 4 góc đổi hướng và 2 góc của nhánh T; cập nhật E08a/b/c và AGENTS.md. Không có lỗi DRC mới hoặc hở nguồn. Số 17 góc chêm ở bản trước là lịch sử, không phải số hiện tại.

## Lối ra đường nguồn tại pad SMD

Người dùng đã duyệt hình dạng lối ra pad và bản nguồn ngày 08/12/2026. Đã vuốt đồng tại 17 miệng dây trên 15 pad nguồn gồm C31.2, U12.28, C2.1, C56.2, C61.1, C44.1, C57.2, C65.1, C66.1, C67.1, C69.1, C13.2, C14.2, C4.2, C42.2. Tại C31 chân 2, nhánh cấp U12 ra giữa cạnh phải và nhánh xuống via ra giữa cạnh dưới. Xem hình đối chiếu trong `previews/c31-pad-exit.png` và dữ liệu kiểm tra trong `verification/pad-exit.json`.

Tại nhánh chữ T của Net-(D10-A), trục dọc qua L1.2 và C3.1 rộng 1.5 mm, nằm tại X = 110 mm. Đường rẽ tới C2.1 được chêm đồng 45° ở hai góc lõm. Xem `previews/marked-power-junction.png` và `verification/pad-exit-junction-check.json`. Chỗ chuyển từ pad L1 chân 2 sang trục dọc cũng có phần đồng vát riêng. L1 chân 2 được tính riêng ngoài 17 miệng dây trong danh sách trên.

## VIN của TPS5430

Cấp +24 V từ polygon B.Cu qua 10 via Ø0,8 mm/khoan Ø0,4 mm vào polygon đặc F.Cu tại C9.2, C10.2 và chân VIN U1.7. Đường cấp có bề rộng liên tục 1,20 mm từ cụm via tới sát chân VIN. Pad U1.7 rộng 0,60 mm theo footprint. Chừa đường GND ngắn từ hai tụ đầu vào và chân GND U1; GND hoàn thiện ở bước sau.

## Chuyển lớp tại Q1

Tại MOSFET cấp đầu in Q1, dùng polygon và tối thiểu 10 via cho mỗi lần chuyển lớp mang dòng tải ở nhánh nguồn vào +24 V và nhánh ra VH. Đặt cụm via ngoài pad hàn, kiểm tra đồng nối đặc hai mặt và hành lang tới Q1 và H1 sau khi đổ đồng. Ở đầu vào +24 V của Q1 trên B.Cu, lấp khe lõm giữa trục cấp và đầu cụm via bằng đồng cùng net. Từ trục cấp tới cạnh trên cụm via, tạo một cạnh vát 45° liên tục và giữ khoảng cách với đồng lân cận. Xem `PRINTER-ROUTING.md` và `verification/q1-via-copper.json`.

## Đường hồi GND cho đầu vào motor

Đã sửa đường hồi GND của hai tín hiệu khối motor. Tổng chiều dài tim dây thiếu GND trên lớp đối chiếu giảm ở DIR từ 44,510 xuống 0,000 mm và PULSE từ 11,670 xuống 0,000 mm. Ngoài vùng cách điện quanh chân và via của chính tín hiệu, GND phủ cả bề rộng hai đường dây. Các lần đổi lớp đều có đường hồi cục bộ nối về GND chính trên đồng sau khi đổ lại. Có thêm 25 via GND. Đã đối chiếu đủ 23 lần đổi lớp của DIR và PULSE. Đường đi mới dài hơn để giữ đường hồi GND. DIR từ 126,946 lên 181,519 mm, từ 7 lên 13 via tín hiệu. PULSE từ 114,213 lên 181,839 mm, từ 6 lên 10 via tín hiệu. Chưa đo dạng sóng tại driver trên bo thật. Hai nhánh 3,3 V cấp các điện trở kéo được nối trên B.Cu. Nhánh diode 5 V có hành lang In2.Cu rộng liên tục 3,00 mm. Nhánh logic U8 và H1 chân 17 dùng polygon F.Cu dài 3,780 mm, rộng 0,800 mm và hai via Ø0,60/0,30 mm ở mỗi đầu. [Ảnh trước và sau](previews/e03-motor.png) · [Dữ liệu theo net](verification/rule37/e03-motor.json)

## Đường EN tại nút RESET S2

Đường EN đi qua cụm S2 và R40 tới ESP32. [Đối chiếu trước và sau khi bỏ đường vòng theo E08e](EN-RESET.md). Bản rà đủ 37 rule ngày 09/12/2026 trong bảng trên ghi nhận PCB ở thời điểm trước lần sửa EN.

Với EN, nếu muốn giảm tiếp số via, phải so phương án đổi lớp với phương án dời TX2 để mở lối trên F.Cu tại R84/R86. Nếu dời cặp USB Host D+/D−, kiểm lại cả cặp theo E12. Bản sửa đã bỏ vòng EN tại S2. Trên phiên bản PCB ghi trong [báo cáo EN](EN-RESET.md), đường U4.4 → D6 → M1.3 còn 6 via nối tiếp so với giới hạn 5 của bo. [Quy tắc áp dụng khi hai tuyến vướng nhau](PCB_RULES.md#e08e).

### Đường IO7 tới bộ đệm đầu in

Trên bản trước, hai đoạn F.Cu rộng 0,20 mm chồng lên nhau 10,25 mm và kết thúc tại (68,00 mm, 30,00 mm). Ở tọa độ này còn vùng đồng vát cho via cũ, nhưng via đã bị bỏ. Bản sửa loại nhánh cụt và nối lại phần đường từ M1.7 tới U8.5. Tín hiệu được đệm ở U8 trước khi điều khiển chân chốt dữ liệu đầu in. Trên toàn tuyến vẫn còn 10 via tín hiệu so với giới hạn 5 của E08e. [Trước và sau](previews/IO7-truoc-sau.png) · [Kiểm tra đồng và số via](verification/io7-stub.json) · [DRC và đối chiếu schematic](verification/io7-stub-drc.json).

## Tối ưu toàn bo ngày 09/12/2026

Phiên bản `d9e67cb2939c` có 0 tuyến chính và 0 nhánh phụ vượt trần 5 via. [Rà soát và tối ưu toàn bo theo E08e](TOI-UU-TOAN-BO.md).

## Ba nhánh ngưỡng cảm biến

Bản `b016449cdbf5` có 0 góc bẻ và 0 via giữa từng cặp pad R101.1–R109.2, R104.1–R112.2 và R107.1–R115.2. [Bản sửa RB_SET, G1_SET và G2_SET](CAM-BIEN-SET.md).


## Rà chéo ngày 10/12/2026

Bản `f7afc61f8cc6`. [Các vị trí đã sửa và kết quả theo 37 rule](SUA-THEO-REPORT.md).

## Rà vai đồng tại pad sau báo cáo lần 2

Đã vát lại 31 lối vào pad SMD trên F.Cu và quét lại 667 lối vào. [Bản sửa, tọa độ và cách kiểm](SUA-VAI-PAD.md).

## Kiểm lại routing theo báo cáo lần 3

Đối chiếu vai đồng tại hai chiều dài dây cung 0,03 và 0,06 mm, đo lại hành lang nguồn và đường hồi theo từng net. [PCB, số đo và ảnh](SUA-REPORT-LAN-3.md).

## Rà đường hồi cho 54 net ngày 11/12/2026

Đã kiểm đồng GND sau refill, các điểm chuyển lớp và các hành lang nguồn đã duyệt. [Kết quả theo net](E03-54-NET.md).

## Rà đường hồi cho 19 net ngày 11/12/2026

Đã kiểm đồng GND sau refill, các điểm chuyển lớp và các hành lang nguồn đã duyệt. [Kết quả theo net](E03-19-NET.md).

## Rà E05, E05a, E08e và E13 ngày 11/12/2026

Đã cập nhật polygon VIN tại U1, vị trí C63/C64, đường hồi của C26/C50 tại U3 và tám đoạn dây. Vùng cách ly J4 giữ theo bản duyệt. [Báo cáo](RA-4-RULE.md).

## Phạm vi xác minh bo máy in ngày 11/12/2026

Người dùng chốt bỏ qua E10, M02, M03, M05, C03 và C05 cho bo này. C01 và C02 chờ người dùng kiểm các mã linh kiện, E12 chờ xác nhận theo stackup chế tạo. [Bảng và link linh kiện](CAN-XAC-MINH.md).

## Chốt linh kiện C01 và C02 ngày 11/12/2026

Q2/Q4 dùng S8550 2TY, Q3 dùng S8050 J3Y. SOT-23, chân 1=B, 2=E, 3=C khớp footprint. Đã duyệt mã và kiểm xuất lại từ schematic.

L1 chốt CDRH104 / 1038-220 của Thế Giới IC, 22 µH, IDC 2,9 A theo datasheet CDRH104R. Hai tâm pad cách nhau 9 mm. Đạt ở phạm vi chọn linh kiện. [BOM](bom-current.csv) · [Bảng xác minh](CAN-XAC-MINH.md).

## Phủ GND F.Cu và chỉnh nhãn cổng ngày 11/12/2026

Căn năm nhãn cổng ngang hàng ở mặt trước, xóa toàn bộ overlay mặt sau. Mở rộng polygon +5 V cục bộ tại via IO0, giữ nguyên IO0. [Bản bàn giao và số đo](TOP-GND-OVERLAY.md).
