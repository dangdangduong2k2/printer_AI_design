# Đường nguồn dùng vùng đồng — đã duyệt

PCB chính giữ **120 × 115 mm, 4 lớp, toàn bộ linh kiện mặt trên**. Giữ nguyên cổng, mặt bích DB9 sát mép, P1 và hai lỗ M3. Bản sửa này dời 25 linh kiện trong vùng tụ lọc/nguồn để đường cấp và vị trí tụ hợp lý hơn.

Đã thay các đường phân phối nguồn dài bằng **9 vùng đồng**, giữ đoạn nối cục bộ giữa tụ và chân IC. Nguồn được xử lý theo thứ tự 24 V → 5 V → 3,3 V. Tín hiệu và GND chưa đi; In1.Cu dành cho mặt phẳng GND. Đây là bản duyệt nguồn, chưa phải bản sản xuất.

## Những chỗ đã sửa

- **ESP32:** vùng đồng 3,3 V → cặp via trước C13 → pad nguồn C13 (10 µF) → pad nguồn C14 (100 nF) → M1 chân 2. Không còn via cấp thẳng vào chân ESP32. Hai tụ vẫn mắc song song giữa nguồn và GND; thứ tự nói trên là thứ tự bố trí đường đồng, không phải mắc nối tiếp tụ. C14 cách chân nguồn 2,1 mm tính giữa tâm pad. Đã kiểm tra rằng bỏ nút C13 hoặc C14 khỏi đồ thị đường cấp sẽ làm M1 mất kết nối với nguồn.
- **Các IC logic:** dời tụ của RS232, CH340, TCA, HCT245 và nguồn W5500 tới gần chân cấp; vùng đồng đi vào tại tụ và có đoạn ngắn từ tụ tới IC. Không nối nhầm các chân TOCAP/1V2O của W5500 vào 3,3 V.
- **Ethernet:** giữ hai miền nguồn hai phía L4, với vùng analog phía trên/trái và nguồn digital phía dưới/phải; không có vùng đồng nối tắt qua L4.
- **TB6600:** bỏ đường VREG 5 V tạo vòng tam giác trong hình người dùng phản ánh. Chân 24 cấp C51 qua đoạn F.Cu; nhánh R5/R7 dùng một đường có điểm rẽ trên B.Cu, không còn vòng và không cắt dọc vùng VMOTOR trên In2.Cu.
- **GND dự kiến:** đã thử bố trí đường thoát ngắn cho 27 tụ, dài khoảng 1,2–2,2 mm, kiểm tra hở chân/pad/via. Đây chỉ là kiểm tra trên bản tạm trong bộ nhớ, chưa thêm GND vào PCB. Khi đi GND phải kiểm tra lại vòng dòng, vùng đồng và điểm thắt.

Việc bố trí tụ gần chân nguồn và đường hồi ngắn tham chiếu [Espressif ESP32-S3 PCB guide](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html). Vùng buck cần hoàn thiện vòng VIN–tụ vào–GND và đường hồi tiếp theo [TI TPS5430 datasheet](https://www.ti.com/lit/ds/symlink/tps5430.pdf) ở bước đi tín hiệu/GND; hiện chưa thể kết luận vòng nguồn hoàn chỉnh.

## Vùng đồng và bề rộng đã kiểm tra

| Nguồn | Lớp phân phối | Hành lang đồng liên tục đã kiểm tra |
|---|---|---|
| 24 V vào công tắc | B.Cu | Vùng cục bộ, nối kín theo KiCad |
| +24 và VH | B.Cu | 2 mm trên hai tuyến trục được chọn |
| VMOTOR sau cầu chì | In2.Cu | 1,2 mm trên tuyến trục motor |
| +5 V | In2.Cu | 5 mm gần nguồn; 3 mm tới nhánh trái |
| +3,3 V logic | B.Cu | 1 mm từ nguồn tới nhánh ESP32 |
| Nguồn Ethernet digital/analog | In2.Cu | Hai miền riêng ở hai phía L4 |

Kiểm tra trên polygon đã được KiCad đổ đồng, co biên bằng nửa bề rộng rồi kiểm tra hai đầu còn cùng một miền liên tục. Phép kiểm tra chỉ xác nhận hành lang hình học ở các tuyến đã chọn; **không bao gồm thermal tại pad, via và mọi nhánh cuối, không phải xác nhận khả năng tải hoặc mô phỏng nhiệt**. Xem `verification/plane-width-audit.json`.

Đầu vào theo người dùng: **24 V, tối đa khoảng 2 A**. Đồng đang khai báo F/B 35 µm, lớp trong 17,5 µm. Các số sụt áp và tăng nhiệt ở báo cáo đường track cũ đã hết hiệu lực sau khi đổi sang polygon; chưa dùng lại để chứng nhận bản mới. Dòng từng nhánh và stackup thực cần kiểm tra trước sản xuất.

## Kết quả kiểm tra

- KiCad 10.0.6 sau refill: **0 kết nối hở trên 12 net đã đi, 0 lỗi DRC mới, 0 lỗi silkscreen**. Giữ nguyên mapping của 844 pad và các file schematic.
- 203 đoạn track, 120 via, 28 vùng đồng. Không có track/via/zone GND, không có track tín hiệu.
- Không chồng courtyard; 257 model 3D không có hộp bao thân chồng nhau. Kiểm tra này phụ thuộc độ đúng của model; một số model vẫn minh họa.
- **Còn 36 lỗi/cảnh báo footprint từ trước:** 20 clearance ở J3/U4, 12 lỗ thermal M1 dưới giới hạn khoan hiện tại, 2 annular và 2 padstack tại chốt cơ khí J4. Không hạ quy tắc để che lỗi.
- Kiểm tra schematic parity: còn **4 cảnh báo cờ loại trừ BOM của TP1–TP4 khác schematic**, đã tồn tại trước bản sửa nguồn; không có lỗi lệch net/pad mới.
- 436 kết nối tín hiệu/GND còn hở. Chưa đi hồi tiếp buck, sense motor và GND nên chưa xác nhận chức năng điện toàn mạch.

## Hình và file duyệt

- `previews/power-polygons-overview.png`: tổng quan ba lớp có đồng nguồn và nhánh ESP32; có bản PDF cùng tên.
- `previews/esp32-decoupling.png`: thứ tự cấp nguồn qua vị trí hai tụ. Nét đứt là GND dự kiến, chưa thực hiện.
- `previews/tb6600-vreg-fix.png`: so sánh trước/sau đoạn vòng VREG.
- `previews/power-24v`, `power-5v`, `power-3v3`: nguồn theo nhóm; `power-front`, `power-inner2`, `power-back`: theo lớp.
- `routing-build/rebuild_power.py`: tái dựng chính xác bản PCB hiện tại ra file riêng, kiểm tra SHA-256.

Người dùng đã duyệt phần nguồn ngày 08/12/2026 và cho phép đi tín hiệu theo khối. GND hoàn thiện sau cùng theo yêu cầu người dùng, nhưng các vị trí đường hồi đã được dành trước và phải được xác nhận lại khi thực hiện.

## Góc đổi hướng và nhánh chữ T — bản hiện tại

Giữ phần đường 5 V người dùng đã chỉnh tay trước khi cập nhật. Thay 4 góc đổi hướng còn xử lý kiểu chêm trong bằng ngang → chéo 45° → dọc có bề rộng đều; bỏ cả phần góc vuông cũ ở mép ngoài. Tại nhánh chữ T nguồn 5 V quanh (110,2;29,5), căn nhánh vào trục đường chính và chêm kín đồng 45° tại cả hai góc lõm. Giữ chỗ nối via/pad và đường cấp qua vị trí tụ; không áp dụng kiểu cắt góc thường làm mất điểm nối.

Sau refill: 0 lỗi DRC mới, 0 hở net nguồn. Vẫn còn 36 lỗi footprint, 4 cảnh báo parity BOM testpoint và 436 kết nối tín hiệu/GND chưa đi như đã nêu trên. Phần nguồn đã được duyệt.

Hình mới: `previews/power-corners-45.png`. Rule đã tách rõ E08a (góc đổi hướng), E08b (nhánh chữ T), E08c (via/pad) trong `PCB_RULES.md`; AGENTS.md yêu cầu đọc trước khi sửa. Dữ liệu kiểm tra: `verification/corner-style-update.json`.

## Lối ra đường nguồn tại pad SMD

Người dùng đã duyệt hình dạng lối ra pad và bản nguồn ngày 08/12/2026. Đã vuốt đồng tại 17 miệng dây trên 15 pad nguồn gồm C31.2, U12.28, C2.1, C56.2, C61.1, C44.1, C57.2, C65.1, C66.1, C67.1, C69.1, C13.2, C14.2, C4.2, C42.2. Tại C31 chân 2, nhánh cấp U12 ra giữa cạnh phải và nhánh xuống via ra giữa cạnh dưới. Xem hình đối chiếu trong `previews/c31-pad-exit.png` và dữ liệu kiểm tra trong `verification/pad-exit.json`.

Tại nhánh chữ T của Net-(D10-A), trục dọc qua L1.2 và C3.1 rộng 1.5 mm, nằm tại X = 110 mm. Đường rẽ tới C2.1 được chêm đồng 45° ở hai góc lõm. Xem `previews/marked-power-junction.png` và `verification/pad-exit-junction-check.json`. Chỗ chuyển từ pad L1 chân 2 sang trục dọc cũng có phần đồng vát riêng. L1 chân 2 được tính riêng ngoài 17 miệng dây trong danh sách trên.

## Cập nhật VIN theo yêu cầu sau duyệt nguồn

Cấp +24 V từ polygon B.Cu qua 10 via Ø0,8 mm/khoan Ø0,4 mm vào polygon đặc F.Cu tại C9.2, C10.2 và chân VIN U1.7. Đường cấp có bề rộng liên tục 1,20 mm từ cụm via tới sát chân VIN. Pad U1.7 rộng 0,60 mm theo footprint. Chừa đường GND ngắn từ hai tụ đầu vào và chân GND U1; GND hoàn thiện ở bước sau.

Đã thay 6 đoạn dây 0,60 mm và thêm 8 via vào cặp via nguồn hiện có. KiCad sau đổ đồng có 0 lỗi mới, 0 hở nguồn, 36 vi phạm footprint cũ, 4 cảnh báo parity testpoint và 436 kết nối còn hở. Xem `previews/buck-vin-polygon.png` và số đo tại `verification/buck-vin-polygon.json`. [Hướng dẫn layout TPS5430, mục 7.4.1](https://www.ti.com/lit/ds/symlink/tps5430.pdf#page=23).

## Sau duyệt nguồn

Phần tín hiệu đầu in đã được bổ sung. Các số liệu trong tài liệu này thuộc mốc duyệt nguồn. Xem `PRINTER-ROUTING.md` và `verification/printer-release.json` để kiểm tra PCB hiện tại.

## Bản sửa nguồn đầu in tại Q1

Chân source Q1.3 nhận +24 V từ mặt dưới qua cụm 12 via công suất. Chân drain Q1.2 cấp VH qua cụm 12 via công suất tới polygon mặt dưới nối tám chân H1.1–H1.8. Via công suất đường kính 0,8 mm, lỗ khoan 0,4 mm, nối đặc với đồng cả hai mặt. Trong polygon nguồn vào còn có một via phụ cũ Ø0,6 mm, khoan Ø0,3 mm.

Khe lõm trên B.Cu giữa trục +24 V và cụm via Q1.3 đã được lấp đồng. Hai đầu cạnh vát 45° tạo góc mở 135°. Xem `previews/q1-24v-bevel.png` và `verification/q1-24v-bevel.json`.

Trên nhánh 3,3 V, góc nhỏ nhất đo được ở vùng IC1.4–C5.2 tăng từ 45,02° lên 134,42°. Hành lang đồng nối hai pad rộng ít nhất 0,95 mm. Xem hình trước và sau trong `previews/3v3-pad-corner.png` và số đo trong `verification/3v3-pad-corner.json`. Xem `PRINTER-ROUTING.md` và `verification/q1-via-copper.json`.
