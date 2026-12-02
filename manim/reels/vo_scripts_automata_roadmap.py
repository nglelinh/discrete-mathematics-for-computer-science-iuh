# Lời dẫn tiếng Việt cho reel lộ trình nghiên cứu ô-tô-mát: bản đồ 13 bài, Büchi, thuật toán học L*, kế hoạch 10 tuần (18-14).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Bạn đã đi qua mười ba bài, từ ô-tô-mát hữu hạn nhỏ bé, qua biểu thức chính quy, định lý Kleene, bổ đề bơm, Myhill và Nerode, đến máy Turing và bài toán dừng. Gần một thế kỷ nền móng của khoa học máy tính. Nhưng đây không phải điểm cuối. Lý thuyết ô-tô-mát vẫn đang sống trong chip, trình biên dịch và cả mạng nơ-ron.'),
    (18.50, 'branches',
     'Từ chương này mở ra bốn nhánh. Một: kiểm chứng mô hình, với ô-tô-mát trên từ vô hạn. Hai: ô-tô-mát có trọng số hoặc xác suất, cầu nối sang chuỗi Markov và xử lý ngôn ngữ. Ba: học ô-tô-mát chủ động bằng thuật toán L sao của Angluin. Bốn: từ câu hỏi giải được hay không, sang giải được nhanh hay không, tức độ phức tạp ở Chương hai mươi.'),
    (36.45, 'buchi',
     'Nhánh kiểm chứng mô hình. Hệ điều hành và giao thức mạng không dừng, nên cần ô-tô-mát đọc chuỗi vô hạn, gọi là Büchi. Ví dụ tính chất: mọi yêu cầu cuối cùng đều được phản hồi. Máy có hai trạng thái, rảnh và chờ. Một chuỗi vô hạn được chấp nhận nếu ghé trạng thái rảnh vô hạn lần. Kẹt mãi ở trạng thái chờ nghĩa là hệ thống vi phạm.'),
    (53.92, 'lstar',
     'Nhánh thứ ba, thuật toán L sao của Angluin, biến định lý Myhill và Nerode thành thuật toán. Ta có một hộp đen, chẳng hạn một cài đặt giao thức, và không biết bên trong. Người học chỉ được hỏi: chuỗi này có thuộc ngôn ngữ không. Rỗng, có. Không, có. Một, không. Một không, không. Một một, có. Câu trả lời được ghi vào một bảng quan sát.'),
    (71.38, 'open',
     'Bảng quan sát có các hàng là chuỗi trong S và các chuỗi mở rộng thêm một ký tự. Cột là hậu tố, ban đầu chỉ có rỗng. Hàng rỗng và hàng không đều ghi một. Nhưng hàng một ghi không, khác mọi hàng trong S. Bảng chưa đóng: có một hành vi mới mà ta chưa có trạng thái nào đại diện. Cách sửa là thêm chuỗi một vào S.'),
    (88.85, 'closed',
     'Sau khi thêm một vào S, ta hỏi thêm vài truy vấn. Bây giờ mọi hàng mở rộng đều trùng với một hàng trong S: hàng không giống hàng rỗng, hàng một không giống hàng một, hàng một một lại giống hàng rỗng. Bảng đóng, và chỉ có hai kiểu hàng khác nhau, vậy giả thuyết của ta có hai trạng thái.'),
    (106.32, 'hyp',
     'Từ bảng đóng đọc ra ô-tô-mát giả thuyết. Mỗi lớp hàng là một trạng thái, đọc ký tự thì nhìn hàng mở rộng trùng hàng nào. Trạng thái rỗng chấp nhận vì cột rỗng ghi một. Ta thu được đúng ô-tô-mát chẵn lẻ hai trạng thái. Người học đem nó hỏi giáo viên: có phản ví dụ không? Giáo viên trả lời không, vậy học xong.'),
    (123.78, 'map',
     'Bảng ánh xạ giúp định vị đề tài. Bộ lọc tường lửa tốc độ một trăm gigabit dùng DFA và tối tiểu hoá. Kiểm tra hàm đệ quy có treo hay không đụng bài toán dừng và định lý Rice. Kiểm chứng giao thức không bế tắc dùng Büchi và logic thời gian tuyến tính. Suy ra máy trạng thái của chip hộp đen dùng thuật toán L sao.'),
    (141.23, 'plan',
     'Kế hoạch tự đọc mười tuần. Tuần một đến ba: tự chứng minh lại xây dựng tập con, bổ đề bơm và Myhill, Nerode. Tuần bốn, năm: Kleene và tính đóng. Tuần sáu, bảy: máy Turing và tính không quyết định được. Tuần tám: chọn một nhánh và đọc khoảng mười bài báo. Tuần chín, mười: viết ghi chú sáu trang hoặc chuẩn bị buổi trình bày.'),
    (160.68, 'puzzle',
     'Tóm lại: từ Chương mười tám mở ra bốn nhánh nghiên cứu, kiểm chứng mô hình, ô-tô-mát trọng số và xác suất, học ô-tô-mát, và độ phức tạp. Thuật toán L sao chính là Myhill và Nerode biến thành thuật toán. Đố bạn: L sao dùng hai loại câu hỏi nào, và nó dựa trên định lý nào của chương này?'),
]
