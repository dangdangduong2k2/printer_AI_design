# Kết quả sửa theo report.md ngày 10/12/2026

PCB máy in 120 × 115 mm, bản `f7afc61f8cc6e4e20688c2ad2301481cd60d9319889096f43dc65b6d5f73356a`. [Báo cáo rà độc lập ban đầu](claude-review/report-v1.md).

![Bốn vị trí trước và sau khi sửa](previews/report10-truoc-sau.png)

| Mục | Kết quả kiểm trên bản bàn giao |
|---|---|
| E08b · Nhánh chữ T | Đã đối chiếu tám tọa độ trong báo cáo và điểm +3,3 V trong log đính kèm. Kiểm lại 24 điểm T/Y trên biên đồng thực, còn 0 khe hở theo phép thử. |
| E08c · EN | Via cần để nối C16.2 xuống B.Cu. Đã dời từ (40,25; 58,25) tới (40,95; 58,25) mm, nối track tới tâm trên F.Cu và B.Cu. |
| E04b · Via nguồn | Hai via +5 của D10 đã dời ra ngoài pad, vành tiếp xúc 100% với đồng +5 ở F.Cu và In2.Cu. Via 3.3VA của C18 đã dời tới (60,95; 22,85) mm. Bỏ hai via nằm trong pad C74.1 và R50.2, kiểm lại các đường GND sẵn có. 177/177 pad GND thuộc cùng nhóm kết nối. |
| E08d · Vai pad | Đã sửa cả các chân IC hẹp. Phép kiểm xét 667 lối dây vào pad SMD có cạnh ngắn lớn hơn bề rộng dây; trên biên đồng hợp nhất không còn góc lõm dưới 132° trong cửa sổ 0,025 mm tại vùng tiếp giáp. Đối chiếu bổ sung các mép đồng mới và các chỗ tiếp giáp nhọn trên cả bo. |
| E03 · Đường hồi | 75/131 net có bằng chứng đường hồi theo hình học. 56 net cần xác minh thêm. Kết quả xét mặt phẳng, đồng cùng lớp và via/chân GND tại điểm chuyển lớp. |
| V02/V05 · Kiểm tra và thư viện | DRC có 0 vi phạm, 0 hở mạch và 0 sai khác schematic. ERC trên cấu hình người dùng KiCad sạch có 0 vi phạm. Thư viện OptoDevice và footprint của U16/U17 đã có sẵn trong project. Bảng thư viện symbol của project nay khai báo thêm Device và power đi cùng KiCad. |

Đã bật cảnh báo thường trực cho dây lệch tâm via, thiếu courtyard và bộ lọc footprint. Khi bật cả kiểm tra loại footprint, KiCad còn báo một cảnh báo tại U1. Footprint này được đánh dấu SMD và có pad xuyên lỗ trong vùng nhiệt. [DRC tiêu chuẩn](verification/report10/drc.json) · [DRC mở rộng](verification/report10/extended-drc.json) · [ERC](verification/report10/erc.json).

Phép đếm vai trong báo cáo gốc thử hai điểm cố định và bỏ qua các polygon đồ họa đồng cùng net. Bảng trên đo cả pad, dây, via, vùng đổ và polygon trên từng lớp. Bề rộng hành lang nguồn đạt 6/6. Cả 105 tuyến chính và 120 nhánh phụ được đếm theo cặp chân đều trong giới hạn năm via. [Số đo via và kết nối](verification/report10/via-metrology.json) · [Tọa độ kiểm tra vai pad](verification/report10/pad-corners.json) · [Chi tiết đường hồi từng net](verification/report10/gnd.json).

Trong 37 quy tắc, 23 đạt, 14 cần xác minh và 0 có vi phạm đã xác nhận. [Bảng đủ 37 quy tắc và mã PCB](verification/whole-opt-37.csv) · [Ảnh toàn bo bốn lớp](previews/board-4-layers.png).
