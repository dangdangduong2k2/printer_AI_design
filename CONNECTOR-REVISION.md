# DB9 và công tắc — 08/12/2026

Theo mốc người dùng xác nhận, mặt bích DB9 chạm cạnh PCB. J2 giữ tâm X=27,5 mm, góc 180°, dịch Y từ 9,70 xuống 6,35 mm (ra mép 3,35 mm). Mặt bích danh nghĩa ở Y=0; model nhà cung cấp lệch khoảng 0,009 mm do datum/làm tròn, đầu cắm nhô khoảng 5,89 mm. Tất cả pad và model dịch cùng footprint. Dấu chân 1 và mã J2 đi theo; nét in cắt qua mép đã được cắt lại và đồng bộ thư viện.

SW1 vẫn là C61030 / 601-10211BB-W, cùng pad và net. Model minh họa đổi sang mặt bấm hướng -Y, ra cạnh trên bo; chân gập về ba pad X=-7,2/0/+7,2, Y=0. Không xoay toàn bộ model làm chân lệch pad. **Model không phải CAD hãng**: XY dựa footprint nhà cung cấp; chiều cao 15 mm, thân và chi tiết chân là giả định minh họa. Chưa dùng nó để chốt kích thước lỗ vỏ. Lần tải EasyEDA C61030 chỉ có symbol/footprint, không trả model 3D.

Kiểm tra: 257 model không có giao nhau theo hộp bao 3D; 263 mã linh kiện; 0 lỗi silkscreen/library mismatch; không thay net/pad hoặc vị trí 262 footprint còn lại. DRC vẫn còn 34 lỗi, 2 cảnh báo cũ và 499 kết nối chưa đi dây. Bo 120 × 115 mm, 4 lớp, R57 ở trước thạch anh như đã yêu cầu.

Kiểm tra khả năng đi dây phát hiện placement điện chưa đạt; xem [báo cáo](ROUTING-READINESS.md). Các chỉnh DB9/SW1 không thay thế bước tối ưu nguồn, W5500 và USB.
