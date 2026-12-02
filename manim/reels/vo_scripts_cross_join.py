# Lời dẫn tiếng Việt cho reel Tích Descartes và CROSS JOIN (04-04).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Một cửa hàng áo thun có 2 cỡ, M và L, và 3 màu: đen, trắng, xanh. Mỗi mẫu áo cần một mã SKU riêng. Cần bao nhiêu mã, và làm sao liệt kê đủ?'),
    (18.52, 'pairs',
     'Ghép mỗi cỡ với mỗi màu thành một cặp có thứ tự: cỡ đứng trước, màu đứng sau. Đi theo hàng của M và cột của Đen, ta được cặp M, Đen. Cứ thế điền đủ bảng.'),
    (35.98, 'count',
     'Đếm lại: mỗi hàng có 3 ô, có 2 hàng, nên có 2 nhân 3 bằng 6 cặp. Tổng quát, số phần tử của tích Descartes bằng tích số phần tử của từng tập.'),
    (53.45, 'order',
     'Thứ tự trong cặp rất quan trọng. Đổi chỗ, ta có tích C nhân S, phần tử đầu là màu. Cặp M, Đen thuộc S nhân C, nhưng không thuộc C nhân S. Hai tập có cùng 6 phần tử nhưng khác nhau.'),
    (70.92, 'sql',
     'Trong SQL, viết FROM Users, Orders mà không có điều kiện, cơ sở dữ liệu ghép mọi người dùng với mọi đơn hàng. Ba người dùng, bốn đơn: 12 dòng, đúng bằng 3 nhân 4.'),
    (88.38, 'blowup',
     'Với bảng thật, 10 nghìn người dùng và 50 nghìn đơn hàng, quên điều kiện WHERE là cơ sở dữ liệu phải sinh ra 500 triệu dòng. Mỗi chấm ở đây là một triệu dòng. Máy chủ có thể treo.'),
    (105.85, 'where',
     'Thêm điều kiện Users.id bằng Orders.user_id. Trong 12 cặp, chỉ giữ cặp mà đơn hàng thật sự thuộc người dùng đó. Mỗi đơn có đúng một chủ, nên còn 4 dòng.'),
    (123.32, 'subset',
     'Nhìn dưới dạng bảng 3 nhân 4: mọi phép nối chỉ chọn ra một tập con các ô của tích Descartes. Vì vậy số dòng của JOIN không bao giờ vượt quá tích hai kích thước.'),
    (140.77, 'triple',
     'Thêm tập thứ ba là chất liệu: cotton hoặc poly. Mỗi đường đi từ gốc xuống lá là một bộ ba cỡ, màu, chất liệu. Có 2 nhân 3 nhân 2 bằng 12 bộ, đúng quy tắc nhân.'),
    (158.22, 'puzzle',
     'Đố bạn: bảng A có 4 dòng, B có 3 dòng, C có 5 dòng. Câu lệnh chọn tất cả từ A, B, C không có điều kiện trả về bao nhiêu dòng? Viết ra ở bình luận, mình sẽ đọc hết.'),
]
