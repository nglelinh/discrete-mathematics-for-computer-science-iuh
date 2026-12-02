# Lời dẫn tiếng Việt cho reel đếm không gian khóa, entropy và thời gian phá (07-06).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Một mật khẩu tám chữ cái thường, chọn hoàn toàn ngẫu nhiên. Nghe có vẻ chắc chắn. Nhưng một dàn GPU thử mười tỷ mật khẩu mỗi giây sẽ đoán ra trung bình chỉ trong khoảng mười giây. Hãy đếm để xem vì sao.'),
    (18.52, 'space',
     'Quy tắc nhân: mỗi ô có 26 lựa chọn, tám ô độc lập, nên có 26 mũ 8 mật khẩu, khoảng 209 tỷ. Con số trông lớn, nhưng với máy tính hiện đại thì chưa là gì.'),
    (35.98, 'entropy',
     'Đổi sang bit để dễ so sánh: lấy log cơ số 2 của không gian khóa. Mỗi chữ thường mang khoảng 4 phẩy 7 bit, tám chữ là 37 phẩy 6 bit. Mỗi bit thêm vào nhân đôi công sức của kẻ tấn công.'),
    (53.45, 'time',
     'Tính thời gian: trung bình kẻ tấn công phải thử một nửa không gian. 209 tỷ chia hai, chia mười tỷ mỗi giây, ra khoảng 10 phẩy 4 giây. Đồng hồ chưa kịp chạy hết một quảng cáo.'),
    (70.92, 'passphrase',
     'So với một passphrase gồm bốn từ chọn ngẫu nhiên từ từ điển 2048 từ. Mỗi từ mang 11 bit, bốn từ là 44 bit, GPU cần trung bình gần 15 phút. Thêm một từ nữa là 55 bit, khoảng 21 ngày. Độ dài thắng độ phức tạp.'),
    (88.38, 'pattern',
     'Một mật khẩu tám ký tự đủ chữ hoa, chữ thường, số và ký hiệu có 94 mũ 8 khả năng, 52 bit trên lý thuyết. Nhưng nếu người dùng chọn theo mẫu tên cộng năm sinh cộng chấm than, chỉ còn khoảng một triệu khả năng, 20 bit, phá trong 0 phẩy 05 mili giây.'),
    (105.85, 'slowhash',
     'Tốc độ thử phụ thuộc hàm băm máy chủ dùng. Cùng không gian 94 mũ 8: với MD5 nhanh, GPU mất khoảng 3 phẩy 5 ngày. Với bcrypt hay Argon2 chỉ vài nghìn lần thử mỗi giây, con số nhảy lên gần mười nghìn năm.'),
    (123.32, 'otp',
     'Mã OTP sáu chữ số chỉ có một triệu khả năng, khoảng 20 bit, nếu thử thoải mái thì mất 0 phẩy 1 mili giây. Thứ bảo vệ nó là giới hạn số lần thử: 5 lần mỗi phút cần trung bình 69 ngày, và khóa sau 5 lần sai thì cơ hội chỉ còn 5 phần triệu.'),
    (140.78, 'summary',
     'Gom tất cả lên một trục thời gian logarit. Quy trình luôn là ba bước: đếm không gian khóa thực tế, đổi sang bit bằng log cơ số 2, rồi chia cho tốc độ thử thật. Từ 0 phẩy 05 mili giây tới gần mười nghìn năm, chỉ khác nhau ở phép đếm.'),
    (158.23, 'puzzle',
     'Đố bạn: mật khẩu mười ký tự chọn ngẫu nhiên từ chữ thường và chữ số, tổng 36 ký tự. Nó có bao nhiêu bit entropy, và GPU mười tỷ lần mỗi giây cần trung bình bao lâu để đoán ra? Viết ở bình luận nhé.'),
]
