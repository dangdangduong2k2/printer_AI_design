# Nguồn và tín hiệu đầu in

## Nguồn cấp qua Q1

Chân source Q1.3 nhận +24 V từ mặt dưới qua cụm 12 via công suất. Chân drain Q1.2 cấp VH qua cụm 12 via công suất tới polygon mặt dưới nối tám chân H1.1–H1.8. Via công suất đường kính 0,8 mm, lỗ khoan 0,4 mm, nối đặc với đồng cả hai mặt. Trong polygon nguồn vào còn có một via phụ cũ Ø0,6 mm, khoan Ø0,3 mm.

Khe lõm trên B.Cu giữa trục +24 V và cụm via Q1.3 đã được lấp đồng. Hai đầu cạnh vát 45° tạo góc mở 135°. Xem `previews/q1-24v-bevel.png` và `verification/q1-24v-bevel.json`.

Trên nhánh 3,3 V, góc nhỏ nhất đo được ở vùng IC1.4–C5.2 tăng từ 45,02° lên 134,42°. Hành lang đồng nối hai pad rộng ít nhất 0,95 mm. Xem hình trước và sau trong `previews/3v3-pad-corner.png` và số đo trong `verification/3v3-pad-corner.json`.

Hình `previews/q1-power-vias.png` thể hiện cụm via và đồng đã đổ. Danh sách via, tiếp xúc với polygon và các phép đo nằm ở `verification/q1-via-copper.json`. Bảng kiểm tra hành lang các nguồn nằm ở `verification/plane-width-audit.json`.

## Tín hiệu và kiểm tra

KiCad ghi nhận 36 vi phạm footprint đã có, 4 cảnh báo đối chiếu schematic và 387 kết nối chờ đi trên các khối khác hoặc GND. Tất cả 77 chân thuộc 28 net tín hiệu đầu in đã nối. PCB được kiểm tra lại bằng `kicad-cli pcb drc` sau khi đổ đồng. Xem `verification/printer-drc.json`, `verification/printer-release.json` và `previews/printer-routing.png`.

Khối đầu in có 338 đoạn track, 31 via tín hiệu và 160 vùng đồng vuốt miệng dây vào pad hoặc via. Cả 160 miệng dây đều đạt kiểm tra hai vai sau khi đổ đồng. Chi tiết theo từng vùng nằm trong `verification/printer-pad-tapers.json`. Đã thử đường hồi GND ngắn cho 27 tụ trên bản tạm.

## Đấu nối H1 và điều kiện bật VH

ESP32 dùng logic 3,3 V. U8 cấp từ +5 V. H1.17 cấp +5 V cho logic đầu in; H1.1–H1.8 dùng VH từ nhánh 24 V có đóng cắt. H1.15 và H1.22–H1.30 là GND. Polygon VIN tại U1 nối nguồn B.Cu bằng 10 via Ø0,8 mm, khoan Ø0,4 mm.

| Chân H1 | Tín hiệu | Đấu nối theo schematic |
|---|---|---|
| 9, 10, 11 | DI2, DI1, DO2 | R55 lắp 0 Ω nối H1.11 (DO2) với H1.10 (DI1). |
| 12, 13 | NC, TM1 | Chân 12 để hở. TM1 là đường đo nhiệt. |
| 14, 16 | LAT, CLK | Chốt dữ liệu và clock. |
| 18, 19, 20, 21 | STB1, STB4, STB2, STB3 | Cả bốn nhánh nhận cùng tín hiệu U8.B4 (U8.14), mỗi nhánh qua một điện trở. |

Schematic hiện chưa ghi mã đầu in cụ thể. Trước khi bật VH, cần đối chiếu chiều và cấu hình DO2 với cầu nối R55, cực tính strobe và tải cho phép khi kích đồng thời.

## Mốc đối chiếu trước khi sửa Q1

`verification/printer-power-clearance.json` ghi lại hai đoạn lùi mép đồng gần H1 khi đi tín hiệu trên bản trước. Số liệu của giai đoạn duyệt nguồn ban đầu nằm trong `POWER-REVIEW.md` và các hình có tiền tố `power-`.
