# Dựng lại bản bố trí

Chạy `python pcb-build/place_board.py` khi KiCad đóng. CầnPython vàskillkicad-clean-pcb; có thểđặtKCP_SKILL. Footprint/model đãđónggói. Generator kiểmtrahash4schematic, dựngbo120×115mm/4lớp,261linhkiện+2lỗM3, giữ11DNP/P1FPC/HYmodels vàkiểmtracourtyard/vít/mép.

Outputchỉlà `pcb-build/schematic.kicad_pcb` và `placement.json`, khôngghiđèbochính. `baseline-placement.json` chỉdùngtâmcổng/lỗ vànhóm; `placement.json` làbốtríhiệntại. Nếu sửa schematic phải xuấtlạinetlist/source-parts, khôngbỏhashguard. Candidate dùngKIPRJMODprojectchính; đặttrongthưmụcproject đểxem3D. Khôngautoroute.


Overlay được giữ trong `overlay-artwork.json` và áp dụng bằng `overlay_artwork.py`. Sửa nhãn tại nguồn này; generator đã giữ R57 tại (55;36,3) và U5 tại (55;39,2). Các thư viện project đã đồng bộ phần nét in, không đổi pad. Đây là bộ dựng hiện hành; không chạy lại các script lịch sử trong work/compact-board để ghi đè.
