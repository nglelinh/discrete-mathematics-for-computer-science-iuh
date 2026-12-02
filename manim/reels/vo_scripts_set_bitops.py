# Lời dẫn tiếng Việt cho reel phép toán tập hợp bằng bitvector 6-bit (04-02).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Hệ thống có 6 quyền: đọc, ghi, chạy, xóa, chia sẻ và quản trị. Vai trò Editor có ba quyền 0, 1, 4. Vai trò Reviewer có ba quyền 0, 2, 4. Mỗi vai trò là một tập con.'),
    (18.52, 'bits',
     'Đổi mỗi tập con thành 6 bit: bit thứ i bằng 1 khi quyền i thuộc tập. Bit 5 bên trái, bit 0 bên phải. Editor là 010011, Reviewer là 010101.'),
    (35.98, 'union',
     'Phép hợp là OR từng cột: chỉ cần một trong hai bit bằng 1. Quét từ bit 0 sang bit 5 được 010111, tức tập 0, 1, 2, 4. Khớp đúng với A hợp B.'),
    (53.45, 'inter',
     'Phép giao là AND: cột nào cả hai bit cùng bằng 1 mới giữ. Kết quả 010001, tức tập 0 và 4, là hai quyền cả Editor lẫn Reviewer đều có.'),
    (70.92, 'diff',
     'Phép hiệu A trừ B là A AND với phần bù của B. Giữ bit có trong A mà không có trong B. Kết quả 000010, chỉ còn quyền ghi, số 1.'),
    (88.38, 'xor',
     'Hiệu đối xứng là XOR: bit bằng 1 khi hai bên khác nhau. Kết quả 000110, tức quyền 1 và 2, là chỗ hai vai trò lệch nhau.'),
    (105.85, 'comp',
     'Phần bù của A là NOT, nhưng phải giới hạn trong vũ trụ 6 quyền. Đảo 010011 thành 101100, tức các quyền 2, 3, 5. Nếu quên giới hạn, máy sẽ bật cả những bit ngoài vũ trụ.'),
    (123.32, 'venn',
     'Kiểm tra lại bằng biểu đồ Venn. Mỗi quyền là một chấm trong vùng của nó. Lần lượt hợp, giao, hiệu, hiệu đối xứng và phần bù: chấm sáng lên đúng bằng các bit 1 vừa tính.'),
    (140.77, 'chmod',
     'Linux làm đúng như vậy. Lệnh chmod 755 là ba nhóm 3 bit: chủ sở hữu 111 là đọc, ghi, chạy; nhóm và người khác 101 là đọc và chạy. Kiểm tra quyền chỉ là một phép AND trên CPU.'),
    (158.22, 'puzzle',
     'Đố bạn: tính phần bù của A hợp B trên đúng 6 bit, rồi tính phần bù A giao phần bù B. Hai kết quả có bằng nhau không, và là tập quyền nào? Viết ra ở bình luận, mình sẽ đọc hết.'),
]
