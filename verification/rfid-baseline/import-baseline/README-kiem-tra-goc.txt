BÁO CÁO LỊCH SỬ TRƯỚC KHI ĐỔI RFID. KHÔNG PHẢI KIỂM TRA BẢN HIỆN TẠI.

KẾT QUẢ CHUYỂN ALTIUM SANG KICAD VÀ MAPPING LINH KIỆN

Cách mở
Giải nén toàn bộ thư mục, mở schematic.kicad_pro bằng KiCad 10, rồi mở schematic.kicad_sch.
Giữ các thư mục libraries, hai file .kicad_sym, sym-lib-table, fp-lib-table và imported-layout.kicad_wks cạnh project.
schematic-preview.pdf là bản xem nhanh một trang A2, đã kiểm tra hình ảnh.
component-mapping.csv liệt kê từng linh kiện, footprint gốc, footprint KiCad và mức bằng chứng.

Chuyển đổi
Dùng bộ nhập Altium gốc của KiCad 10.0.6, không vẽ lại từ ảnh.
KiCad 10.0.6 đã có sẵn trên máy; nâng cấp 10.0.8 chưa thực hiện được do tải xuống bị treo.
File nguồn không thay đổi. SHA256: 680a8b555c4f39d3b0c796e10ee4cefec98dcdd967d947a7786d2cb3833feb1f
Toàn bộ 212 linh kiện được giữ lại, sử dụng 69 symbol linh kiện riêng và 7 symbol nguồn.
Không thay toàn bộ symbol bằng linh kiện gần giống trong thư viện tiêu chuẩn.
Đã xuất symbol nhúng thành thư viện KiCad của project để chỉnh sửa và chia sẻ.
Đã đổi SW? thành SW1, JDC thành JDC1 và đánh số 136 symbol nguồn để hoàn tất annotation.
Các giá trị, số chân, vị trí chân và dây dẫn được giữ nguyên.
Một biểu thức Altium =VALUE được đổi cú pháp thành ${ALTIUM_VALUE}; giá trị PUSB1 vẫn là CONN_USB_B.
Tên chân 8 của J4 được KiCad chuẩn hóa từ CHS GND thành CHS_GND.
Đã xóa khung tên, các trường thông tin và logo Altium theo yêu cầu; giữ nguyên mạch và nhãn RS232.
Worksheet trống tránh hiện thêm khung tên mặc định KiCad.

Đối chiếu điện
681 chân thuộc kiểu hiển thị đang dùng khớp số chân và vị trí đầu nối.
File Altium còn 10 bản ghi chân của kiểu hiển thị thay thế trên 5 tụ hóa; đây không phải 10 chân bị mất.
822 đoạn dây, 195 junction, 148 nhãn net, 136 ký hiệu nguồn, 19 no-connect đều khớp.
Tự dựng lại đồ thị nối dây từ bản ghi Altium rồi so với XML netlist KiCad:
186 nhóm kết nối khớp, gồm 142 nhóm từ hai chân trở lên và 44 nhóm một chân.
Đây là đối chiếu tính nhất quán giữa file nguồn và bản chuyển đổi, không phải chứng nhận mạch hoạt động đúng.

Mapping footprint
193/212 linh kiện đã được gán footprint có dữ liệu hỗ trợ; 19 linh kiện để trống footprint.
187 linh kiện dùng package/pad KiCad tương ứng; một số footprint được đổi số pad để khớp source.
1 linh kiện (DRV8825) dùng land pattern tạo theo bản vẽ TI PWP0028C.
5 linh kiện dùng thư viện đúng mã từ nhà cung cấp: J2, J3, J4, H1, SW1.
Nguồn nhà cung cấp không thay thế phép đo thực tế hoặc xác nhận bản vẽ hãng.
Mỗi footprint đã được KiCad đọc và lưu lại; tập số pad của cả 193 linh kiện khớp tập số chân symbol.
Footprint không được coi là đã kiểm tra kích thước so với PCB gốc vì không có .PcbDoc/.PcbLib.

Những xử lý quan trọng
- D3/D5/D10 SS34, D11 SMAJ5.0A, D6 1N4148WS và LED1: source dùng anode=1, cathode=2.
  Các bản footprint riêng đã đổi số pad, vẫn giữ dấu cathode theo hình học chuẩn.
- D1 PDS760: hai pad anode mang số1,2; pad cathode số3. Hai anode cùng net trong source.
- IC1/IC2: SOT-223 giữ pad tab=4 riêng, nối cùng net với output chân2 như source.
- U3: PWP0028C được giữ đúng biến thể, pad29 là pad tản nhiệt.
  Cần bố trí thermal via và chốt stencil khi làm PCB; bản footprint không tự thiết kế giải nhiệt của board.
- Q2/Q3/Q4: giữ pinout source 1=B,2=E,3=C. BOM không nêu rõ hãng cho S8050/S8550;
  cần đối chiếu đúng biến thể thực tế trước lắp ráp.
- C68: trường Value trong cả schematic và BOM đều trống; không tự điền bằng suy đoán.
  LibRef ghi Cap 0805 10uF 25V, nhưng phải xác nhận trước khi xuất BOM mua hàng.

Kết quả đọc BOM 2026-11-06 BOM printer (1).xlsx
Sheet Manufacturing có 70 dòng linh kiện, tổng212, đủ212 designator.
211/212 linh kiện khớp mã thư viện, giá trị (sau chuẩn hóa chữ hoa/thường) và tên footprint.
BOM được xuất từ PCB pcb1.PcbDoc theo sheet Project Information, không phải từ file schematic đang chuyển.
Dòng14: SW1 có LibRef KCD1-104B, footprint KCD1_104B_4PIN_RA_VISUAL_REF, mô tả4-pin DPST.
Trong schematic: 601-10211BB-W, footprint SW-TH_601-10211BB-W, symbol3 chân.
Comment của dòng14 lại là HR911105A_C12074 (mã RJ45), không phù hợp với công tắc.
ĐÃ CHỐT ngày2026-12-08: người dùng chọn601-10211BB-W, mãJLCPCB C61030 theo link sản phẩm.
SW1 dùng symbol3 chân và footprint SW-TH_601-10211BB-W của thư viện đúngC61030.
Lựa chọn này thay thế thông tin sai khác tại dòng14 của BOM gốc; mâu thuẫnSW1 đã được giải quyết.
Link đã xác nhận: https://jlcpcb.com/partdetail/Made_inChina-601_10211BBW/C61030
Cột LCSC Part và Reference Link trống; dòng8 có các thông báo Column Name Error do mẫu xuất BOM.
BOM không cung cấp thêm pitch chân, lỗ khoan hoặc bản vẽ land pattern cho19 footprint còn thiếu.
BOM xác nhận các giá trị sửa khác tên thư viện: R11/R12=0.2R, R61=12.4k, R2=75k,
R60/R62/R67/R71=49.9R, C30/C36=6.8nF/50V. Đã giữ giá trị instance, không lấy giá trị từ tên symbol.
Workbook gốc chỉ được đọc, không chỉnh sửa hoặc ghi lại.

19 linh kiện chưa gán footprint
- L1: CDRH104
- S1: SW-SMD 3x6 mm
- S2: SW-SMD 3x6 mm
- C28: C8X12mm
- C2: C_6.3x7
- C8: C_6.3x7
- C25: C8X12mm
- P2: HY2.0 4P Header
- P6: HY2.0 3P Header
- P3: HY2.0 5P Header
- P7: HY2.0 2P Header
- P8: HY2.0 2P Header
- P5: HY2.0 4P Header
- P4: HY2.0 2P Header
- PUSB1: USB_B_RA_THD
- P1: HY2.0 4P Header
- JDC1: JACK_DC 5.5 mm
- B1: BUZZER 9055
- C6: C8X12mm
Cần bản vẽ kích thước/land pattern hoặc đúng mã hãng và biến thể để gán tiếp.
Chỉ tên HY2.0, USB-B, kích thước thân tụ hoặc jack5.5mm không đủ xác định toàn bộ pad.

ERC sau chuyển đổi
Không còn lỗi liên kết thư viện symbol hoặc footprint cho các footprint đã gán.
ERC vẫn báo35 lỗi và1248 cảnh báo; chưa phải sơ đồ đã qua sửa lỗi điện.
- power_pin_not_driven: 9 (error)
- pin_not_connected: 25 (error)
- label_dangling: 1 (error)
- endpoint_off_grid: 1170 (warning)
- unconnected_wire_endpoint: 78 (warning)
Cảnh báo lệch grid phát sinh khi giữ nguyên tọa độ nhập Altium trên connection grid50mil của KiCad.
Không dịch chân/dây hoặc tắt kiểm tra để làm sạch ERC. Đồ thị kết nối đã được đối chiếu riêng.
Những chân hở, đầu dây hở, nguồn không có driver và nhãn rỗng cần review thiết kế.
Chi tiết trong verification/erc.json. DRC/layout/thermal và thử nghiệm phần cứng chưa thực hiện vì chưa có PCB.

Nguồn đối chiếu package và thư viện
KiCad footprints: https://github.com/KiCad/kicad-footprints
DigiKey J3: https://github.com/Digi-Key/digikey-kicad-library/blob/master/digikey-footprints.pretty/USB_A_Female_Vertical_RA_73725-0110BLF.kicad_mod
EasyEDA/LCSC: C61030 (SW1), C4943312 (J2), C12074 (J4), C2906001 (H1), qua easyeda2kicad1.0.1.
DRV8825 PWP0028C: https://www.ti.com/lit/ds/symlink/drv8825.pdf (bản vẽ4223582/A, trang31)
TPS5430: https://www.ti.com/lit/ds/symlink/tps5430.pdf
TPD1E10B06: https://www.ti.com/lit/ds/symlink/tpd1e10b06.pdf
ESP32-S3-WROOM-1U: https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf
W5500: https://docs.wiznet.io/img/products/w5500/W5500_ds_v110e.pdf
74HCT245D: https://assets.nexperia.com/documents/data-sheet/74HC_HCT245.pdf
PCF8574T: https://www.nxp.com/docs/en/data-sheet/PCF8574_PCF8574A.pdf
AOD407: https://aosmd.com/res/datasheets/AOD407.pdf
PDS760: https://www.diodes.com/datasheet/download/PDS760.pdf
