# Lời dẫn tiếng Việt cho reel bốn viên kẹo và hàm sinh (11-01).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Bốn viên kẹo, ba loại. Dâu tối đa hai, cam phải chẵn, chanh tùy. Có bao nhiêu cách?"),
    (16.65, "plan",
     "Ghi ràng buộc từng loại ra, rồi liệt kê từng bộ có tổng đúng bốn viên."),
    (31.65, "r012",
     "Không lấy dâu: bốn chanh; hai cam hai chanh; hoặc bốn cam."),
    (47.25, "r34",
     "Một dâu: ba chanh, hoặc hai cam một chanh."),
    (62.45, "r56",
     "Hai dâu: hai chanh, hoặc hai cam. Đếm lại: bảy bộ, không thiếu, không trùng."),
    (92.65, "factors",
     "Đóng thành hàm sinh: mỗi loại một nhân tử. Mũ là số viên, hệ số là được chọn hay không. "
     "Dâu 1 cộng x cộng x bình. Cam chỉ số chẵn: 1 cộng x bình cộng x mũ bốn. Chanh tùy ý, chuỗi vô hạn."),
    (108.45, "mid",
     "Nhân hai nhân tử đầu, chỉ giữ đến mũ bốn: 1 cộng x cộng 2x bình cộng x mũ ba cộng 2x mũ bốn."),
    (124.05, "coeff",
     "Nhân tiếp với chanh, lấy hệ số của x mũ bốn: ra đúng bảy, khớp bảy bộ vừa liệt kê."),
    (139.85, "moral",
     "Mũ cộng thành tổng số viên. Hệ số cộng thành số cách. Đó là sức mạnh của hàm sinh."),
    (155.45, "puzzle",
     "Đố bạn: nếu dâu chỉ được tối đa một viên, còn lại bao nhiêu cách? "
     "Viết số ở bình luận, mình sẽ đọc hết."),
]
