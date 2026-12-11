# Rà soát độc lập bo máy in theo PCB_RULES.md (lần 2)

Thời điểm rà: bắt đầu 15:32, ghi báo cáo 15:40, ngày 10/12/2026 (giờ máy). Người rà: Claude (rà chéo, không sửa PCB).

Bản được rà: `schematic.kicad_pcb` lưu lúc 15:25 ngày 10/12/2026, SHA-256 `f7afc61f8cc6e4e20688c2ad2301481cd60d9319889096f43dc65b6d5f73356a`, là bản Codex sửa theo báo cáo lần 1 (xem `SUA-THEO-REPORT.md`). Bản lần 1 là `b016449cdbf5…`. Tọa độ là tọa độ KiCad, đơn vị mm.

**Kết luận: các lỗi hình học đã xác nhận ở lần 1 đều đã sửa xong. Không còn vi phạm đã xác nhận ở mức phải sửa ngay.** Còn 4 góc 90° nhỏ ở lối vào pad (mục 3), và E03 vẫn chưa chứng minh được (mục 4). Các thắc mắc cần người dùng chốt nằm ở mục 5.

## 1. Đính chính báo cáo lần 1

Phép kiểm lần 1 chỉ xét dây, pad, via và vùng đổ (zone). Nó bỏ sót các polygon đồng dạng đồ họa (bo có 1471 hình ở bản cũ, 1759 hình ở bản mới), là thứ project dùng để chêm góc và vát vai. Nhận xét này của Codex trong `SUA-THEO-REPORT.md` là đúng.

Lần này tôi dựng lại biên đồng hợp nhất của từng net trên từng lớp (dây + pad + via + zone + polygon đồ họa) và đo lại **cả bản cũ**:

| Mục lần 1 | Lần 1 báo | Đo lại bản cũ bằng biên đồng hợp nhất | Đánh giá |
|---|---|---|---|
| E08b, 8 nhánh T hở | 8 vị trí | 2 vị trí (/IO0 F.Cu và B.Cu) có nêm quá nhỏ; 6 vị trí còn lại đã có nêm | 6/8 là báo nhầm |
| E08d, lối vào pad không có vai | khoảng 550/670 | 76/666 có góc lõm dưới 132° | Báo quá cao |
| E08c, via /EN chạm mép pad | 1 | 1 | Đúng |
| E04b, via trong hoặc lấn pad | 5 via | 5 via | Đúng |
| E03, thiếu GND lớp kề | số đo mục 4 | không đổi | Đúng |

Ảnh `claude-review/tiles1.png` và `tiles2.png` của lần 1 không vẽ polygon đồ họa nên không còn dùng làm bằng chứng. Ảnh lần này (`tiles-v2*.png`) vẽ từ biên đồng hợp nhất.

## 2. Kết quả kiểm bản f7afc61f

| Rule | Kết quả | Số đo |
|---|---|---|
| V02 | Đạt | KiCad 10.0.6, có đổ lại đồng: 0 vi phạm DRC, 0 kết nối hở, 0 sai khác schematic–PCB. ERC: 0 vi phạm (hai cảnh báo `OptoDevice` của lần 1 đã hết). |
| V04 | Đạt | PCB chính trùng SHA-256 với bản giải nén từ `motor-board.kicad_pcb.xz`. 331/331 mã trong `delivery-hashes.json` khớp. |
| E08b | Đạt | 22 điểm T/Y ngoài pad và via, không điểm nào còn góc lõm dưới 132° trong bán kính 1 mm. Tám tọa độ của lần 1 đều đã có nêm 45°. |
| E08c | Đạt | Via /EN đã dời tới (40.95, 58.25), có dây vào tâm trên F.Cu và B.Cu. Không còn via nào bị dây chạm lệch tâm. |
| E04b | Đạt | Hai via +5 của D10 dời tới (100.05, 40.4) và (100.05, 41.6), nằm ngoài pad, nối bằng polygon. Hai via trong pad C74.1 và R50.2 đã bỏ. Via 3.3VA của C18 đã dời. Các cụm via nguồn giữ nguyên: VIN U1 10 via, Q1 13 via +24 và 12 via /VH, VMOTOR 12 + 12. |
| E08d | Đạt phần lớn | 652/667 lối dây vào pad SMD không còn góc lõm dưới 132°. 15 chỗ còn lại xem mục 3. |
| E08e (giới hạn via) | Đạt | Không tuyến chức năng nào quá 5 via. Không có đầu dây cụt, không có via tín hiệu chỉ nối một lớp. |
| E08e (góc và đường vòng) | Chưa kiểm | Tôi chưa quét đường vòng trên toàn bo. Codex cũng ghi mục này "cần xác minh". |
| E03 | Cần xác minh | Không đổi so với lần 1, xem mục 4. |

Tổng số trên bo: 2163 đoạn dây, 706 via (lần 1: 2161 và 708).

## 3. Điểm hình học còn lại (mức thấp)

### 3.1 Bốn góc lõm 90° ở lối vào pad SMD

| Pad | Net | Lớp | Tọa độ lối vào | Hiện trạng |
|---|---|---|---|---|
| C21.2 | 3.3VA | F.Cu | (48.45, 36.425) | Nhánh ngang bên trái gặp vai vát dưới pad, tạo góc 90° |
| R102.2 | Net-(U13-OUT) | F.Cu | (22.7, 82.5875) | Dây dọc gặp đầu vai vát bên phải pad, góc 90° |
| R105.2 | Net-(U14-OUT) | F.Cu | (44.7, 82.5875) | Cùng dạng với R102.2 |
| M1.12 | /IO8 | F.Cu | (33.335, 52.0) | Dây chéo rời đỉnh vai vát, góc 90° giữa dây và cạnh vai |

Ảnh: `claude-review/tiles-v2b.png`.

### 3.2 Mười một chỗ khác dưới 132° nhưng không đáng kể

- U12.4, U12.8, U12.11, U12.15, U12.17, U12.21 (3.3VA) và D13.1 (GND): góc 112,5° với cạnh dài khoảng 0,05 mm, là bậc của vai vát rất nhỏ trên chân IC rộng 0,3 mm.
- R16.2, R15.1, U2.6, M1.35: góc 131,2° đến 131,7°, sát ngưỡng 132° mà Codex dùng và thấp hơn mức 135° ghi trong E08d.

### 3.3 Dây vào pad xuyên lỗ tròn và vào via không có vai

Phép kiểm của Codex chỉ xét 667 lối vào pad SMD. Trên biên đồng hợp nhất còn khoảng 300 góc lõm dưới 132° nằm sát mép pad hoặc mép via: 229 ở mép pad (phần lớn là pad xuyên lỗ tròn của RV1–RV7, P2–P8, H1) và 72 ở mép via. Ví dụ: G1_SET vào RV1.2, RB_LED_A vào RV6.3 (ảnh `tiles-v2c.png`). Có tính là vi phạm hay không tùy phạm vi của E08c/E08d, xem thắc mắc 1.

### 3.4 Via 3.3VA tiếp tuyến với pad R71.2

Via tại (58.625, 21.7) có vành chạm đúng mép pad R71.2 (độ lấn 0,00 mm), nối bằng vai vát. Via nằm ngoài pad nên tôi không xếp là vi phạm E04b.

## 4. E03: đường hồi GND

Chiều dài dây tín hiệu không có đồng GND ở lớp kề (cách 0,21 mm theo stackup):

| Lớp dây | Lớp kề | Tổng (mm) | Thiếu GND kề (mm) |
|---|---|---:|---:|
| F.Cu | In1.Cu | 2676 | 202 |
| B.Cu | In2.Cu | 1328 | 761 |
| In2.Cu | B.Cu | 1396 | 1095 |

Ở các đoạn thiếu, lớp kề phần lớn là plane +3.3 hoặc +5. GND liền trên In1.Cu cách B.Cu và In2.Cu qua lõi 1,065 mm. Net thiếu nhiều nhất: /IO6 (89,5 mm), /M1 (66,2), /IO8 (66,1), /EN (65,3), /MOTOR_RESET (64,2), /CL (61,9), /PULSE (58,7), /SDA (58,3), /KEY (57,1), /IO38 (53,4). Danh sách đủ: `claude-review/audit2-f7afc61f.txt`.

Số của Codex cho bản này: 75/131 net có bằng chứng, 56 net chờ, 153/234 lần chuyển lớp được chứng minh. Hai phép đo độc lập cho cùng kết luận: E03 chưa đạt, chưa có vi phạm được xác nhận, và chưa có tiến triển so với lần 1.

Giới hạn phép đo của tôi: chỉ xét đồng ngay dưới đường tâm dây, chưa xét via stitching tại chỗ đổi lớp.

## 5. Thắc mắc cần người dùng chốt

1. **Phạm vi E08c/E08d.** Vai vát 45° có bắt buộc cho dây vào pad xuyên lỗ tròn và dây vào via không? Nếu có, còn khoảng 300 chỗ phải sửa (mục 3.3). Nếu chỉ áp dụng cho pad SMD thì nên ghi rõ vào rule.
2. **Ngưỡng góc của E08d.** Rule ghi góc tù 135°. Codex kiểm với ngưỡng 132°, và có 4 chỗ ở mức 131°. Dung sai chấp nhận là bao nhiêu? Bốn góc 90° ở mục 3.1 có cần sửa không, hay chấp nhận vì chúng nằm ngoài cửa sổ 0,025 mm mà Codex đo?
3. **Tiêu chí đạt của E03.** Dây trên B.Cu và In2.Cu chạy trên plane +3.3/+5 thay vì GND có được chấp nhận là có đường hồi không (qua tụ bypass), hay bắt buộc phải có GND ở lớp kề? Nếu bắt buộc, cần đổi phân lớp hoặc đi lại khoảng 1850 mm dây. 56 net đang chờ thì ai khép và bằng phép kiểm nào?
4. **E08e phần góc và đường vòng.** Chưa bên nào quét toàn bo. Bạn có muốn tôi làm phép quét độc lập (so chiều dài thực với đường ngắn nhất khả thi cho từng cặp chân) không?
5. **E05 và E05a.** Codex vừa hạ hai mục này từ "Đạt" xuống "Cần xác minh" ở bản mới. E05 ghi chênh diện tích đồng nguồn so với mẫu tối đa 0,518 mm² (trước là 0). Đây là hệ quả của việc dời via D10/C18 hay là thay đổi ngoài ý muốn? Tôi chưa kiểm hai mục này độc lập.
6. **Cảnh báo `footprint_type_mismatch` ở U1.** Footprint đánh dấu SMD nhưng có pad xuyên lỗ ở vùng nhiệt. Sửa thuộc tính footprint hay chấp nhận và ghi vào quyết định của bo?
7. **Số liệu thực còn thiếu.** Các mục E10, E12, E13, M02, M03, M05, C01, C02, C03, C05 vẫn chờ: dòng pha motor, trở kháng từ xưởng, tọa độ Y của lỗ trái (đang dùng 20 mm), chiều cao SW1, mã đặt hàng Q2–Q4, L1, cáp và đầu nối P1. Tôi không kiểm được các mục này từ file.
8. **Quy trình hai bên.** Lúc rà, KiCad đang mở file PCB chính (file khóa lúc 15:26). Bạn muốn Codex sửa tiếp các điểm ở mục 3, hay tôi sửa trực tiếp trên một bản sao rồi bạn duyệt?

## 6. Cách chạy lại phép kiểm

Script và ảnh nằm trong `claude-review/`. Chạy bằng Python đi kèm KiCad, trên một bản sao của PCB:

```
"%LOCALAPPDATA%\Programs\KiCad\10.0\bin\python.exe" claude-review\v2_copper_leg.py <bản-sao>.kicad_pcb <thư-mục-kết-quả>
```

| File | Nội dung |
|---|---|
| `v2_copper_leg.py` | Phép kiểm chính lần 2: biên đồng hợp nhất, nhánh T/Y, góc lõm, lối vào pad SMD, via so với pad. Bỏ qua cạnh ngắn hơn 0,03 mm để loại nhiễu số. |
| `v2_copper.py` | Như trên, không lọc cạnh ngắn. Kết quả thô: `v2_copper.txt`. |
| `v2_render.py` | Vẽ ảnh cận cảnh từ `merged.json` do hai script trên xuất ra |
| `audit2.py` | Số via theo cặp chân, đầu dây cụt, GND lớp kề (mục 4), cụm via nguồn. Kết quả: `audit2-f7afc61f.txt`. |
| `tiles-v2.png`, `tiles-v2b.png`, `tiles-v2c.png` | Ảnh cận cảnh bản mới: 8 nhánh T, via đã dời, các điểm ở mục 3 |
| `audit.py`, `audit3.py`, `audit4.py`, `audit5.py`, `render.py`, `tiles1.png`, `tiles2.png`, `audit4.txt` | Script và ảnh lần 1. Không xét polygon đồ họa, chỉ giữ để đối chiếu. |

Giới hạn: `audit2.py` đi xuyên qua điện trở, diode, cuộn cảm hai chân khi đếm via, nên báo thừa hai cặp qua R118/R119 (RV7.1–RV7.3 và RV7.3–U3.5); đây là đường song song qua trở DNP. Phép dò nhánh T trong `v2_copper*.py` báo nhầm điểm Net-(D1-BOT) (95.7, 20.655) vì nhánh 0,3 mm nhập trục 1,2 mm; biên đồng thực ở đó đã vát, xem `tiles-v2b.png`.
