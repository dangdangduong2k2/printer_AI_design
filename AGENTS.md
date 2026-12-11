# Hướng dẫn cho project KiCad máy in

Trước khi sửa schematic, footprint, bố trí, đường đồng hoặc hồ sơ sản xuất, đọc [36 quy tắc thiết kế chung](PCB_RULES.md) và [các yêu cầu áp dụng riêng cho bo máy in](PCB_DECISIONS.md). Khi làm bo khác, áp dụng các quy tắc phù hợp với schematic, BOM, cây nguồn và yêu cầu cơ khí của chính bo đó.

Người dùng chọn cách trình bày từng khối schematic bằng dây nối trực tiếp hoặc nhãn net.

Khi chọn phương án đi dây, áp dụng trước hết [ưu tiên tối ưu dây, via và polygon theo E08e](PCB_RULES.md#e08e). Tra E02 khi chọn thứ tự đi nguồn, E04b–E05a khi thiết kế đường cấp qua cụm via và tụ bypass, E08a–E08e khi sửa góc dây hoặc lối vào pad, E12–E13 khi đi giao tiếp vi sai hoặc cách ly. Các giá trị, số chân và vị trí đã chốt cho máy in nằm trong bảng áp dụng.

Khi người dùng chốt một thay đổi, ghi nguyên tắc dùng lại vào bộ quy tắc chung. Ghi thông số hoặc trường hợp cụ thể vào hồ sơ của bo tương ứng. Áp dụng bắt buộc mọi quy tắc có điều kiện phù hợp với bo. Khi có vi phạm, sửa thiết kế và kiểm tra lại. Nếu yêu cầu xung đột với rule đã chốt, dừng phần liên quan, nêu mã rule và chờ người dùng chốt rõ thay đổi trước khi áp dụng.

Với project máy in, nguồn đã được duyệt ngày 08/12/2026. Xem [bản duyệt nguồn](POWER-REVIEW.md) và [bảng kiểm tra theo phiên bản](verification/). Tiếp tục từ bản chính hiện hành. Khi thay đổi layout, bảo vệ các chỉnh sửa đang mở, sao lưu và đồng bộ PCB, ảnh, báo cáo, bản khôi phục và ZIP theo V02–V05.
