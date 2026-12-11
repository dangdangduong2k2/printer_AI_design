# Footprint hiện tại

Không còn vị trí thiếu footprint. P1 đã chốt theo mã người dùngF-FPC1M12P-B310,12 chân1mm, cómodel3D. Xem[P1](P1-CONNECTOR.md); việc gán đủ footprint không đồng nghĩa hoàn tấtDRC hay kiểm chứng sản xuất.

## Đã gán footprint

| Vị trí | Linh kiện/nguồn | Cơ khí dùng trên PCB |
|---|---|---|
| L1 |[TGIC CDRH104/1038-220](https://www.thegioiic.com/cuon-cam-dan-smd-cdrh104-1038-220-22uh-3-6a)|Theo[PDF shop đính kèm](https://file.thegioiic.com/upload/documents/1734591036_CDRH104R.pdf): body10,4×10,3×4;pad1,7×3,6;hai tâm9mm. Đã xác minh land pattern. Trang bán ghi OEM, ±20%. [Bảng trên trang bán](https://file.thegioiic.com/upload/large/9259.jpg) trùng dòng Sumida CDRH104RNP-220NC ±30%, với dòng bão hòa 2,85 A (3,60 A điển hình khi L giảm 35%) và dòng tăng nhiệt 2,80 A điển hình (ΔT 40 °C, môi trường 20 °C). [Datasheet Sumida, trang 2](https://products.sumida.com/products/pdf/CDRH104R_202403.pdf#page=2). PDF AIT của shop ghi IDC 2,9 A cho cuộn 22 µH. Cần nhà cung cấp xác nhận mã hàng giao, dòng bão hòa và dòng nhiệt của đúng cuộn 22 µH trước khi duyệt tải. Dòng tối đa 2 A ở nguồn vào 24 V chưa cho biết dòng cuộn cảm của bộ hạ áp.|
| B1 |[HYDZ HY09-5TCE](https://www.hydzelec.com/hydz-classic-small-magnetic-sounder-hy09-5t-product/)|D9×H5,5;pitch4;external-drive magnetic buzzer|
| C2/C8 |[JWCO220µF16V](https://www.thegioiic.com/tu-hoa-220uf-16v-6-3x7mm-xuyen-lo)|D6,3×H7;pitch2,5|
| C6 |[JWCO220µF35V](https://www.thegioiic.com/tu-hoa-220uf-35v-8x12mm-xuyen-lo)|Radial D8×H12;pitch3,5|
| C28 |[JWCO470µF35V](https://www.thegioiic.com/tu-hoa-470uf-35v-10x17mm-xuyen-lo)|D10;pitch5;chừaH20 theo người dùng. Tiêu đề shop17mm, mô tả20mm.|
| P4/P7/P8 |[HY-2A đứng THT](https://www.thegioiic.com/dau-hy-2a-2-0mm-2-chan-thang-xuyen-lo)|2 chân,pitch2,drill0,8|
| P6 |[HY-3A đứng THT](https://www.thegioiic.com/dau-hy-3a-2-0mm-3-chan-thang-xuyen-lo)|3 chân,pitch2,drill0,8|
| P2/P5 |[HY-4A đứng THT](https://www.thegioiic.com/dau-hy-4a-2-0mm-4-chan-thang-xuyen-lo)|4 chân,pitch2,drill0,8|
| P3 |[HY-5A đứng THT](https://www.thegioiic.com/dau-hy-5a-2-0mm-5-chan-thang-xuyen-lo)|5 chân,pitch2,drill0,8|
| PUSB1 |[BF90 USB-B THT](https://www.thegioiic.com/bf90-cong-usb-cai-2-0-type-b-4-chan-cong-90-do-xuyen-lo)|Chân tín hiệu2,5×2mm,drill0,92;shieldpitch12,04/drill2,33|
| JDC1 |[PJ-102AH C3096093](https://www.lcsc.com/product-detail/C3096093.html)|[Drawing Same Sky](https://jp.sameskydevices.com/product/resource/pj-102ah.pdf);1=+VIN,2=GND,3=switch NC|
| S1/S2 |[TGICIC985 nút đỏ](https://www.thegioiic.com/nut-nhan-3x6mm-cao-2-5mm-2-chan-smd-dau-do)|Body6,1×3,6×H2,5;hai tâm pad7,6mm|
| Q1 |[AOD407 AOS](https://www.aosmd.com/sites/default/files/res/datasheets/AOD407.pdf)|TO-252-2;1=G,2=D/tab,3=S|

HY: bản vẽ đủ pitch/chân khoan nhưng không định vị hàng chân so với chiều sâu vỏ. Courtyard chừa5,1mm mỗi phía hàng chân; model3D hiện là CAD BOOMELE HY cùng họ đã căn đúng chân; không phải chứng nhận vỏ OEM TGIC giống tuyệt đối. Xem HY-CONNECTORS-3D.md. Kiểm tra cực theo số chân/net khi làm dây; không dựa màu dây. Buzzer HY09 là loại cần tín hiệu kích, không mặc định tự kêu khi cấpDC; cần đối chiếu cách tạo tone với ngõ điều khiển TCA9535 hiện có.
