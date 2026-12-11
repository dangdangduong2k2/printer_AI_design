# Bố trí PCB 120 × 115 mm — bản hiện tại

Bo chữ nhật **120×115mm,4 lớp**, không còn phần nhô hoặc lỗ bắt moduleZK. Hàng cổng và hai lỗM3 giữ nguyên. P1ở cạnh trái, miệng cắm hướng ra ngoài; đã có footprint/3D F-FPC1M12P-B310. P2–P8 cómodelHY vỏ trắng và tiếp điểm.

Các khối nguồn/motor ở phải, MCU/I/O giữa bo, RFID/panel trái, cảm biến phía dưới. RV3386P thấp; giữ11trởDNP. C35/C58 vàR43 đã dịch trái để cáchH1 nhiều hơn; R12dịch lên1mm để tăng khoảng cách vớiR11.

[3D](pcb-previews/board-3d.png) · [Bố trí](pcb-previews/placement-overview.png) · [In1:1 A4](pcb-previews/schematic_fit_check_1to1_A4.pdf) · [P1](P1-CONNECTOR.md). In100%/Actualsize, đo lại đường viền trước thử lắp.

| Kiểm tra | Kết quả |
|---|---|
| Footprint |261 linh kiện điện +2 lỗM3; không còn vị trí thiếufootprint|
| Pad/net |825 pad,0 sai net; không thay mạch điện|
| Courtyard/mép/vít |0 va chạm|
| 3D |257 model hợp lệ; một số model đơn giản/minh họa|
| DRC |34 lỗi,2 cảnh báo cũ;499 kết nối chưa đi dây|
| Copper |0 track,0 via,0 zone|

Xem[kiểm tra khoảng cách](SPACING-CHECK.md). Những số liệu3D chỉ theo model hiện có, chưa chứng nhận cơ khíOEM/tản nhiệt. DRCcũ:20clearanceJ3/U4,12lỗthermalM1,2annularJ4;2padstack (silkscreen đã sửa). ERCđiện trước lần chỉnh cơ khí:33lỗi/967cảnh báo. Không dùng bản bố trí này để sản xuất.

MH1=(17;20)mm, MH2=(115,5;29,7)mm; Ø3,2. Y20 củaMH1 vẫn chưa được xác nhận. Cần hoàn tất tản nhiệt, dòng motor/FFC, thử tải nguồn vàstackup/impedance trước đi dây/sản xuất.


Cập nhật overlay và vị trí R57/U5: xem [OVERLAY.md](OVERLAY.md). Kiểm tra hiện tại còn 34 lỗi điện/cơ khí và 2 cảnh báo padstack từ trước; không còn cảnh báo silkscreen.


Cập nhật DB9/mặt bấm SW1: [chi tiết cơ khí](CONNECTOR-REVISION.md). **Placement điện chưa đạt để chốt routing**: [các điểm phải sửa](ROUTING-READINESS.md).
