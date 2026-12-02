# Lời dẫn tiếng Việt cho reel đếm bước hai vòng lặp lồng nhau (14-03).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Hai đoạn code, mỗi đoạn có hai vòng lặp lồng nhau. Đoạn trên nhân đôi i mỗi lần, đoạn dưới cho j nhảy cóc theo bước i. Nhìn qua thì đoạn trên giống n log n. Bạn đoán xem, đoạn nào chạy nhiều bước hơn?'),
    (18.52, 'loop1',
     'Chạy thử đoạn trên với n bằng 16. i lần lượt là 1, 2, 4, 8, 16, và mỗi lần vòng trong chạy đúng i bước. Mỗi ô vuông là một bước. Đếm hết: một cộng hai cộng bốn cộng tám cộng mười sáu, bằng 31.'),
    (35.98, 'dominant',
     'Bí mật nằm ở hàng cuối. Hàng 16 có mười sáu ô, còn tất cả các hàng trước cộng lại chỉ có mười lăm. Với cấp số nhân, số hạng cuối luôn chiếm hơn một nửa tổng. Nên tổng chỉ cỡ 2n, tức Theta của n.'),
    (53.45, 'loop2',
     'Giờ đoạn dưới với n bằng 12. i bằng 1, j đi qua cả mười hai số. i bằng 2, j nhảy 2, 4, 6, tới 12: sáu bước. i bằng 3: bốn bước. Càng về sau, j nhảy càng xa, chỉ chạm được vài số. Tổng cộng 35 bước.'),
    (70.92, 'harmonic',
     'Đếm theo hàng: hàng i có khoảng n chia i chấm. Dựng thành cột, các cột tạo đúng hình đường cong một chia x. Tổng là n nhân chuỗi điều hòa, một cộng một nửa cộng một phần ba, và chuỗi này lớn cỡ log n. Vậy đoạn dưới là n log n.'),
    (88.38, 'growth',
     'Đếm thật bằng máy cho n từ 1 tới 1024 rồi chia cho n. Vòng một dừng ở mức 2, đúng là Theta của n. Vòng hai cứ leo mãi theo log n. Với n bằng 1024, vòng một chạy khoảng hai nghìn bước, vòng hai hơn bảy nghìn.'),
    (105.85, 'recipe',
     'Gom lại thành quy trình bốn bước. Một, chọn phép toán cơ bản ở vòng sâu nhất. Hai, viết vòng lặp thành dấu tổng. Ba, tính gọn tổng bằng ba công thức bỏ túi: cấp số cộng, cấp số nhân, điều hòa. Bốn, đừng quên bộ nhớ.'),
    (123.32, 'stack',
     'Bước bốn: bộ nhớ. Mỗi lời gọi đệ quy đặt thêm một tầng lên ngăn xếp. Merge sort với 16 phần tử chia đôi bốn lần, nên ngăn xếp cao năm tầng, cỡ log n. Nhưng nó còn cần thêm một mảng phụ dài n để trộn.'),
    (140.77, 'scale',
     'Chênh nhau một thừa số log n có đáng lo không? Với một nghìn phần tử thì gấp khoảng mười lần. Với một tỷ phần tử thì log n khoảng ba mươi: một bên chạy một giây, bên kia chạy nửa phút.'),
    (158.22, 'puzzle',
     'Tóm lại: i nhân đôi cho tổng cấp số nhân, chỉ Theta của n; j nhảy theo bước i cho chuỗi điều hòa, Theta của n log n. Đố bạn: thay nhân đôi bằng nhân ba. Với n bằng 81, đoạn code chạy bao nhiêu bước, và độ phức tạp là gì?'),
]
