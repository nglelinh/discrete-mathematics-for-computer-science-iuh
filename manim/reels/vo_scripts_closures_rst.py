# Lời dẫn tiếng Việt cho reel 4 tính chất và ba bao đóng của R (05-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Bài thi mẫu: cho tập 1, 2, 3 và quan hệ R gồm 1 với 1, 1 với 2, 2 với 3, 3 với 3. Yêu cầu: xác định bốn tính chất, rồi tìm ba bao đóng phản xạ, đối xứng và bắc cầu.'),
    (18.52, 'matrix',
     'Bước một: viết ma trận. Hàng 1 có số 1 ở cột 1 và cột 2. Hàng 2 chỉ có cột 3. Hàng 3 chỉ có cột 3. Mỗi mũi tên trên đồ thị là đúng một số 1 trong ma trận.'),
    (35.98, 'refl',
     'Kiểm tra phản xạ: đường chéo phải toàn số 1. Ô hàng 2 cột 2 bằng 0, tức đỉnh 2 không có khuyên. Phản ví dụ: cặp 2, 2 không thuộc R. Vậy R không phản xạ.'),
    (53.45, 'sym',
     'Đối xứng: lật ma trận qua đường chéo phải được chính nó. Ô 1, 2 bằng 1 nhưng ô 2, 1 bằng 0. Phản ví dụ: có 1 đến 2 nhưng không có đường về 2 đến 1.'),
    (70.92, 'anti',
     'Phản đối xứng: không có cặp i khác j nào mà cả hai ô i, j và j, i cùng bằng 1, nên Có. Bắc cầu: có 1 đến 2 và 2 đến 3, nhưng ô 1, 3 bằng 0. Thiếu cung tắt, nên Không.'),
    (88.38, 'rclos',
     'Bước ba: bao đóng phản xạ nhỏ nhất. Chỉ cần thêm những khuyên còn thiếu, ở đây đúng một cặp 2, 2. r của R gồm 5 cặp.'),
    (105.85, 'sclos',
     'Bao đóng đối xứng: mỗi mũi tên một chiều cần thêm chiều về. 1 đến 2 cần 2 đến 1, 2 đến 3 cần 3 đến 2. Thêm đúng hai cặp, s của R có 6 cặp. Bản ma trận: lấy M hợp M chuyển vị.'),
    (123.32, 'tclos',
     'Bao đóng bắc cầu: tìm mọi đường đi chưa có cung tắt. Ở đây chỉ có 1 đến 2 đến 3, nên thêm đúng cặp 1, 3. t của R có 5 cặp.'),
    (140.78, 'check',
     'Kiểm tra lại t của R: liệt kê mọi đường đi hai bước, như 1 đến 1 đến 3, 1 đến 2 đến 3, 1 đến 3 đến 3. Có 7 đường, và với mỗi đường, ô đầu cuối trong ma trận đều đã bằng 1. Hoàn tất.'),
    (158.23, 'puzzle',
     'Đố bạn: Q gồm 1 đến 2, 2 đến 3, 3 đến 1, một vòng tròn. Bao đóng bắc cầu của Q có bao nhiêu cặp? Có phải thêm cả khuyên không? Viết ra ở bình luận, mình sẽ đọc hết.'),
]
