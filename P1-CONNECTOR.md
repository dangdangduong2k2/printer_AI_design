# P1 — F-FPC1M12P-B310

Theo mã người dùng chọn, P1 dùng **CKMTW F-FPC1M12P-B310 / C2895039**,12 chân, pitch1mm, tiếp điểm dưới, khóa kéo, FFCdày0,30mm. Cófootprint vàCADđúngmã. [Bản vẽ hãng](datasheets/CKMTW-F-FPC1M12P-B310.pdf), [LCSC](https://www.lcsc.com/product-detail/C2895039.html).

12 pad tín hiệu0,6×1,9mm; hai pad giữ vỏ2,5×2,8mm không đánh số/khôngnet. Pin1 đối chiếu hình PCB topview của hãng. Courtyard bao đủ vỏ và chân hàn. Vị trí ở cạnh trái bo chính, tâm courtyard(6;64,4)mm, quay270°: miệng cắm hướng trái, pad1 phía trên vàpad12 phía dưới khi nhìn mặt linh kiện.

| Chân | Nối ZK-7180M |
|---|---|
|1,2|+5V|
|3,4|GND|
|5|EN|
|9|RXD module, từTXESP32|
|10|TXD module, vềRXESP32|
|6,7,8,11,12|Không nối|

Người dùng đã hủy phần bo nhô và lỗ bắt module. ZK nằm ngoàiPCBchính, nối bằngFFC. Giữ mapping1→1,12→12; loại cáp cùng mặt/đối mặt phụ thuộc chiều tiếp điểm hai đầu, cần kiểm tra thông mạch trước cấp điện. Hãng connector chưa công bố dòng/tiếp điểm trongPDF; [ZK](https://www.zk-rfid.com/en/product_show.php?id=84&lm=46) ghi1,5A điển hình/2,5A tối đa. Khả năng chịu dòng và sụt ápFFC ở công suấtRFtối đa chưa xác minh.

## Đồng cấp nguồn và đường hồi tại P1

Hai polygon trên F.Cu nối vào toàn bộ bề rộng 0,60 mm tại đầu pad. Chân 1 và 2 lấy +5 V từ In2.Cu qua 4 via. Chân 3 và 4 hồi GND về In1.Cu qua 4 via. Trước khi sửa, mỗi cực có 2 via. Cả 8 via hiện có đường kính ngoài 0,60 mm, lỗ khoan 0,30 mm và nằm ngoài pad hàn. Trên đồng đã đổ, toàn bộ vành của mỗi via tiếp xúc đặc ở cả hai lớp liên quan. Khe hở nhỏ nhất giữa hai polygon mặt trên là 0,22 mm.

Phía dưới P1, đã cắt 3,36 mm² đồng thừa khỏi polygon +5 V cũ trên In2.Cu. Hành lang nguồn rộng 3,00 mm liên tục qua đoạn chuyển hướng. Tuyến DIR dài 174,268 mm khớp bản người dùng đã sửa. Phép kiểm hình học sau khi đổ đồng xác nhận đường hồi dưới DIR và PULSE vẫn liên tục.

Bản PCB này đã qua DRC KiCad và đối chiếu với schematic. Dòng tải liên tục cho toàn nhánh còn phụ thuộc đầu nối ở hai đầu, cáp FFC và dòng dành cho các tải khác trên rail 5 V. Chưa xác nhận khả năng cấp 2,5 A tại module.

[Đồng tại P1 trên bốn lớp](previews/RFID-P1-5V-truoc-sau.png) · [Mép polygon trước và sau](previews/RFID-mep-5V-In2.png) · [Đo tiếp xúc của tám via](verification/rfid-p1-copper.json) · [Kết quả DRC](verification/rfid-p1-drc.json)
