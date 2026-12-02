# Lời dẫn tiếng Việt cho reel trao đổi khoá Diffie-Hellman (15-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Alice và Bob muốn có chung một khoá bí mật để mã hoá tin nhắn. Rắc rối là mọi thứ họ gửi cho nhau đều bị Eve đọc được. Nghe như bất khả thi, đúng không? Năm 1976, Diffie và Hellman chỉ ra cách làm.'),
    (18.52, 'paint',
     'Hình dung bằng sơn. Cả hai công khai một màu vàng chung. Alice trộn thêm màu đỏ bí mật, Bob trộn màu xanh bí mật, rồi gửi hỗn hợp cho nhau. Mỗi người trộn tiếp màu bí mật của mình vào hỗn hợp nhận được, và cả hai ra cùng một màu nâu.'),
    (35.98, 'clock',
     'Phiên bản toán học dùng một đồng hồ 23 giờ. Màu vàng chung là số 5. Mỗi bước, nhân thêm 5 rồi lấy dư khi chia 23. Chấm sáng nhảy lung tung khắp mặt đồng hồ, ghé đủ 22 giờ khác không. Tính xuôi thì dễ, nhưng nhìn vị trí để đoán đã nhảy bao nhiêu bước thì rất khó.'),
    (53.45, 'alice',
     'Alice chọn một số bí mật, a bằng 6. Cô bắt đầu từ 1 và nhảy sáu bước nhân 5 trên đồng hồ: 5, 2, 10, 4, 20, rồi 8. Cô công bố vị trí cuối, A bằng 8, nhưng giữ kín số bước.'),
    (70.92, 'bob',
     'Bob chọn số bí mật b bằng 15 và nhảy mười lăm bước nhân 5. Anh dừng ở 19 và công bố B bằng 19. Giờ Eve thấy bốn con số: 23, 5, 8 và 19. Cô không thấy 6 hay 15.'),
    (88.38, 'shared',
     'Giờ Alice lấy số 19 của Bob làm bước nhảy, nhân 19 sáu lần, và dừng ở 2. Bob lấy số 8 của Alice, nhân 8 mười lăm lần, cũng dừng ở 2. Vì cả hai đều đang tính 5 mũ 6 nhân 15. Khoá chung bằng 2 chưa từng đi qua mạng.'),
    (105.85, 'eve',
     'Eve muốn tìm số bước của Alice từ con số 8. Đó là bài toán logarit rời rạc. Với đồng hồ 23 giờ, cô thử lần lượt và sáu lần là ra. Nhưng ngoài đời, p là số nguyên tố dài 2048 bit, số khả năng cần thử lớn cỡ mười mũ 616. Không máy nào thử hết.'),
    (123.32, 'fastpow',
     'Còn Alice và Bob tính nhanh bằng cách nào khi số mũ khổng lồ? Bình phương liên tiếp. Viết 15 thành tám cộng bốn cộng hai cộng một. Bình phương ba lần: 5, 2, 4, 16. Nhân bốn số đó lại được 19. Số phép tính chỉ tăng theo số chữ số của số mũ.'),
    (140.77, 'history',
     'Toàn bộ câu chuyện này đi một chặng hai nghìn ba trăm năm. Euclid nghiên cứu số nguyên tố. Gauss viết về đồng dư năm 1801. Diffie và Hellman năm 1976, RSA năm 1977, và đến 2009 Bitcoin ghép băm với chữ ký số. Toán thuần tuý hoá thành hạ tầng của internet.'),
    (158.22, 'puzzle',
     'Tóm lại: mỗi người công bố g mũ số bí mật của mình, rồi lũy thừa con số nhận được bằng số bí mật đó, và cả hai cùng ra g mũ a nhân b. Đố bạn: vẫn p bằng 23, g bằng 5; Alice chọn a bằng 3, Bob chọn b bằng 7. A, B và khoá chung bằng bao nhiêu?'),
]
