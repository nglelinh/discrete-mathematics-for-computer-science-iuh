# Lời dẫn tiếng Việt cho reel mã đi tuần 5x5, quy tắc Warnsdorf (09-12).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Bàn 8 nhân 8, sáu mươi tư ô. Vét cạn nở thành cây 8 mũ 64. Vì sao chọn ô chật hẹp nhất trước lại tìm được đường đi?"),
    (18.50, "three",
     "Bàn 3 nhân 3: ô giữa không nhảy được nước mã nào, bậc bằng 0. Đồ thị không liên thông, không có đường đi qua đủ 9 ô."),
    (35.95, "deg",
     "Trên bàn lớn, ô góc chỉ có 2 láng giềng, ô giữa có tới 8. Nếu để sót góc đến cuối, rất dễ mất hết lối vào."),
    (53.40, "start",
     "Bàn 5 nhân 5, mã đứng góc (0, 0). Hai ô kế tiếp hợp lệ: (1, 2) và (2, 1). Cả hai đều còn 5 lối thoát. Chọn (1, 2)."),
    (70.85, "step1",
     "Hai ô đối xứng, cùng W bằng 5. Warnsdorf cho phép phá hòa theo thứ tự cố định. Ta đi tới (1, 2)."),
    (88.30, "cands",
     "Từ (1, 2) có năm ứng viên. Ô góc (0, 4) chỉ còn một lối thoát. Các ô khác còn 2 hoặc 4. Warnsdorf chọn ngay ô chật nhất."),
    (105.75, "pick",
     "Đi tới (0, 4). Ô góc được ghé khi còn đúng một lối vào. Quy tắc: luôn vào ô có số lối thoát chưa thăm nhỏ nhất."),
    (123.20, "trap",
     "Nếu bỏ góc, đi vào giữa bàn trước, lát nữa (0, 4) mất nốt lối vào duy nhất và cả nhánh tìm kiếm sụp. Phải quay lui."),
    (140.65, "moral",
     "Warnsdorf quét sát mép, giữ vùng giữa giàu lối thoát làm đệm cho nước cuối. Cùng nguyên lý fail-first: chọn chỗ ít lựa chọn nhất trước."),
    (158.10, "puzzle",
     "Đố bạn: sau ba nước (0, 0) tới (1, 2) tới (0, 4), từ góc đó lối thoát duy nhất còn lại là ô nào? "
     "Viết tọa độ ở bình luận, mình sẽ đọc hết."),
]
