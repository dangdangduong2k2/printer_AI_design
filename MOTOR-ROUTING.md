# Khối motor TB6600HG · MOTOR-01

Đường hồi GND của DIR và PULSE trên PCB hiện hành được đối chiếu trong [ảnh E03](previews/e03-motor.png), [ảnh từng lớp](previews/e03-motor-4-lop.png) và [báo cáo kiểm tra](RULE37-REPAIR.html#e03).

Các số đo và hình minh họa bên dưới ghi nhận mốc đi dây của khối. Đường mạch đã chỉnh sau mốc này có trong [bản rà soát bốn lớp](ROUTING-REVIEW.md).

Đã đi dây TB6600HG, đầu cắm motor P2, đường điều khiển trực tiếp từ ESP32-S3 và các chân chế độ của TCA9535. Toàn bo còn 217 kết nối chưa đi.

[Hai nhánh VMOTOR trước và sau khi nối polygon](previews/motor-vcc-before-after.png) · [Bốn lớp tại driver và P2](previews/motor-4-layers.png) · [Bốn lớp toàn bo](previews/board-4-layers.png) · [Mạch nguyên lý](motor-tb6600.pdf)

## Hai cuộn motor

| Đầu cuộn | Từ IC tới giắc | Lớp đi dây | Chiều dài | Rộng nhỏ nhất | Via |
|---|---|---|---:|---:|---:|
| A1 | U3.16 → P2.4 | F.Cu | 39,85 mm | 1,04 mm | 0 |
| A2 | U3.14 → P2.3 | B.Cu | 43,56 mm | 1,04 mm | 0 |
| B1 | U3.10 → P2.2 | In2.Cu | 43,09 mm | 1,04 mm | 0 |
| B2 | U3.12 → P2.1 | In2.Cu | 40,86 mm | 1,04 mm | 0 |

Số chân trong bảng theo footprint HY-4A trên PCB. P2.1 và P2.2 cấp cuộn B, P2.3 và P2.4 cấp cuộn A. Các dây pha đi về phía mép phải của bo. Cả bốn đường chạy liền từ chân xuyên lỗ U3 tới chân xuyên lỗ P2. Khi đấu motor cần nhận diện từng cuộn theo cặp dây thực tế.

Hai dây cuộn B chạy cạnh nhau trên In2.Cu. Với hai dây cuộn A, một đường đi F.Cu và một đường đi B.Cu để vượt vùng VCC/VREG rồi chạy gần nhau về phía P2. Theo bề dày đồng trong stackup (35 µm lớp ngoài, 15,2 µm lớp trong), điện trở tổng hai đường đồng tại 20 °C ước tính 39,5 mΩ cho cuộn A và 91,6 mΩ cho cuộn B. Ước tính chỉ tính phần đồng PCB giữa các chân. [Hình học cặp dây và phép tính](verification/motor-windings.json)

## Nguồn, cảm dòng và điện áp tham chiếu

Nguồn đi từ +24 V qua F1 vào VMOTOR. Mỗi phía F1 có vùng đồng và 10 via riêng. Nhánh chân 6 nhận nguồn qua cụm 12 via và pad C26.1. Nhánh chân 20 nhận nguồn qua cụm 12 via và pad C50.1. Trên đồng đã đổ, kiểm tra cắt giả lập tại từng pad tụ xác nhận đường cấp tới chân IC phải đi qua pad đó. C26 và C50 vẫn mắc song song giữa nguồn và GND. [Phép đo dòng qua các vùng đồng](verification/motor-current.json)

Một polygon VMOTOR trên In2.Cu cấp thẳng cả hai cụm via từ phía sau F1. Kiểm tra trên đồng đã đổ xác nhận có hành lang liên tục rộng ít nhất 1,20 mm. Trên F.Cu, mỗi nhánh dùng một polygon liền từ cụm via qua pad nguồn tụ đến chân U3. C26 dịch 0,95 mm và C50 dịch 1,05 mm theo chiều tăng của trục Y trên PCB. C50 đồng thời xoay 180° để đặt cụm via phía đối diện chân tải. Tại cùng mặt cắt X = 113,60 mm, bề rộng cả hai nhánh tăng từ 0,80 lên 1,74 mm. Bề rộng qua vùng pad 0805 đo bằng phép thử hình học xấp xỉ 0,97 mm. [Ảnh trước và sau](previews/motor-vcc-before-after.png) · [Đo tiết diện đồng](verification/motor-vcc-throats.json)

NFA từ U3.15 sang R11.1 dài 4,04 mm. NFB từ U3.11 sang R12.1 dài 4,45 mm. Cả hai đi trên mặt linh kiện, rộng 1,48 mm. Mỗi shunt có cụm 10 via trên nhánh GND về lớp tham chiếu tại driver. SGND, PGNDA, PGNDB và cực âm các tụ đã nối vào GND hệ thống. Hãng yêu cầu đặt tụ nguồn và shunt gần IC, tránh dùng đoạn GND dài chung cho dòng công suất và tín hiệu tham chiếu. [Datasheet Toshiba, mạch ứng dụng trang 31](https://toshiba.semicon-storage.com/info/TB6600HG_datasheet_en_20160610.pdf?did=14683&prodName=TB6600HG#page=31)

VREF từ RV7 đi qua pad C24.1 rồi vào chân 5 bằng một đoạn F.Cu thẳng 3,05 mm. Điện trở OSC R120 đã đặt sát chân 23, chiều dài 2,49 mm. VREG chân 24 cấp C51 rồi cấp các trở kéo cho ALERT/MO. Hai testpoint TP2/TP3 thuộc miền điện áp VREG. [Đối chiếu đường analog và trạng thái](verification/motor-analog.json)

Với hai shunt 0,47 Ω, TQ ở mức cao và biến trở theo schematic, dải chỉnh danh định khoảng **0,26–0,82 A đỉnh/pha**. Nguồn vào 24 V có giới hạn khoảng 2 A do người dùng cung cấp. Dòng định mức mỗi pha của motor trong ảnh chưa xác nhận. Tản nhiệt ngoài, nhiệt độ thực khi kéo giấy và dòng cài cuối cùng cần kiểm trên mẫu.

## Điều khiển từ ESP32 và TCA9535

MOTOR_EN tại U9.13 dài 95,708 mm sau chỉnh sửa (96,233 mm ở bản trước). M2 tại U9.4 dài 79,730 mm sau chỉnh sửa (80,757 mm ở bản trước). Chiều dài tính trên tất cả nhánh của từng net. [MOTOR_EN tại chân 13](previews/motor-en-pad13.png) · [M2 tại chân 4](previews/motor-m2-pad4.png) · [MOTOR_EN tại via trên B.Cu](previews/motor-en-via.png)

STEP đi từ M1.32 (GPIO39) tới U3.21 (CLK). DIR đi từ M1.33 (GPIO40) tới U3.22 (CW/CCW). Mạch I²C nối ESP32 với TCA9535 U9 qua SDA, SCL và hai trở kéo lên R95/R96. R131 kéo A0 xuống GND, R132/R133 kéo A1/A2 lên 3,3 V, chọn địa chỉ 7 bit **0x26**. U9 nối ba chân vi bước, ENABLE, RESET và TQ. Hai tín hiệu thời gian STEP/DIR do GPIO của ESP32 điều khiển trực tiếp. Các điện trở thay RV7 sau khi tune, R118/R119, đã có pad và đường mạch cho cả hai cách lắp.

Ba vùng đồng GND trên B.Cu và chín via nối với In1.Cu bổ sung đường hồi ở những đoạn STEP và DIR đi trên In2.Cu. Một số đoạn vẫn tham chiếu tới mặt GND In1.Cu qua khoảng cách lớn hơn. [Chiều dài và độ phủ GND từng lớp](verification/motor-step-return.json)

Để rút ngắn nhánh tới U9 và bố trí các trở kéo trên tuyến bus, đã dời R95/R96 và R131–R133. C24 đã xoay và R120 đã dời gần OSC. Linh kiện đều ở mặt trên. KiCad đã xuất 260 model. So sánh 33670 cặp hộp bao không thấy thân model danh định chồng lên nhau. [Kiểm tra khoảng cách](verification/3d-spacing.json)

## Kết quả kiểm tra

Đã so netlist với đồng thực sau khi đổ lại cả bốn lớp. Đủ chân của 26 linh kiện trên trang motor. Các đường nguồn vào, GND, cầu phân áp, điện trở cảm dòng, bốn đầu cuộn, I²C và điều khiển đều đã đối chiếu. Tất cả các nhóm pad đã nối ở mốc USB-01 vẫn thông. Sáu hành lang nguồn trước đó đạt bề rộng đã duyệt. Đường hồi của khối USB/UART và Ethernet cũng đã được kiểm lại.

Toàn bo giảm từ 282 xuống 217 kết nối hở. DRC còn 34 lỗi và 2 cảnh báo từ bản USB-01. Bốn cảnh báo đối chiếu schematic–PCB của TP1–TP4 vẫn tồn tại. ERC giữ nguyên 33 lỗi và 906 cảnh báo. Kết quả này là kiểm tra thiết kế trên KiCad. [DRC](verification/motor-drc.json) · [Kiểm tra nguồn](verification/motor-power-corridors.json) · [Kết nối motor](verification/motor-routing.json)
