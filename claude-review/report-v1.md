# Rà soát độc lập bo máy in theo PCB_RULES.md

Ngày rà: 10/12/2026. Người rà: Claude (rà chéo, không sửa PCB).

Bản được rà: `schematic.kicad_pcb`, SHA-256 `b016449cdbf503a1590ee0baeac725588c5dd092c9c9b0a497c8236d503211de`. Tọa độ trong báo cáo là tọa độ KiCad, đơn vị mm.

**Kết luận: chưa đạt hết rule.** DRC sạch, nhưng có vi phạm hình học ở E08b, E08c, E04b, E08d và E03 chưa chứng minh được. Bảng `verification/whole-opt-37.csv` đang ghi các mục E08a–E08d là "Đạt".

**Lưu ý trước khi sửa (V04):** sửa trên bản sao và sao lưu trước khi ghi bản chính. Nếu KiCad đang mở file PCB, bảo vệ chỉnh sửa đang mở trước.

## 1. Vi phạm cần sửa

### 1.1 E08b: nhánh chữ T chưa chêm 45°

Tám vị trí nằm ngoài pad và via, không có đồng cùng net lấp góc lõm.

| # | Net | Lớp | Tọa độ | Hiện trạng |
|---|---|---|---|---|
| 1 | /IO0 | F.Cu | (19.75, 58.75) | T vuông, hai góc lõm 90° hở |
| 2 | /IO0 | B.Cu | (36.5, 41.125) | T vuông, hai góc lõm 90° hở |
| 3 | /MOTOR_EN | B.Cu | (88.125, 75.375) | T vuông, hai góc lõm 90° hở |
| 4 | /MOTOR_TQ | B.Cu | (87.75, 61.0) | T vuông, hai góc lõm 90° hở |
| 5 | /IO8 | In2.Cu | (70.375, 86.625) | T vuông trên trục chéo 45°, hai góc hở |
| 6 | Net-(C37-Pad2) | B.Cu | (54.47, 18.95) | ba nhánh 90°/180°/315°, một góc 90° hở |
| 7 | /BZ | F.Cu | (48.125, 64.0) | nhánh 45° tách khỏi trục thẳng, khe nhọn 45° |
| 8 | Net-(Q3-B) | F.Cu | (35.5, 68.0) | hai nhánh gặp nhau 45° ngay trước pad R18.1 |

Các nhánh T đã chêm đúng để đối chiếu: Net-(D10-A) F.Cu (110.0, 29.5), +5 F.Cu (77.17, 41.3), VREG_5V B.Cu (106.593, 87.0).

### 1.2 E08c: via /EN tại (40.25, 58.25)

Trên F.Cu, via Ø0,6 chỉ chạm góc pad C16.2 khoảng 0,08 mm. Không có dây F.Cu nào đi vào via; đường tâm dây /EN gần nhất cách tâm via 0,625 mm. Trên B.Cu via có dây đi ra bình thường.

DRC không báo vì `track_not_centered_on_via` đang ở mức `ignore` trong `schematic.kicad_pro`.

Chưa xác định via này là mối nối duy nhất của C16.2 xuống B.Cu hay là via thừa. Nếu cần thì dời via ra ngoài pad và kéo dây vào tâm; nếu thừa thì bỏ theo E08e.

### 1.3 E04b: via nằm trên pad hàn

| Net | Via | Pad | Hiện trạng |
|---|---|---|---|
| +5 | (100.6, 40.4) và (100.6, 41.6) | D10.2 | vành via lấn mép pad 0,25 mm, không có dây hay polygon nối trên F.Cu |
| GND | (46.125, 39.5) | C74.1 | tâm via nằm trong pad |
| GND | (95.8, 100.4) | R50.2 | tâm via nằm trong pad |

Via 3.3VA tại (60.95, 23.2) cũng lấn mép C18.2 0,22 mm nhưng có dây nối, mức ưu tiên thấp hơn.

### 1.4 E08d: vai vát 45° chỉ có ở một phần pad

Đếm các chỗ dây hẹp vào pad SMD rộng hơn dây ít nhất 0,25 mm:

| Nhóm net | Đủ hai vai | Một vai | Không có vai |
|---|---:|---:|---:|
| Tín hiệu | 83 | 21 | 358 |
| Nguồn/GND | 12 | 6 | 192 |

Ví dụ có vai: C31.2 (+3.3). Ví dụ không có: R16.1, R16.2, R127.2, R124.2, Q2.1, M1.38, C37.1, C31.1.

**Cần người dùng chốt phạm vi:** E08d áp dụng cho mọi pad hay chỉ các pad đã đánh dấu. Theo câu chữ hiện tại của rule thì chưa đạt.

### 1.5 E03: đường hồi GND chưa chứng minh

Chiều dài dây tín hiệu không có đồng GND ở lớp kề (cách 0,21 mm theo stackup):

| Lớp dây | Lớp kề | Tổng (mm) | Thiếu GND kề (mm) |
|---|---|---:|---:|
| F.Cu | In1.Cu | 2674 | 201 |
| B.Cu | In2.Cu | 1329 | 761 |
| In2.Cu | B.Cu | 1396 | 1095 |

Ở các đoạn thiếu, lớp kề phần lớn là plane +3.3 hoặc +5. GND liền trên In1.Cu cách B.Cu và In2.Cu qua lõi 1,065 mm. Net thiếu nhiều nhất: /IO6 (89,5 mm), /M1 (66,2), /IO8 (66,1), /MOTOR_RESET (64,2), /EN (63,9), /CL (61,9), /PULSE (58,7), /SDA (58,0), /KEY (57,1), /IO38 (53,4). Danh sách đủ trong `claude-review/audit2.txt`.

Kết quả này khớp với ghi nhận "56/131 net chưa đủ bằng chứng" của project. E03 giữ trạng thái "cần xác minh", chưa phải "đạt".

## 2. Hồ sơ chưa khớp phiên bản (V02, V05)

- `verification/whole-opt-37.csv` chạy trên bản `d9e67cb2939c`, chưa chạy lại trên `b016449cdbf5`.
- Dòng V03/V05 trong `PCB_DECISIONS.md` dẫn "Kiểm tra KiCad hiện hành" về `verification/motor-drc.json` (bản 09/12 11:12).
- ERC trên máy rà báo 2 cảnh báo `footprint_link_issues`: thư viện `OptoDevice` của U16, U17 không có trong `fp-lib-table` của project. Hồ sơ ghi 0 ERC. Có thể do bảng thư viện global khác nhau giữa các máy; nên thêm thư viện vào bảng của project để kết quả không phụ thuộc máy.
- Các phép DRC đang tắt: `track_not_centered_on_via`, `footprint_type_mismatch`, `missing_courtyard`, `footprint_filters_mismatch`.

## 3. Đã kiểm và đạt

| Rule | Kết quả đo |
|---|---|
| V02 | KiCad 10.0.6: 0 vi phạm DRC, 0 kết nối hở, 0 sai khác schematic–PCB, kể cả sau khi đổ lại đồng |
| E08e (giới hạn via) | Không tuyến chức năng nào quá 5 via; 18 cặp chân đúng bằng 5. Không có đầu dây cụt. |
| E08a | Không có đoạn dây lệch khỏi bội số 45°. Các góc 90° hai đoạn còn lại đều nằm trong pad hoặc via. |
| E04b, E05a | VIN U1: 10 via Ø0,8/0,4. Q1: 13 via +24 và 12 via /VH. VMOTOR: 12 via tại C26 và 12 via tại C50. |
| E12 | TX±, RX± trên F.Cu, 0 via, rộng 0,215 mm; TX+ và TX− cùng 16,762 mm |
| E13 | Vùng cấm đồng dưới J4 có trên cả bốn lớp |
| M01, M03 | Bo 120 × 115 mm, 4 lớp, 266 footprint ở mặt trên. MH1 (17,0; 20,0), MH2 (115,5; 29,7), khoan Ø3,2. |
| V04 | PCB chính trùng SHA-256 với bản giải nén từ `motor-board.kicad_pcb.xz`; 278/278 mã trong `delivery-hashes.json` khớp |

Không kiểm được từ file: E10, M02, M03 (Y lỗ trái), M05, C01, C02, C03, C05. Các mục này cần mẫu thật hoặc mã linh kiện, như project đã ghi.

## 4. Cách chạy lại phép kiểm

Script và ảnh nằm trong `claude-review/`. Chạy bằng Python đi kèm KiCad, trên một bản sao của PCB:

```
"%LOCALAPPDATA%\Programs\KiCad\10.0\bin\python.exe" claude-review\audit4.py <bản-sao>.kicad_pcb
```

| File | Nội dung |
|---|---|
| `audit4.py` | Nhánh T/Y chưa chêm (mục 1.1), vai pad (1.4), dây chạm via lệch tâm |
| `audit5.py` | Via nằm trong hoặc lấn mép pad SMD (1.2, 1.3) |
| `audit2.py` | Số via theo từng cặp chân, đầu dây cụt, GND lớp kề (1.5), cụm via nguồn |
| `audit.py` | Đường bao, lớp, mặt lắp, lỗ, góc dây, kích cỡ via |
| `audit3.py` + `render.py` | Xuất hình đồng ra JSON và vẽ ảnh cận cảnh |
| `tiles1.png`, `tiles2.png` | Ảnh cận cảnh các vị trí ở mục 1.1–1.4 |

Giới hạn của phép kiểm: `audit2.py` đi xuyên qua điện trở, diode, cuộn cảm hai chân khi đếm via, nên báo thừa hai cặp qua R118/R119 (RV7.1–RV7.3 và RV7.3–U3.5). Đây là đường song song qua trở DNP, không phải tuyến chức năng. Phép đo GND lớp kề chỉ xét đồng ngay dưới đường tâm dây, chưa xét via stitching tại chỗ đổi lớp.
