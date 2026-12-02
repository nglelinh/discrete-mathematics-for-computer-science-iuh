# Lời dẫn tiếng Việt cho reel vân tay 8 bit và RAM của bộ lọc xấp xỉ (04-06).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Trình duyệt cần kiểm tra mỗi đường link có nằm trong danh sách 10 triệu URL độc hại hay không. Lưu nguyên danh sách thì quá nặng. Bộ lọc xấp xỉ chỉ trả lời: có thể có, hoặc chắc chắn không.'),
    (18.52, 'fp',
     'Thay vì lưu cả URL, ta băm nó và chỉ giữ một vân tay ngắn 8 bit. Tám bit có 256 giá trị. Mỗi khóa trong tập chỉ tốn đúng 8 bit này.'),
    (35.98, 'compare',
     'Hỏi một URL lạ: băm ra vân tay rồi so từng bit với vân tay đã lưu. Gặp bit khác là loại ngay. Chỉ khi cả 8 bit đều trùng, bộ lọc mới báo có thể có. Xác suất đó là 1 phần 256.'),
    (53.45, 'sim',
     'Mô phỏng thật: 2.560 URL lạ ngẫu nhiên, so với vân tay đã lưu. Kỳ vọng nhầm 2.560 chia 256 bằng 10 lần. Lần chạy này nhầm đúng 10 lần. Tỉ lệ dương tính giả bám sát 1 phần 256.'),
    (70.92, 'floor',
     'Cận dưới lý thuyết thông tin: muốn sai số 1 phần 256 thì mỗi khóa cần ít nhất log hai của 256, bằng 8 bit. Mười triệu khóa nhân 8 bit là 80 triệu bit, đúng 10 megabyte. Không thuật toán nào xuống dưới được.'),
    (88.38, 'bloom',
     'Bloom filter chuẩn tốn khoảng 1,44 lần sàn: 11,54 bit mỗi khóa, tức 14,43 megabyte cho 10 triệu khóa. Dư 44% so với giới hạn lý thuyết.'),
    (105.85, 'fuse',
     'Binary Fuse filter năm 2022 lưu vân tay trực tiếp trong một mảng giải bằng đồ thị băm. Bản 3 hàm băm tốn 9,04 bit mỗi khóa, 11,30 megabyte. Bản 4 hàm băm chỉ 8,64 bit, 10,80 megabyte.'),
    (123.32, 'save',
     'Cùng sai số 1 phần 256, chuyển từ Bloom sang Binary Fuse tiết kiệm từ 3,1 đến 3,6 megabyte cho mỗi 10 triệu khóa. Phần dư so với sàn giảm từ 44% xuống 13% rồi 8%. Nhân lên hàng nghìn máy chủ là hàng chục gigabyte.'),
    (140.78, 'onesided',
     'Điểm then chốt: mọi khóa thật đều có vân tay đã lưu, nên luôn được báo có thể có, không bao giờ bị bỏ sót. Chỉ có người lạ đôi khi bị báo nhầm. Câu trả lời chắc chắn không luôn đúng 100%.'),
    (158.23, 'puzzle',
     'Đố bạn: nếu muốn sai số 1 phần 1024 cho 10 triệu khóa, sàn lý thuyết là bao nhiêu megabyte? Và Bloom chuẩn tốn khoảng bao nhiêu? Viết ra ở bình luận, mình sẽ đọc hết.'),
]
