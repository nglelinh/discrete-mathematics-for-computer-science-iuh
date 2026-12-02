# Lời dẫn tiếng Việt cho reel walk, trail, path, liên thông và DAG (12-03).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Năm tác vụ trong một dự án phần mềm: A, B, C, D, E. Mũi tên nghĩa là phải làm xong cái này mới làm được cái kia. Câu hỏi: chạy build theo thứ tự nào, và liệu có bị kẹt trong một vòng phụ thuộc không?'),
    (18.52, 'walk',
     'Tạm quên chiều mũi tên. Đi A, B, D, C, quay về A rồi lại sang B. Hành trình này đi lại cạnh A B hai lần. Đi lặp cạnh vẫn được phép, nhưng nó chỉ là một walk, tức một cuộc dạo chơi tự do.'),
    (35.98, 'cycle',
     'Bỏ bước cuối: A, B, D, C rồi về A. Không cạnh nào bị đi hai lần, nên đây là một trail. Và vì quay lại đúng điểm xuất phát mà không lặp đỉnh nào khác, ta gọi nó là một chu trình độ dài bốn.'),
    (53.45, 'path',
     'Còn A, B, D, E thì không đi qua đỉnh nào hai lần. Đó là một path, đường đi đơn, độ dài ba. Mỗi path là một trail, mỗi trail là một walk, nhưng chiều ngược lại thì không đúng.'),
    (70.92, 'conn',
     'Đồ thị liên thông khi từ một đỉnh ta loang ra tới được mọi đỉnh. Loang từ A: B và C, rồi D, rồi E. Tất cả cùng một màu, một thành phần liên thông. Xóa cạnh D E, đỉnh E bị tách riêng: hai thành phần.'),
    (88.38, 'indeg',
     'Giờ trả lại chiều mũi tên. Với mỗi tác vụ, đếm số mũi tên đi vào nó, gọi là bậc vào: số việc nó phải chờ. A bằng 0, B và C bằng 1, D bằng 2, E bằng 1. Ai có bậc vào bằng 0 thì chạy được ngay.'),
    (105.85, 'kahn1',
     'Thuật toán Kahn: lấy một đỉnh có bậc vào bằng 0, đưa ra hàng chờ build, rồi xóa các mũi tên đi ra từ nó. Lấy A, bậc vào của B và C tụt về 0. Lấy tiếp B, rồi C, bậc vào của D giảm từ 2 xuống 0.'),
    (123.32, 'kahn2',
     'Lấy D, bậc vào của E về 0, cuối cùng lấy E. Cả năm đỉnh đều được xếp: A, B, C, D, E. Xếp hết được nghĩa là không có chu trình có hướng nào. Đồ thị là một DAG và build chạy được trơn tru.'),
    (140.77, 'cycle_dir',
     'Giờ thêm đúng một mũi tên ngược, từ E về B. Xuất hiện vòng B sang D sang E rồi về B. Kahn lấy được A và C, sau đó kẹt: B, D, E đều đang chờ nhau. Ba đỉnh này gộp thành một thành phần liên thông mạnh.'),
    (158.22, 'puzzle',
     'Tóm lại: path nằm trong trail, trail nằm trong walk; và Kahn xếp được hết các đỉnh khi và chỉ khi đồ thị là DAG. Đố bạn: bỏ cạnh E về B, thêm cạnh D về A. Đồ thị còn là DAG không, và thành phần liên thông mạnh gồm những đỉnh nào?'),
]
