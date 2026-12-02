# Lời dẫn tiếng Việt cho reel quan hệ chia hết trên {1, 2, 3, 4} theo 4 cách (05-01).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Trên tập A gồm 1, 2, 3, 4, xét quan hệ R: a quan hệ với b khi a là ước của b. Cùng một quan hệ có thể viết theo bốn cách. Ta đi qua cả bốn và kiểm tra chúng khớp nhau.'),
    (18.52, 'rule',
     'Cách một: mô tả bằng tính chất. R là tập các cặp a, b trong A nhân A sao cho b chia a dư 0. Thử: 4 chia 2 dư 0 nên cặp 2, 4 thuộc R. 3 chia 2 dư 1 nên cặp 2, 3 không thuộc.'),
    (35.98, 'list',
     'Cách hai: liệt kê từng cặp có thứ tự, duyệt a bằng 1, 2, 3, 4. Số 1 chia hết mọi số: 4 cặp. Số 2 chia hết 2 và 4: 2 cặp. Số 3 và số 4 chỉ chia hết chính nó. Tổng cộng 8 cặp.'),
    (53.45, 'grid',
     'Quan hệ là một tập con của tích Descartes. A nhân A có 4 nhân 4 bằng 16 cặp, và quan hệ chia hết chọn ra đúng 8 cặp trong số đó.'),
    (70.92, 'matrix',
     'Cách ba: ma trận quan hệ 4 nhân 4. Hàng là a, cột là b. Ô ghi 1 nếu a chia hết b, ngược lại ghi 0. Quét từng hàng, ma trận tự điền.'),
    (88.38, 'read',
     'Mẹo đọc nhanh: đường chéo chính toàn số 1, vì mọi số đều chia hết chính nó. Nửa dưới đường chéo toàn số 0, vì số lớn không chia hết số nhỏ hơn nó trong các số dương.'),
    (105.85, 'digraph',
     'Cách bốn: đồ thị có hướng. Mỗi số là một đỉnh, mỗi cặp a, b là một mũi tên từ a đến b. Bốn khuyên tại chính mỗi đỉnh, và bốn mũi tên: 1 đến 2, 1 đến 3, 1 đến 4, 2 đến 4.'),
    (123.32, 'match',
     'Đếm lại: 4 khuyên cộng 4 mũi tên bằng 8 cung, đúng bằng số ô 1 trong ma trận và số cặp đã liệt kê. Bốn cách viết, cùng một tập 8 cặp.'),
    (140.77, 'trans',
     'Đồ thị còn cho thấy tính bắc cầu: đi 1 đến 2 rồi 2 đến 4, luôn có sẵn cung tắt 1 đến 4. Vì nếu a chia hết b và b chia hết c thì a chia hết c.'),
    (158.22, 'puzzle',
     'Đố bạn: quan hệ chia hết trên tập 1 đến 6 có bao nhiêu cặp? Ma trận 6 nhân 6 của nó có bao nhiêu số 0? Viết ra ở bình luận, mình sẽ đọc hết.'),
]
