# Lời dẫn tiếng Việt cho reel filter-map-reduce và một bước học tham số (06-04).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Từ máy Turing tới mô hình học máy, mọi thứ đều là hàm. Bắt đầu với danh sách điểm 4, 7, 9, 5, 10. Ta sẽ cho nó chạy qua ba hàm thuần ghép nối tiếp: filter, map, rồi reduce.'),
    (18.52, 'filter',
     'Hàm thứ nhất, filter, giữ lại các điểm từ 5 trở lên. Bút sáng quét qua từng phần tử: 4 bị loại, 7, 9, 5 và 10 được giữ. Kết quả là một danh sách mới bốn phần tử.'),
    (35.98, 'map',
     'Hàm thứ hai, map, áp cùng một quy tắc lên từng phần tử: nhân 10 để đổi sang thang điểm 100. Bảy thành 70, chín thành 90, năm thành 50, mười thành 100. Độ dài danh sách giữ nguyên.'),
    (53.45, 'reduce',
     'Hàm thứ ba, reduce, gộp cả danh sách về một con số. Bộ tích lũy bắt đầu từ 0 rồi cộng dần: 70, 160, 210, cuối cùng 310. Chia cho 4 phần tử, điểm trung bình là 77 phẩy 5.'),
    (70.92, 'pure',
     'Điều quan trọng: cả ba bước đều là hàm thuần. Mảng gốc S vẫn nguyên vẹn, mỗi bước tạo một danh sách mới. Cùng đầu vào luôn cho cùng đầu ra, nên pipeline dễ kiểm thử và chạy song song trên nhiều máy.'),
    (88.38, 'loss',
     'Giờ một hàm có tham số: f của w tại x bằng w nhân x. Dữ liệu là x bằng 2, y bằng 10, đáp án đúng là w bằng 5. Mô hình khởi tạo w bằng 3, dự đoán 6, sai 4, mất mát nửa bình phương sai số bằng 8.'),
    (105.85, 'grad',
     'Đạo hàm của mất mát theo w bằng sai số nhân x. Tại w bằng 3, đó là trừ 4 nhân 2, bằng trừ 8. Độ dốc âm nghĩa là tăng w thì mất mát giảm, nên ta phải bước sang phải.'),
    (123.32, 'update',
     'Quy tắc cập nhật: w mới bằng w cũ trừ tốc độ học nhân gradient. Với eta bằng 0 phẩy 1: 3 trừ 0 phẩy 1 nhân trừ 8, bằng 3 phẩy 8. Điểm vàng trượt xuống dọc đường cong mất mát.'),
    (140.78, 'converge',
     'Kiểm tra: dự đoán mới 3 phẩy 8 nhân 2 bằng 7 phẩy 6, mất mát rơi từ 8 xuống 2 phẩy 88 chỉ sau một bước. Lặp lại, w tiến dần về 5. Mô hình hàng tỷ tham số cũng chỉ lặp đúng phép tính này ở quy mô lớn hơn.'),
    (158.23, 'puzzle',
     'Đố bạn: bắt đầu từ w bằng 3 phẩy 8, vẫn dữ liệu x bằng 2, y bằng 10 và tốc độ học 0 phẩy 1. Tính gradient, cập nhật một bước nữa. w hai bằng bao nhiêu, và mất mát mới là bao nhiêu? Viết ở bình luận nhé.'),
]
