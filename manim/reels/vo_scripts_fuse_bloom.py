# Lời dẫn tiếng Việt cho reel ngân sách bit Bloom vs Binary Fuse (09-13).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Một triệu khóa, chấp nhận dương tính giả khoảng 0,39%, tức 2 mũ trừ 8. Bộ lọc xấp xỉ cần bao nhiêu bit cho mỗi khóa?"),
    (18.50, "bound",
     "Cận dưới lý thuyết thông tin: log hai của 1 trên epsilon bằng 8 bit mỗi khóa. Một triệu khóa, đúng 1 megabyte. Không bộ lọc nào rẻ hơn được."),
    (35.95, "eight",
     "Tám bit mã hóa đúng 256 khả năng. Epsilon 2 mũ trừ 8 nghĩa là khoảng một lần báo nhầm trong 256. Đó là cái giá thông tin tối thiểu."),
    (53.40, "bloom",
     "Bloom cổ điển tốn khoảng 1,44 lần cận dưới. 1,44 nhân 8 bằng 11,52 bit mỗi khóa, tức 1,44 megabyte. Dư 44% so với giới hạn lý thuyết."),
    (70.85, "bars",
     "Cùng một triệu khóa, cùng 0,39% dương tính giả: cận dưới một megabyte, Bloom một phẩy bốn bốn. Khoảng trống ở giữa là chỗ Binary Fuse nhắm tới."),
    (88.30, "fuse",
     "Binary Fuse filter, năm 2022: khoảng 1,13 lần cận dưới, 9,04 bit mỗi khóa, 1,13 megabyte. Sát trần lý thuyết hơn nhiều."),
    (105.75, "save",
     "So với Bloom, Fuse tiết kiệm khoảng 21% bộ nhớ, vẫn tra cứu nhanh. Cùng bài toán ngân sách va chạm, mô hình khác, trần bộ nhớ khác."),
    (123.20, "static",
     "Bloom thêm khóa tại chỗ. Fuse giải một hệ tuyến tính trên đồ thị băm, xây một lần rồi chỉ đọc. Đổi tính linh hoạt lấy sát cận dưới thông tin."),
    (140.65, "moral",
     "Cùng epsilon, cận dưới là 8 bit. Bloom dư 44%, Fuse chỉ dư khoảng 13%. Chọn đúng mô hình toán rời rạc quyết định trần bộ nhớ."),
    (158.10, "puzzle",
     "Đố bạn: nếu epsilon bằng 2 mũ trừ 10, khoảng 0,1%, cận dưới là bao nhiêu bit mỗi khóa? Bloom tốn khoảng bao nhiêu bit? "
     "Viết hai số ở bình luận, mình sẽ đọc hết."),
]
