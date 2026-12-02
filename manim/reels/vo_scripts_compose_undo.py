# Lời dẫn tiếng Việt cho reel hàm hợp và nghịch đảo của hàm hợp (06-03).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Sáng nay bạn mang tất rồi mới mang giày. Tối về, bạn phải tháo giày trước rồi mới tháo tất. Làm ngược thứ tự là không được. Hàm hợp và hàm ngược của nó vận hành đúng như vậy.'),
    (18.52, 'gf',
     'Hai máy: f nhân đôi rồi cộng 3, g trừ 5. Hàm hợp g tròn f nghĩa là chạy f trước, g sau. Thả số 4 vào: f cho 11, rồi g cho 6.'),
    (35.98, 'gf_formula',
     'Viết thành công thức: g của f của x bằng 2x cộng 3, trừ 5, tức 2x trừ 2. Thử lại tại 4: hai nhân bốn trừ hai bằng 6, khớp với lần chạy máy.'),
    (53.45, 'fg',
     'Giờ đổi thứ tự: f tròn g, chạy g trước. Số 4 qua g thành trừ 1, rồi qua f thành 2 nhân trừ 1 cộng 3, bằng 1. Công thức là 2x trừ 7.'),
    (70.92, 'neq',
     'Đặt hai công thức lên cùng một đồ thị: hai đường song song, cách nhau đúng 5 đơn vị, không bao giờ gặp nhau. Tại x bằng 4, một bên là 6, một bên là 1. Hàm hợp không có tính giao hoán.'),
    (88.38, 'inverses',
     'Mỗi máy đều là song ánh nên có máy ngược. Giải y bằng 2x cộng 3 theo x: f ngược của y bằng y trừ 3, chia 2. Giải y bằng x trừ 5: g ngược của y bằng y cộng 5. Máy ngược trả mỗi đầu ra về đúng đầu vào.'),
    (105.85, 'direct',
     'Cách thứ nhất: đảo thẳng hàm hợp h bằng 2x trừ 2. Giải theo x, được h ngược của y bằng y cộng 2, chia 2. Thử với 6: 6 cộng 2 chia 2 bằng 4, đúng số ta đã thả vào lúc đầu.'),
    (123.32, 'undo',
     'Cách thứ hai: tháo từng máy theo thứ tự ngược. Máy chạy sau cùng là g, nên tháo g trước: 6 thành 11. Rồi tháo f: 11 trừ 3 chia 2 bằng 4. Quay về đúng điểm xuất phát.'),
    (140.78, 'wrong',
     'Còn nếu tháo sai thứ tự, f ngược trước rồi g ngược sau: 6 thành 1 phẩy 5, rồi thành 6 phẩy 5. Không quay về 4. Giống như cố tháo tất khi vẫn đang mang giày.'),
    (158.23, 'puzzle',
     'Đố bạn: f bằng 3x cộng 1, g bằng x cộng 4. Hàm ngược của g tròn f tại 20 bằng bao nhiêu? Và nếu tháo sai thứ tự, g ngược của f ngược của 20, bạn được số nào? Viết cả hai ở bình luận nhé.'),
]
