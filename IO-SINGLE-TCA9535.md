# Một IC mở rộng I/O — U9 TCA9535PWR

U9 **TCA9535PWR** thay cả U9 PCF8574T và U18 TCA9534PWR. Bản hiện tại chỉ có **một IC mở rộng I/O**, nguồn 3,3 V, **16 I/O trong vỏ TSSOP24**; đang dùng 11 chân, còn 5 chân dự phòng. Địa chỉ I²C 7-bit **0x26**, với A2=A1=HIGH, A0=LOW. Giữ địa chỉ từng dùng cho U9 nhưng giao thức thanh ghi đã thay đổi.

Mở trang **ONE16-BIT IO EXPANDER** trong schematic chính. Các linh kiện nối với IC bằng dây trực tiếp; liên kết giữa các trang dùng chân phân cấp. Trang motor vẫn có dây nối trực tiếp tới TB6600HG.

## Bảng chân sử dụng

| Port | Chân IC | Tín hiệu | Hướng / ý nghĩa |
|---|---:|---|---|
| P00 | 4 | M2 → TB6600 M3 | Output, bit0 chọn microstep |
| P01 | 5 | M1 → TB6600 M2 | Output, bit1 chọn microstep |
| P02 | 6 | M0 → TB6600 M1 | Output, bit2 chọn microstep |
| P03 | 7 | Green qua R124 | Output, LOW bật đèn |
| P04 | 8 | Red qua R125 | Output, LOW bật đèn |
| P05 | 9 | BZ | Output, HIGH bật buzzer |
| P06 | 10 | CL | **Input**, giữ đầu cắm/cảm biến cũ |
| P07 | 11 | KEY | **Input**, giữ đầu cắm/nút cũ |
| P10 | 13 | MOTOR_EN → U3.18 | Output, HIGH bật driver |
| P11 | 14 | MOTOR_RESET → U3.19 | Output, LOW reset |
| P12 | 15 | MOTOR_TQ → U3.3 | Output, HIGH100% / LOW30% |
| P13–P17 | 16–20 | SPARE3–SPARE7 | 5 I/O dự phòng, pull-down100 kΩ; chưa đưa ra đầu cắm |

SCL chân22, SDA chân23 nối bus ESP32 hiện có. **STEP/PULSE GPIO39 và DIR GPIO40 nối trực tiếp TB6600HG**, không đi qua TCA9535. Giữ tốc độ I²C ban đầu 100 kHz và kiểm tra rise time trên PCB thực.

## Điều chỉnh linh kiện phụ trợ

- Giữ R92/R93/R94 kéo mode lên HIGH: mặc định `111` là standby của TB6600HG.
- Giữ R121/R122/R123 ở trang motor kéo ENABLE/RESET/TQ xuống LOW lúc U9 chưa cấu hình.
- Thêm R124/R125 **1 kΩ** nối tiếp tới base Q2/Q4. Hai transistor S8550 vẫn ở trang chính; không nối output push-pull trực tiếp vào base.
- R90/R91 kéo base đèn lên nguồn để đèn mặc định tắt. R89 chuyển sang **pull-down10 kΩ** để buzzer mặc định tắt.
- CL/KEY giữ pull-up và các điện trở100 Ω/đầu cắm ngoài như bản cũ. Không cấu hình hai port này thành output.
- R126–R130 **100 kΩ** giữ năm chân dự phòng có mức xác định lúc khởi động. Khi dùng sau này, kiểm tra tải/polarity rồi cấu hình lại hướng chân.
- R80/R97/R98 cũ đã bỏ. **R131=10 kΩ kéo A0 (chân21) xuống GND; R132/R133=10 kΩ kéo riêng A1 (chân2) và A2 (chân3) lên3,3 V.** Mã địa chỉ vẫn `110`, I²C7-bit `0x26`. Bỏ U18 và C73. U9 dùng C68=1 µF/16 V và C69=100 nF/16 V; C68 trước đó bị trống giá trị.

## Firmware mới

TCA9535 dùng hai bank8bit; **không gửi trực tiếp một byte như PCF8574**. Cũng không dùng địa chỉ thanh ghi của TCA9534 đã loại bỏ.

| Thanh ghi | Địa chỉ | Giá trị khởi tạo |
|---|---|---|
| Input Port0 | 0x00 | Đọc CL bit6, KEY bit7 |
| Input Port1 | 0x01 | Đọc chân bank1 nếu cần |
| Output Port0 | 0x02 | **0x1F**: standby111, đèn tắt, buzzer tắt |
| Output Port1 | 0x03 | **0x00**: EN=0, RESET=0, TQ=0 |
| Polarity Port0/1 | 0x04/0x05 | 0x00, không đảo input |
| Configuration Port0 | 0x06 | **0xC0**: P06/P07 input, sáu chân còn lại output |
| Configuration Port1 | 0x07 | **0xF8**: P10/P11/P12 output, năm chân dự phòng input |

Thứ tự: giữ STEP=0 → ghi Output1=00 → Output0=1F → Polarity0/1=00 → Config0=C0 → Config1=F8. **Nạp mức output an toàn trước khi đổi chân sang output.** Kiểm tra ACK/lỗi I²C; không bật motor nếu khởi tạo thất bại. Khi chỉ reset ESP32 mà U9 vẫn có nguồn, U9 có thể giữ trạng thái trước, vì vậy thực hiện lại bước disable ngay khi khởi tạo.

Chọn microstep bằng `out0 = (out0_shadow & 0xF8) | mode`, rồi ghi thanh ghi **0x02**. Giữ nguyên bit3/4/5 điều khiển đèn/buzzer. Bảng `mode`: 0/7=standby, 1=full, 2=half-A, 3=half-B, 4=1/4, 5=1/8, 6=1/16.

Điều khiển motor dùng **Output Port1, thanh ghi0x03**. Sau khi chọn mode, kiểm tra nguồn/VREF và chờ ổn định: ghi `0x05` (EN=1, RESET=0, TQ=1), chờ1 ms, ghi `0x07` rồi mới phát STEP. Mức dòng100% chỉ dùng sau khi đã xác nhận dòng motor. Giữ EN=0 khi cấp/ngắt24 V; dừng STEP/reset pha trước khi đổi microstep. Không tự chạy lại sau lỗi nguồn.

## Kiểm tra và giới hạn

Native netlist có đúng **một U9 TCA9535PWR**, không còn U18/TCA9534 hay PCF8574. Đã đối chiếu142 chân của khối motor+I/O; 242 linh kiện ngoài phần thay thế giữ nguyên kết nối. Schematic optical và thư viện RFID giữ nguyên byte.

Các trang I/O, motor, optical đều **0 lỗi/0 cảnh báo ERC**. Toàn project còn **33 lỗi, 967 cảnh báo** kế thừa từ sơ đồ nhập ban đầu. Báo cáo hiện tại: `verification/io-verification.json`; netlist và ERC đầy đủ ở cùng thư mục. Chưa có kiểm tra phần cứng hoặc PCB. Dòng định mức motor và các footprint đầu cắm còn thiếu dữ liệu vẫn chưa được xác nhận.

Nguồn đối chiếu: [TI TCA9535 datasheet, PW24 pinout và register map](https://www.ti.com/lit/ds/symlink/tca9535.pdf). Dùng footprint KiCad `Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm` cho mã **TCA9535PWR**; không thay bằng package QFN hoặc SSOP mà giữ nguyên footprint.
