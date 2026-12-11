# Kiểm tra trước gia công — printer_AI_design R2

**Cập nhật kiểm tra điện ngày 11/12/2026.** Tạm dừng duyệt gia công R2 vì chân ENA của nguồn 5 V thiếu biên khởi động theo TI. Kết quả DRC/CAM bên dưới vẫn áp dụng cho cùng file PCB. [Xem mô phỏng nguồn, tải đầu in, motor và đường hồi SPI](Mo-phong-dien/Bao-cao-mo-phong-R2.md).

Kiểm ngày 11/12/2026 lúc 10:49:52 giờ Việt Nam bằng EasyEDA Pro 4.1.128 qua CLI. File giao trên ổ D có SHA-256 `191f0fa08f70468ebac49cc02286b62efcea05f3a10042ff4249a5bde2b37337`. Bản kiểm tra được giải nén riêng và đối chiếu các bản ghi PCB với file .epro2 trước khi đổ lại đồng.

| Phép kiểm | Kết quả |
|---|---|
| DRC sau khi đổ lại đồng | 0 vi phạm, 0 mục chạy lỗi, 0 đường hở |
| Netlist PCB sau khi mở lại | 264 linh kiện, 810 chân khớp net với netlist schematic đã đối chiếu |
| Gerber và khoan xuất thử | Bốn lớp đồng, hai lớp mask, đường biên khép kín 120 × 115 mm, khoan PTH và NPTH riêng. File via có 733 tọa độ khoan, đường kính nhỏ nhất 0,30 mm. |
| Lỗ M3 trong file khoan NPTH | Ø3,20 mm tại (17,0; 20,0) và (115,5; 29,7) mm theo gốc góc trên trái, Y hướng xuống |
| Trở kháng | Thiết kế theo JLC04161H-7628, 4 lớp, 1,6 mm. MDI dùng track 0,215 mm, khe 0,200 mm; cần chốt chế độ gia công 100 Ω vi sai với xưởng. |

**Quyết định.** Có thể gửi dữ liệu R2 để xưởng kiểm DFM và báo giá. Trước khi duyệt khoan bo mẫu lắp vào máy, cần đo lại tọa độ Y của trụ M3 trái (M03) và chốt stackup/100 Ω Ethernet. Đây là kiểm tra CAM cục bộ; xưởng chưa trả kết quả DFM.

**Khi đặt lắp.** Đối chiếu cáp và mặt tiếp xúc của P1, kích thước USB-B và chiều cao SW1 với vỏ thực. Kiểm tra M1 bản N8 theo firmware, chốt phương án thay C73 ±10% cho yêu cầu gốc ±5%, và bỏ 11 vị trí TUNE/DNP khỏi danh sách lắp. Trước loạt lớn cần xác nhận dòng pha motor, nhiệt của driver TB6600HG và nguồn 24 V khi chạy tải trên mẫu.

Căn cứ cơ khí và điện trong [PCB_DECISIONS.md](../../PCB_DECISIONS.md). [Stackup của JLCPCB](https://jlcpcb.com/impedance).
