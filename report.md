# Rà soát độc lập bo máy in theo PCB_RULES.md (lần 3)

Thời điểm rà: bắt đầu 16:14, ghi báo cáo 16:25, ngày 10/12/2026 (giờ máy). Người rà: Claude (rà chéo, không sửa PCB).

Bản được rà: `schematic.kicad_pcb` lưu lúc 16:09 ngày 10/12/2026, SHA-256 `879756590aaf41600477cb85eabeb8892dd1d4822640b328c46d89fd639e061c`. Đây là bản Codex sửa 31 vai pad theo báo cáo lần 2 (xem `SUA-VAI-PAD.md`). Bản lần 2 là `f7afc61f8cc6…`, báo cáo lần 2 lưu tại `claude-review/report-v2.md`. Tọa độ là tọa độ KiCad, đơn vị mm.

**Kết luận: bản sửa không làm hỏng gì, nhưng E08d chưa đạt như `SUA-VAI-PAD.md` ghi.** Trong 31 vai pad được báo là đã sửa, 15 chỗ hết góc thật, 13 chỗ vẫn còn góc dưới 130° (10 chỗ trong đó nhọn hơn trước khi sửa), 3 chỗ không đổi ở mức 131°. Lý do là nhiều polygon chêm mới có cạnh chỉ 0,001–0,01 mm: chúng làm phép đo theo đỉnh báo 135° nhưng hình đồng ở thang gia công vẫn như cũ (mục 2). Ngoài ra còn một nhóm góc mà cả tôi (lần 2) và Codex đều bỏ sót (mục 3).

## 1. Những gì đã kiểm và đúng

| Hạng mục | Kết quả | Số đo |
|---|---|---|
| V02 | Đạt | KiCad 10.0.6, có đổ lại đồng: 0 vi phạm DRC, 0 kết nối hở, 0 sai khác schematic–PCB. ERC chạy tại thư mục project: 0 vi phạm. |
| V04 | Đạt lúc bắt đầu rà | 360/360 mã trong `delivery-hashes.json` khớp. PCB chính, PCB trong ZIP và bản giải nén từ `motor-board.kicad_pcb.xz` cùng SHA-256. Sau khi tôi ghi báo cáo này, `report.md` và các file mới trong `claude-review/` lệch bảng mã băm, Codex cần đồng bộ lại. |
| Phạm vi thay đổi | Đúng như Codex ghi | So với bản lần 2: 2163 đoạn dây, 706 via, 266 footprint, 850 pad, 289 zone đều trùng. Chỉ thêm 49 polygon đồng trên F.Cu, không polygon nào bị bỏ, không polygon nào thiếu net. |
| Góc mới phát sinh | Không có | So biên đồng hợp nhất hai bản: 0 góc lõm mới, 0 mũi nhọn lồi mới. |
| Số via, đầu cụt, GND lớp kề | Không đổi | Kết quả `audit2.py` trùng từng dòng với bản lần 2. |
| Phép quét của Codex | Tái lập được | Quét theo đỉnh, bỏ cạnh dưới 0,03 mm, ngưỡng 134,999°: 0/667 lối vào SMD bị đánh dấu. Tôi ra cùng con số. |

Bộ quy tắc hiện có 36 mã (E11 đã rút). Bảng `verification/pcb-rules-current.csv` ghi 20 đạt, 16 cần xác minh.

## 2. 31 vai pad Codex sửa: đo lại ở thang 0,03 mm

Phép quét theo đỉnh tính góc giữa hai cạnh liền kề của đa giác. Nếu một góc 90° bị cắt bằng một cạnh dài 0,009 mm, phép quét thấy hai đỉnh 135° và báo đạt, dù miếng vát nhỏ hơn nhiều so với độ phân giải ăn mòn của xưởng. Cả 49 polygon mới đều có cạnh ngắn nhất không quá 0,009 mm, diện tích từ 0,0008 đến 0,036 mm² (`claude-review/v3_diff.txt`).

Vì vậy tôi đo lại bằng cách khác: tại mỗi đỉnh, lấy hướng của biên đồng sau khi đi 0,03 mm về mỗi phía rồi tính góc (gọi là đo theo dây cung 0,03 mm). Miếng vát lớn hơn 0,03 mm vẫn cho 135°, miếng vát cỡ micromet thì không che được góc thật.

| Nhóm | Số chỗ | Pad | Góc trước → sau (dây cung 0,03 mm) |
|---|---:|---|---|
| Hết góc thật | 15 | M1.12, M1.18, M1.35, D13.1, R16.1, R16.2, R61.1, R99.1, U2.6, U12.4, U12.8, U12.11, U12.15, U12.17, U12.21 | M1.12: 90° → không còn góc. Các chỗ khác: 112–133° → không còn góc. |
| Vẫn 90° | 2 | R102.2, R105.2 | 90° → 107° (đo với dây cung 0,06 mm vẫn 91°). Miếng vát mới dài khoảng 0,01 mm. |
| Cải thiện một phần | 1 | C21.2 | 90° → 123° (dây cung 0,06 mm: 107°) |
| Nhọn hơn trước | 10 | R50.1, R46.2, R124.1, M1.17, U15.4, R15.1, R40.1, C71.1, C70.1, C48.2 | 131–133° → 114–129°. Nêm mới thoải hơn 45° nên gặp mép dây ở khoảng 115°, đỉnh được cắt bằng cạnh cỡ micromet. |
| Không đổi | 3 | U12.20, U12.22, U12.23 | 131° → 131°, sát ngưỡng, không đáng kể |

Ảnh phóng to từng chỗ: `claude-review/tiles-v3d.png` (ô ±0,12 mm, chấm đỏ là đỉnh góc). So sánh từng pad với số của Codex: chạy `v3_cmp.py`.

Như vậy câu "0/667 lối vào SMD còn góc dưới 135°" trong `SUA-VAI-PAD.md` chỉ đúng với phép quét theo đỉnh. E08d nên giữ ở trạng thái chưa đạt cho tới khi các miếng vát có kích thước gia công được.

## 3. Nhóm góc mà cả hai bên bỏ sót ở lần 2

Bộ lọc "bỏ cạnh ngắn hơn 0,03 mm" (tôi đặt ra ở lần 2, Codex dùng lại) bỏ luôn các góc thật có một cạnh nằm trên cung tròn của via, của góc bo pad, hoặc của đầu dây. Con số "652/667 lối vào SMD đạt" trong báo cáo lần 2 của tôi vì thế quá lạc quan. Đo lại bằng dây cung 0,03 mm, mỗi góc gán cho lối vào gần nhất:

| Loại lối vào | Tổng | Có góc dưới 130° | Dưới 100° | 100–120° | 120–130° |
|---|---:|---:|---:|---:|---:|
| Dây vào pad SMD rộng hơn dây | 667 | 97 (86 pad) | 6 | 62 | 29 |
| Dây vào pad xuyên lỗ | 103 | 59 (49 pad) | 41 | 12 | 6 |
| Dây vào via | 591 | 68 (60 via) | 15 | 50 | 3 |

Bản lần 2 đo cùng cách cho 89 / 59 / 75, tức tổng thể gần như không đổi qua lần sửa này. Danh sách đủ 224 lối vào kèm tọa độ từng góc: `claude-review/goc-loi-vao.csv`. Ảnh mẫu: `claude-review/tiles-v3c.png`.

Các dạng gặp nhiều nhất:

- **Khe chữ V giữa nêm và dây đi chéo** (phần lớn nhóm SMD). Nêm 45° được vẽ cho dây ra thẳng, nhưng dây rẽ chéo ngay sau pad nên cạnh nêm và mép dây tạo khe 90–102°. Ví dụ: R60.2 /RX− (55.54, 22.69), C36.2 /RX+, R28.1, C58.2 /TM1, U5.4, R57.1 /XI.
- **Hai nêm đối đầu** giữa pad và via cách nhau khoảng 0,25 mm, tạo khe 95° ở cả hai bên. Ví dụ: R122.2–via GND (93.25, 70.09), S1.2, S2.2, R121.2.
- **Dây 0,2 mm vào pad xuyên lỗ tròn, không có nêm** (41 lối vào, 97°): RV1–RV7, P3–P8, H1, J2, B1.
- **Dây vào via không có nêm** (khoảng 43 lối vào, 110–113°): /SDA (47.0, 56.0) trên B.Cu và In2.Cu, +5 (78.0, 14.95), /EN trên B.Cu.
- **Dây 0,6 mm vào pad 1,0 mm**: bậc 0,2 mm rơi vào góc bo của pad, khoảng 100°. Phép dây cung xếp phần lớn nhóm này là đạt; tôi nêu để biết, không tính vào bảng.

Các điểm riêng lẻ:

- **Via /EN (40.95, 58.25), F.Cu.** Trục chính của /EN, đoạn (40.875, 57.875)–(40.875, 60.625), đi xuyên vành via lệch tâm 0,075 mm. Một nhánh song song (40.25, 57.55)–(40.95, 58.25) mới vào đúng tâm. Hai đoạn chéo song song cách nhau 0,2 mm là đồng thừa theo E08a. Phép kiểm "dây vào tâm via" của cả hai bên báo đạt vì có nhánh vào tâm. Tôi đã bỏ sót điểm này ở lần 2.
- **Chân RJ45 J4.1 /TX+, J4.2 /TX−, J4.6 RD−.** Dây vi sai ôm quanh pad rồi mới vào, tạo túi hẹp giữa dây và pad, góc khoảng 94° (đo với dây cung 0,06 mm). Xem `tiles-v3c.png`, ô cuối.
- **/W5500_MOSI, B.Cu (65.20, 41.07).** Khe 90° giữa nêm của via và dây chéo.
- **Via 3.3VA tiếp tuyến pad R71.2** tại (58.625, 21.7): không đổi, tôi vẫn không xếp là vi phạm E04b.

Còn 616 góc dưới 130° không gắn với lối vào nào, gần hết nằm trên các vùng đồng nguồn (GND 294, /VH 99, +3.3 92, +24 50, +5 30) ở B.Cu và In2.Cu. Tôi chưa phân loại nhóm này; phần lớn là biên vùng đổ quanh khoảng hở, có thể thuộc E04c chứ không thuộc E08.

## 4. Các mục không đổi so với lần 2

- **E03 (đường hồi GND).** Dây và via không đổi nên số đo giữ nguyên: thiếu GND lớp kề 202 mm trên F.Cu, 761 mm trên B.Cu, 1095 mm trên In2.Cu. Codex ghi 56/131 net và 81/234 chỗ đổi lớp còn mở. Chưa có tiến triển.
- **E08e (góc và đường vòng).** Chưa bên nào quét toàn bo. Giới hạn 5 via vẫn đạt.
- **E05, E05a, E10, E12, E13, M02, M03, M05, C01, C02, C03, C05.** Vẫn chờ số liệu thực hoặc bằng chứng, tôi không kiểm lại ở lần này.

## 5. Thắc mắc cần người dùng chốt

1. **Kích thước tối thiểu của miếng vát (mới).** E08d ghi "vát 45°, góc tù 135°" nhưng không nêu cạnh vát tối thiểu. Miếng vát 0,01 mm có được tính là đạt không? Tôi đề nghị ghi vào rule: cạnh vát tối thiểu 0,1 mm (hoặc một nửa bề rộng dây), và phép kiểm phải đo ở thang 0,03 mm trở lên. Nếu đồng ý, 13 chỗ ở mục 2 cần sửa lại.
2. **Phạm vi E08c/E08d.** Có bắt buộc chêm cho dây vào pad xuyên lỗ tròn và dây vào via không? Nếu có: 59 + 68 lối vào ở mục 3. Khe chữ V giữa nêm và dây chéo ở pad SMD (97 lối vào) có tính là "phần còn lõm" phải chêm theo E08c không?
3. **Ngưỡng góc.** Rule ghi 135°. Tôi đang dùng 130° để trừ sai số đo trên cung tròn. Bạn muốn ngưỡng kiểm chính thức là bao nhiêu?
4. **Via /EN.** Sửa lại cho trục chính đi qua tâm via và bỏ nhánh song song, hay giữ nguyên?
5. **Tiêu chí đạt của E03.** Dây trên B.Cu và In2.Cu chạy trên plane +3.3/+5 có được chấp nhận là có đường hồi (qua tụ bypass) không, hay bắt buộc GND ở lớp kề? Nếu bắt buộc, phải đổi phân lớp hoặc đi lại khoảng 1850 mm dây. 56 net đang mở thì ai khép và bằng phép kiểm nào?
6. **E08e phần góc và đường vòng.** Bạn có muốn tôi làm phép quét độc lập (so chiều dài thực với đường ngắn nhất khả thi cho từng cặp chân) không?
7. **E05 và E05a.** Chênh diện tích đồng 0,518 mm² trên 3.3VA vùng W5500 là hệ quả của việc dời via C18 hay thay đổi ngoài ý muốn? Tôi chưa kiểm hai mục này độc lập.
8. **Cảnh báo `footprint_type_mismatch` ở U1.** Sửa thuộc tính footprint hay chấp nhận và ghi vào quyết định của bo?
9. **Số liệu thực còn thiếu.** Dòng pha motor, trở kháng từ xưởng, tọa độ Y lỗ trái, chiều cao SW1, mã đặt hàng Q2–Q4, L1, cáp và đầu nối P1. Tôi không kiểm được từ file.
10. **Quy trình hai bên.** Codex đang dùng lại phép quét của tôi làm tiêu chí đạt, nên lỗ hổng của phép quét thành lỗ hổng chung. Từ lần này tôi đề nghị dùng `v3_chord.py` làm phép đo góc chung. Bạn muốn Codex sửa tiếp theo `goc-loi-vao.csv`, hay tôi sửa trên một bản sao rồi bạn duyệt?

## 6. Cách chạy lại phép kiểm

Script và ảnh nằm trong `claude-review/`. Chạy bằng Python đi kèm KiCad, trên một bản sao của PCB:

```
"%LOCALAPPDATA%\Programs\KiCad\10.0\bin\python.exe" claude-review\v3_chord.py <bản-sao>.kicad_pcb <kết-quả>.json 0.03
```

| File | Nội dung |
|---|---|
| `v3_chord.py` | Phép đo chính lần 3: góc lõm đo theo dây cung trên biên đồng hợp nhất, gán cho lối vào pad SMD, pad xuyên lỗ, via. Kết quả cả hai bản: `v3_chord.txt`. |
| `goc-loi-vao.csv` | 224 lối vào có góc dưới 130° trên bản 879756, kèm tọa độ từng góc |
| `v3_diff.py`, `v3_diff.txt` | So hai bản PCB: dây, via, footprint, pad, zone, polygon đồng; kích thước 49 polygon mới |
| `v3_corners.py`, `v3_corners.txt` | So góc lõm và mũi nhọn lồi giữa hai bản |
| `v3_cmp.py` | So góc dây cung trước và sau tại 31 vị trí trong `verification/repair-pad/mesures.csv` |
| `v3_copper.py`, `v3_copper_135.txt` | Phép quét theo đỉnh của lần 2 với ngưỡng tùy chọn (tham số thứ ba), dùng để tái lập số của Codex |
| `v3_render.py`, `tiles-v3c.png`, `tiles-v3d.png`, `tiles-v3e.png` | Ảnh cận cảnh có chấm đỏ tại đỉnh góc: các dạng ở mục 3, 12 chỗ Codex sửa, via /EN và MOSI |
| `audit2-879756.txt` | Số via theo cặp chân, đầu cụt, GND lớp kề trên bản này |
| `report-v2.md`, `report-v1.md` | Báo cáo lần 2 và lần 1 |

Giới hạn của phép đo dây cung: góc tại chỗ biên đồng là cung tròn bị đo thấp hơn thực tế khoảng 2–5°, nên tôi dùng ngưỡng 130° thay vì 135°. Mỗi góc chỉ gán cho lối vào gần nhất trong bán kính nửa bề rộng dây cộng 0,30 mm, nên một khe nằm giữa pad và via sát nhau chỉ được đếm một lần. `audit2.py` vẫn báo thừa hai cặp qua trở DNP R118/R119 như đã ghi ở lần 2.
