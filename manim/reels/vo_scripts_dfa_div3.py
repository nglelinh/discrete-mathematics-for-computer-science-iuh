# Lời dẫn tiếng Việt cho reel DFA nhận số nhị phân chia hết cho 3 và chứng minh quy nạp (18-02).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Bài toán: đọc một số nhị phân từng bit từ trái sang phải và quyết định số đó có chia hết cho ba không. Một trăm mười là sáu, được. Một không một là năm, dư hai, không được. Máy không thể nhớ cả chuỗi dài. Vậy tối thiểu phải nhớ điều gì?'),
    (18.52, 'states',
     'Điều cần nhớ chỉ là số dư khi chia ba của phần đã đọc. Có ba khả năng: dư không, dư một, dư hai. Mỗi khả năng là một trạng thái. Đây là cách nghĩ khi thiết kế DFA: trạng thái là bản tóm tắt nhỏ nhất của quá khứ đủ để quyết định tương lai.'),
    (35.98, 'rule',
     'Khi đọc thêm một bit b vào bên phải, giá trị số thành hai lần giá trị cũ cộng b. Vậy nếu số dư cũ là r thì số dư mới là hai r cộng b, lấy dư cho ba. Bảng chuyển trạng thái suy ra từ phép tính này, không cần đoán.'),
    (53.45, 'fill',
     'Giờ điền đủ sáu mũi tên. Từ dư không: đọc không vẫn dư không, đọc một sang dư một. Từ dư một: đọc không thành hai, đọc một thành ba, tức dư không. Từ dư hai: đọc không thành bốn, dư một; đọc một thành năm, dư hai.'),
    (70.92, 'accept',
     'Máy đã đầy đủ. Trạng thái đầu là dư không, vì chưa đọc gì thì giá trị là không. Trạng thái chấp nhận cũng là dư không, nên vòng tròn đôi nằm ở q không. Kiểm tra biên: chuỗi rỗng được nhận, vì không chia hết cho ba.'),
    (88.38, 'run110',
     'Chạy thử với một trăm mười. Bắt đầu ở q không. Đọc một, sang q một. Đọc một nữa, quay về q không. Đọc không, vẫn ở q không. Dừng ở trạng thái chấp nhận, đúng vì sáu chia hết cho ba.'),
    (105.85, 'run101',
     'Thử một không một. Đọc một, sang q một. Đọc không, sang q hai. Đọc một, ở lại q hai. Kết thúc ở q hai, không phải trạng thái chấp nhận, nên bị loại. Đúng như năm chia ba dư hai.'),
    (123.32, 'patterns',
     'Ngoài đếm theo modulo, còn ba mẫu quen thuộc. Khớp chuỗi con thì trạng thái là số ký tự đã khớp. Trạng thái bẫy giữ lại các chuỗi đã sai vĩnh viễn, ở máy này không cần vì mọi mũi tên đều đủ. Hai điều kiện cùng lúc thì ghép thành ô-tô-mát tích, số trạng thái nhân lên.'),
    (140.77, 'proof',
     'Còn chứng minh máy đúng. Phát biểu bất biến: đọc xong w thì máy đang ở trạng thái ứng với số dư của giá trị w. Cơ sở: chuỗi rỗng ở q không. Bước quy nạp: giá trị của w nối b bằng hai lần giá trị w cộng b, và bảng chuyển được xây đúng từ công thức này, nên bất biến vẫn đúng.'),
    (158.22, 'puzzle',
     'Tóm lại: chọn trạng thái là bản tóm tắt tối thiểu của quá khứ, suy ra hàm chuyển từ bất biến, rồi chứng minh bằng quy nạp. Đố bạn: làm tương tự cho số nhị phân chia hết cho năm. Từ trạng thái q ba, đọc bit một thì sang trạng thái nào?'),
]
