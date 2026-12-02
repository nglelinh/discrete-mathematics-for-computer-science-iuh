# Lời dẫn tiếng Việt cho reel quan hệ hay hàm, domain, codomain, range và đếm số hàm (06-01).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Một hàm số giống một hàm trong code: đưa vào một giá trị, nhận về đúng một kết quả. Ta lấy hai tập nhỏ, A gồm 1, 2, 3 và B gồm a, b, rồi kiểm tra ba quan hệ xem cái nào thật sự là hàm.'),
    (18.52, 'r1',
     'Quan hệ R1 gồm các cặp 1 tới a, 2 tới b, 3 tới a. Đếm số mũi tên đi ra từ mỗi phần tử của A: một, một, một. Hai đầu vào 1 và 3 cùng trỏ về a là hoàn toàn được phép. R1 là một hàm.'),
    (35.98, 'r2',
     'Quan hệ R2 có thêm cặp 1 tới b. Giờ đầu vào 1 có hai mũi tên, một tới a và một tới b. Gọi f của 1 thì máy không biết trả về a hay b. Chỉ một vi phạm là đủ: R2 không phải hàm.'),
    (53.45, 'r3',
     'Quan hệ R3 chỉ có hai cặp, 1 tới a và 2 tới a. Phần tử 3 bị bỏ rơi, không có mũi tên nào. R3 không phải hàm toàn phần trên A; nó là hàm bộ phận, giống hàm một chia x không xác định tại 0.'),
    (70.92, 'rule',
     'Gom lại thành một quy tắc máy cũng kiểm được: đếm bậc ra của từng phần tử trong A. Quan hệ là hàm toàn phần khi và chỉ khi mọi bậc ra đều đúng bằng 1. Lớn hơn 1 là mơ hồ, bằng 0 là thiếu.'),
    (88.38, 'range',
     'Phân biệt hai tập hay bị lẫn. Với f bằng x bình phương, xét đầu vào từ trừ 3 đến 3, tập đích khai báo là các số nguyên. Nhưng ảnh thật sự chỉ rơi vào 0, 1, 4, 9: đó là Range, nhỏ hơn hẳn Codomain.'),
    (105.85, 'count_ab',
     'Bây giờ đếm. Một hàm từ A sang B được xác định hoàn toàn bởi ba lựa chọn: f của 1, f của 2, f của 3, mỗi cái có hai cách, a hoặc b. Liệt kê đủ cả tám chuỗi, đúng hai nhân hai nhân hai bằng 8 hàm.'),
    (123.32, 'count_ba',
     'Đảo chiều, từ B sang A. Giờ chỉ có hai phần tử a và b cần chọn ảnh, nhưng mỗi phần tử có ba lựa chọn 1, 2 hoặc 3. Lưới ba nhân ba cho đúng 9 hàm, nhiều hơn 8 dù hai tập vẫn như cũ.'),
    (140.77, 'power',
     'Quy tắc chung: số hàm bằng kích thước tập đích mũ kích thước tập nguồn. Cơ số là số lựa chọn, số mũ là số lần chọn. Hàm Boolean hai biến có 4 đầu vào nên có 2 mũ 4 bằng 16 hàm; ba biến đã là 256.'),
    (158.22, 'puzzle',
     'Đố bạn: A có bốn phần tử 1, 2, 3, 4, còn B gồm 0 và 1. Có bao nhiêu hàm từ A sang B? Và có bao nhiêu hàm từ A vào chính nó? Nhớ thứ tự: đích mũ nguồn. Viết đáp án ở bình luận nhé.'),
]
