# Lời dẫn tiếng Việt cho reel bao hàm–loại trừ 3 vị trí băm (11-06).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Ba vị trí băm độc lập, mỗi chỗ mang bit 1 với xác suất 0,2. Muốn loại đúng một phần tử lạ, cần ít nhất một bit không. Xác suất đó tính thế nào?"),
    (18.50, "setup",
     "Gọi A i là biến cố vị trí i đang bằng không. Mỗi biến cố có xác suất 0,8, và ba vị trí độc lập với nhau."),
    (35.95, "loose",
     "Nếu chỉ cộng 3 nhân 0,8, ra 2,40 — lớn hơn 1, vô lý. Cận hợp quá lỏng vì đếm trùng những phần giao nhau."),
    (53.40, "singles",
     "Bao hàm–loại trừ bắt đầu bằng tổng từng biến cố: 3 nhân 0,8 bằng 2,40. Đếm đủ, nhưng còn đếm trùng các cặp."),
    (70.85, "pairs",
     "Mỗi cặp giao có xác suất 0,8 bình phương, bằng 0,64. Ba cặp, trừ 1,92. Còn 2,40 trừ 1,92 bằng 0,48."),
    (88.30, "triple",
     "Bộ ba bị trừ quá, phải cộng lại: 0,8 lập phương bằng 0,512. 0,48 cộng 0,512 bằng 0,992."),
    (105.75, "union",
     "Xác suất có ít nhất một bit không, đúng 0,992. Gần như luôn loại đúng phần tử ngoại lai."),
    (123.20, "fp",
     "Phần tử chỉ lọt qua nhầm khi cả ba vị trí đều là 1. Epsilon bằng 1 trừ 0,992, tức 0,008."),
    (140.65, "moral",
     "Muốn đạt epsilon 0,008, cận đếm đòi hỏi ít nhất khoảng 6,97 bit mỗi khóa. Đó là mốc Binary Fuse dùng để so mức dư 8 đến 13%."),
    (158.10, "puzzle",
     "Đố bạn: nếu chỉ còn hai vị trí băm, cùng xác suất 0,8, bao hàm–loại trừ cho ra xác suất loại đúng bao nhiêu? Epsilon bằng bao nhiêu? "
     "Viết hai số ở bình luận, mình sẽ đọc hết."),
]
