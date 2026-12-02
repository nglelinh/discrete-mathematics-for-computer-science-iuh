# Lời dẫn tiếng Việt cho reel tính đóng của ngôn ngữ chính quy và ô-tô-mát tích (18-10).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Giả sử ta đã có hai ô-tô-mát. Máy A nhận các chuỗi nhị phân có số bit không chẵn. Máy B nhận các chuỗi có số bit một chia hết cho ba. Bây giờ cần một máy nhận chuỗi thoả cả hai điều kiện. Câu hỏi của bài hôm nay: lớp ngôn ngữ chính quy có đóng kín dưới các phép giao, hợp, bù hay không?'),
    (18.52, 'two',
     'Hãy cho cả hai máy đọc cùng một chuỗi, một một không một không. Máy A chỉ đếm số bit không theo chẵn lẻ. Máy B chỉ đếm số bit một theo dư ba. Mỗi ký tự làm cả hai máy nhích một bước. Để ý: ở mỗi thời điểm, chỉ cần nhớ hai thứ, trạng thái của A và trạng thái của B.'),
    (35.98, 'grid',
     'Gộp hai máy thành một: trạng thái mới là một cặp. Hai nhân ba bằng sáu trạng thái. Đọc ký tự không thì chỉ thành phần đầu đổi, đi dọc. Đọc ký tự một thì thành phần sau tăng một, đi ngang và vòng lại. Hàm chuyển cặp là hàm chuyển của từng máy, áp dụng song song.'),
    (53.45, 'run',
     'Chạy lại chuỗi một một không một không trên máy tích. Xuất phát ở không không. Đọc một, sang không một. Đọc một, sang không hai. Đọc không, đi xuống một hai. Đọc một, vòng sang một không. Đọc không, trở về không không. Kết thúc đúng ở trạng thái mà cả hai điều kiện cùng thoả.'),
    (70.92, 'accept',
     'Cùng một máy tích, ta chỉ đổi tập trạng thái chấp nhận. Muốn giao, cả hai thành phần phải chấp nhận: chỉ còn một trạng thái không không. Muốn hợp, chỉ cần một thành phần chấp nhận: bốn trạng thái. Vậy giao và hợp của hai ngôn ngữ chính quy vẫn là ngôn ngữ chính quy.'),
    (88.38, 'comp',
     'Phần bù còn dễ hơn: lấy một DFA đầy đủ rồi đảo tập chấp nhận, trạng thái nào chấp nhận thì thành không, và ngược lại. Ở đây năm trạng thái còn lại thành trạng thái chấp nhận. Cảnh báo: chiêu này chỉ đúng cho DFA đầy đủ. Với NFA thì không, vì một chuỗi có thể vừa có nhánh chấp nhận vừa có nhánh bị từ chối.'),
    (105.85, 'nonreg',
     'Tính đóng còn là vũ khí chứng minh ngôn ngữ không chính quy. Xét L gồm các chuỗi có số bit không bằng số bit một. Giao L với không sao một sao, tức mọi bit không đứng trước bit một. Chỉ các chuỗi không mũ n một mũ n sống sót. Ngôn ngữ đó không chính quy, vậy L cũng không, vì nếu có thì giao sẽ chính quy.'),
    (123.32, 'table',
     'Tóm tắt các phép toán. Hợp và giao dùng ô-tô-mát tích. Phần bù đảo tập chấp nhận trên DFA đầy đủ. Phép nối và phép sao dùng dựng Thompson. Phép đảo ngược lật hết mũi tên. Mỗi chứng minh là một phép dựng, và phép dựng chính là một thuật toán chạy được.'),
    (140.77, 'reverse',
     'Còn phép đảo ngược. Lấy ô-tô-mát nhận chuỗi a b. Lật chiều mọi mũi tên, biến trạng thái cuối cũ thành trạng thái đầu, trạng thái đầu cũ thành trạng thái cuối. Nếu có nhiều trạng thái cuối thì thêm một trạng thái đầu mới nối epsilon tới tất cả. Máy mới nhận đúng chuỗi b a.'),
    (158.22, 'puzzle',
     'Tóm lại: giao và hợp dùng ô-tô-mát tích, phần bù đảo tập chấp nhận trên DFA đầy đủ, và ta có thể dùng tính đóng để chứng minh một ngôn ngữ không chính quy. Đố bạn: đảo tập chấp nhận trên một NFA có cho ra phần bù không? Hãy tìm một phản ví dụ.'),
]
