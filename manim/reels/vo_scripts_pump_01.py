# Lời dẫn tiếng Việt cho reel bổ đề bơm và chứng minh 0^n 1^n không chính quy (18-09).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Xét ngôn ngữ gồm n số không rồi đúng n số một. Để kiểm tra, máy phải nhớ đã đọc bao nhiêu số không, mà n có thể lớn tùy ý. Ô-tô-mát hữu hạn chỉ có số trạng thái cố định, vậy nó có làm được không? Bổ đề bơm sẽ cho câu trả lời.'),
    (18.52, 'pigeon',
     'Giả sử có DFA với p trạng thái. Đọc p ký tự thì thăm p cộng một trạng thái, theo nguyên lý chuồng bồ câu phải có trạng thái lặp lại. Ở đây q một xuất hiện hai lần. Đoạn đường giữa hai lần ghé q một là một vòng lặp, và ta có thể quay vòng đó bao nhiêu lần tùy ý.'),
    (35.98, 'lemma',
     'Bổ đề bơm: nếu L chính quy thì có hằng số p sao cho mọi chuỗi s trong L dài ít nhất p đều tách được thành x, y, z. Phần x và y nằm gọn trong p ký tự đầu, y không rỗng, và lặp y bao nhiêu lần, kể cả không lần, chuỗi vẫn thuộc L.'),
    (53.45, 'game',
     'Dùng bổ đề để chứng minh một ngôn ngữ không chính quy giống như một trò chơi hai người. Đối thủ chọn p. Bạn chọn chuỗi s phụ thuộc p. Đối thủ tách s thành x, y, z theo cách có lợi nhất cho họ. Bạn chọn số lần bơm i để phá vỡ. Nếu bạn thắng với mọi cách tách thì ngôn ngữ không chính quy.'),
    (70.92, 'choose',
     'Bạn chọn chuỗi s bằng p số không rồi p số một. Chuỗi này thuộc ngôn ngữ và dài hai p, đủ dài. Lưu ý, phải viết s theo p, vì p là ẩn số do đối thủ đưa ra. Ở hình, p bằng năm chỉ để minh họa.'),
    (88.38, 'split',
     'Đối thủ phải tách s thành x, y, z với x và y nằm trong p ký tự đầu. Mà p ký tự đầu toàn là số không, nên y cũng toàn số không, giả sử k số không với k lớn hơn hoặc bằng một. Dù đối thủ chọn cách nào, y vẫn có dạng đó.'),
    (105.85, 'pump',
     'Bây giờ bạn chọn i bằng hai, lặp y thêm một lần. Chuỗi mới là p cộng k số không, rồi p số một. Trong hình minh họa, sáu số không đứng trước năm số một. Số không đã nhiều hơn số một.'),
    (123.32, 'contra',
     'Vì k ít nhất là một nên p cộng k lớn hơn p, chuỗi mới có số không nhiều hơn số một, không thuộc ngôn ngữ. Điều này trái với bổ đề bơm. Vậy giả sử ban đầu sai: ngôn ngữ không có dạng n không rồi n một không chính quy.'),
    (140.77, 'warning',
     'Vài lưu ý. Bổ đề chỉ là điều kiện cần, nên chỉ dùng để chứng minh không chính quy, không dùng để chứng minh chính quy. Đừng chọn p cụ thể. Dùng điều kiện x y nhỏ hơn hoặc bằng p để khóa y. Thử cả bơm lên và bơm xuống. Hệ quả thực tế là biểu thức chính quy thuần không kiểm tra được ngoặc lồng nhau.'),
    (158.22, 'puzzle',
     'Tóm lại: DFA có p trạng thái thì chuỗi dài luôn có vòng lặp để bơm; muốn chứng minh không chính quy, bạn phải thắng mọi cách tách của đối thủ. Đố bạn: với ngôn ngữ m không, n một, trong đó m lớn hơn n, chọn s là p cộng một số không rồi p số một. Nên bơm i bằng bao nhiêu để phá?'),
]
