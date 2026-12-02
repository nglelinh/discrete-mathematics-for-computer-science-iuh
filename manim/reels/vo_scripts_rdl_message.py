# Lời dẫn tiếng Việt cho reel Relational Deep Learning, truyền thông điệp (05-07).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Một cơ sở dữ liệu mini có ba bảng: Users, Orders và Products. Mỗi đơn hàng trỏ tới một người dùng và một sản phẩm qua khóa ngoại. Khóa ngoại chính là quan hệ hai ngôi của chương 5.'),
    (18.52, 'nodes',
     'Chuyển sang đồ thị: mỗi dòng của mỗi bảng thành một đỉnh. Hai người dùng, ba đơn hàng, hai sản phẩm: bảy đỉnh. Giá trị đơn hàng trở thành đặc trưng gắn trên đỉnh.'),
    (35.98, 'r1',
     'Khóa ngoại user_id cho quan hệ R1 giữa Orders và Users: O1 và O2 thuộc An, O3 thuộc Bình. Mỗi đơn có đúng một chủ, nên đây là quan hệ nhiều–một, tức một hàm từ Orders sang Users.'),
    (53.45, 'r2',
     'Khóa ngoại prod_id cho quan hệ thứ hai R2 giữa Orders và Products: O1 mua sách, O2 và O3 mua tai nghe. Ba bảng giờ là một đồ thị quan hệ với hai loại cạnh.'),
    (70.92, 'msg',
     'Bước truyền thông điệp: đi ngược quan hệ R1, mỗi đơn gửi giá trị của nó về người dùng sở hữu. U1 nhận hai thông điệp, 200 từ O1 và 500 từ O2. U2 nhận 300 từ O3.'),
    (88.38, 'mean',
     'Gộp các thông điệp bằng phép trung bình. Đặc trưng mới của An là 200 cộng 500 chia 2, bằng 350. Của Bình là 300. Mạng tự học được đúng AVG amount theo user_id, không cần ai viết câu SQL đó.'),
    (105.85, 'inv',
     'Hướng đi của thông điệp chính là quan hệ ngược R1 mũ trừ 1: từ mỗi người dùng tới các đơn của họ. U1 đi tới O1 và O2. U2 đi tới O3. Ngược của một hàm nhiều–một thì không còn là hàm.'),
    (123.32, 'comp',
     'Ghép hai bước: đi theo R1 ngược từ người dùng tới đơn hàng, rồi theo R2 tới sản phẩm. Đó là quan hệ hợp thành R2 hợp R1 ngược. U1 tới cả sách lẫn tai nghe, U2 chỉ tới tai nghe.'),
    (140.77, 'layer2',
     'Ở tầng thứ hai của mạng nơ-ron đồ thị, thông điệp đi đúng đường hợp thành đó theo chiều ngược: đặc trưng của Sách và Tai nghe chảy về U1, còn U2 chỉ nhận từ Tai nghe. Mỗi tầng là thêm một bước hợp thành quan hệ.'),
    (158.22, 'puzzle',
     'Đố bạn: thêm đơn O4, Bình mua sách với giá 100. Sau một bước truyền thông điệp, đặc trưng trung bình mới của Bình là bao nhiêu? Và hợp thành hai bước đưa Bình tới những sản phẩm nào? Viết ra ở bình luận, mình sẽ đọc hết.'),
]
