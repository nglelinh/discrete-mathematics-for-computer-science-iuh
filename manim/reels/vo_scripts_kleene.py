# Lời dẫn tiếng Việt cho reel định lý Kleene: khử trạng thái, dựng Thompson, vòng tròn tương đương (18-08).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Năm 1956, Kleene chứng minh một điều đẹp: biểu thức chính quy, NFA và DFA mô tả cùng một lớp ngôn ngữ. Nghĩa là ta đổi qua lại giữa ba dạng mà không mất gì. Hôm nay mình đi chiều khó nhất: từ ô-tô-mát trở về biểu thức, bằng cách xoá dần từng trạng thái.'),
    (18.52, 'gnfa',
     'Lấy ví dụ ô-tô-mát đọc chuỗi nhị phân và chấp nhận khi số bit một là chẵn. Có hai trạng thái q không và q một. Ta thêm trạng thái đầu S và trạng thái cuối F, nối bằng cung epsilon. Từ giờ nhãn trên mũi tên được phép là cả một biểu thức chính quy: ta có một GNFA.'),
    (35.98, 'pick',
     'Ta khử q một trước. Hãy xem mọi đường đi ngang qua q một: từ q không đọc một sang q một, ở lại q một đọc không hoặc nhiều số không, rồi đọc một quay về q không. Tức là các đường có dạng một, không sao, một.'),
    (53.45, 'formula',
     'Xoá q một, nhưng phải giữ lại mọi khả năng. Trên q không, đã có vòng lặp nhãn không. Ta cộng thêm đường đi tắt qua q một: một, rồi không sao, rồi một. Nhãn mới của vòng lặp là không cộng một, không sao, một. Công thức tổng quát là R i j cộng R i k nhân R k k sao nhân R k j.'),
    (70.92, 'final',
     'Giờ khử nốt q không. Đường duy nhất từ S tới F là: epsilon, rồi lặp tuỳ ý vòng không cộng một, không sao, một, rồi epsilon. Trên mũi tên cuối cùng còn lại đúng một nhãn: không cộng một không sao một, toàn bộ trong ngoặc, lấy sao. Đó là biểu thức chính quy của ô-tô-mát ban đầu.'),
    (88.38, 'check',
     'Kiểm tra bằng mắt. Chuỗi một không không một: một khối một, không sao, một, hai bit một, khớp. Chuỗi không một một không: tách thành không, một một, không, cũng khớp. Chuỗi một không không chỉ có một bit một, không tách được, và đúng là ô-tô-mát từ chối.'),
    (105.85, 'thompson',
     'Chiều ngược lại dễ hơn nhiều: dựng Thompson. Mỗi biểu thức con là một khối có đúng một cửa vào và một cửa ra. Phép cộng thì rẽ hai nhánh rồi nhập lại. Phép nối thì xếp hai khối liên tiếp. Phép sao thì thêm một đường quay lại và một đường nhảy qua. Chỉ cần cung epsilon là đủ ghép mọi thứ.'),
    (123.32, 'order',
     'Thứ tự khử ảnh hưởng độ dài. Nếu khử q một trước, ta được biểu thức chín ký hiệu. Nếu khử q không trước, ta vẫn ra một biểu thức đúng, nhưng dài gấp đôi, mười tám ký hiệu. Hai biểu thức khác dạng nhưng cùng ngôn ngữ. Mẹo thực hành: khử trạng thái có ít mũi tên trước.'),
    (140.77, 'cycle',
     'Ghép lại thành vòng tròn. Từ biểu thức chính quy, Thompson cho ra ε-NFA. Từ ε-NFA, xây dựng tập con cho ra DFA. Từ DFA, khử trạng thái trả về biểu thức chính quy. Đi hết một vòng là xong chứng minh Kleene. Vì thế muốn chứng minh một ngôn ngữ chính quy, bạn cứ chọn dạng tiện nhất.'),
    (158.22, 'puzzle',
     'Tóm lại: biểu thức chính quy, NFA và DFA là ba cách viết của cùng một lớp ngôn ngữ. Thompson đi từ biểu thức sang ô-tô-mát, khử trạng thái đi ngược lại. Đố bạn: nếu đổi trạng thái chấp nhận thành q một, ô-tô-mát nhận chuỗi có số bit một lẻ. Hãy khử trạng thái để tìm biểu thức chính quy.'),
]
