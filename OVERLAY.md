# Overlay PCB — 08/12/2026

Đã đưa đủ 263 mã linh kiện/lỗ gá lên F.SilkS, cỡ 1 mm, nét 0,15 mm; giữ bản lắp ráp F.Fab. Có nhãn cổng, BOOT/RESET, THR/LED/I SET và các điểm đo. 14 đầu cắm có tam giác chỉ chân 1. Các ký hiệu cực tính từ footprint được giữ và làm sạch quanh pad. Bảng chân P1–P8, H1, nguồn DC và chú giải biến trở/DNP nằm ở B.SilkS, đọc từ mặt dưới; thứ tự là số chân, không suy ra theo trái/phải khi lật bo.

Native DRC với silk clearance 0,15 mm: 0 silk_overlap, 0 silk_over_copper, 0 silk_edge_clearance. Các nét footprint đã đồng bộ vào thư viện project; pad, số chân và model không đổi.

R57 ở (55;36,3), phía trước U5 theo hướng từ U12 xuống thạch anh. U5 ở (55;39,2), dịch xuống 0,7 mm. Courtyard không chồng nhau; khoảng cách thân model R57–U12 khoảng 1,20 mm và R57–U5 khoảng 1,05 mm. Dòng nối /XI và /XO giữ nguyên. Đây là vị trí bố trí; chưa có đường đồng.

Board vẫn 120 × 115 mm, 4 lớp, chưa đi dây. 34 lỗi DRC cũ (20 clearance J3/U4, 12 lỗ thermal M1, 2 annular J4), 2 cảnh báo padstack và 499 kết nối chưa đi dây vẫn còn; không phải bản sản xuất.

Nguồn dựng hiện hành: pcb-build/place_board.py + overlay-artwork.json + overlay_artwork.py. Kết quả kiểm tra: verification/overlay-check.json và pcb-placement-drc.json.


Cập nhật DB9/mặt bấm SW1: [chi tiết cơ khí](CONNECTOR-REVISION.md). **Placement điện chưa đạt để chốt routing**: [các điểm phải sửa](ROUTING-READINESS.md).
