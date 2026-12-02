# Lời dẫn tiếng Việt cho reel phần cứng nhanh 1000 lần và độ phức tạp (14-04).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Máy cũ của bạn chạy một trăm triệu phép tính mỗi giây. Bạn mua một siêu máy nhanh gấp một nghìn lần. Trong cùng một giây, bạn giải được bài toán to hơn bao nhiêu? Câu trả lời phụ thuộc hoàn toàn vào thuật toán.'),
    (18.52, 'lin',
     'Vẽ số phép tính theo kích thước n, cả hai trục đều thang log. Thuật toán tuyến tính là đường chéo. Đi lên tới vạch máy cũ: n bằng một trăm triệu. Máy mới đẩy vạch lên gấp nghìn: n tăng đúng một nghìn lần. Tuyệt vời.'),
    (35.98, 'quad',
     'Thuật toán bình phương dốc gấp đôi. Nó chạm vạch máy cũ ở n bằng mười nghìn. Lên máy mới, n chỉ tăng căn bậc hai của một nghìn, khoảng ba mươi mốt lần. Tiền tăng nghìn lần, bài toán chỉ to thêm ba mươi lần.'),
    (53.45, 'expo',
     'Còn thuật toán hàm mũ, hai mũ n? Nó vọt lên vạch máy cũ chỉ ở n khoảng hai mươi sáu. Máy nhanh gấp nghìn lần chỉ cho thêm log hai của một nghìn, khoảng mười phần tử. Hai mươi sáu thành ba mươi sáu. Hết.'),
    (70.92, 'ceiling',
     'Bài học một: luôn kiểm tra trần n thực tế. Với một trăm triệu phép mỗi giây, hai mũ n chỉ chạy nổi n khoảng hai mươi sáu. n bình phương: mười nghìn. n log n: khoảng bốn triệu rưỡi. Tuyến tính: một trăm triệu.'),
    (88.38, 'memo',
     'Bài học hai: thuật toán tốt thắng phần cứng. Tính Fibonacci của 5 bằng đệ quy ngây thơ phải gọi mười lăm lần, f3 bị tính lại hai lần, f2 ba lần, và con số này tăng theo hàm mũ. Chỉ cần nhớ kết quả cũ, ta còn chín lời gọi, tuyến tính.'),
    (105.85, 'tsp',
     'Bài học ba: nhận ra sớm bài toán NP khó. Người du lịch phải đi qua mọi thành phố một lần rồi về nhà. Năm thành phố có mười hai hành trình khác nhau. Mười thành phố: gần hai trăm nghìn. Hai mươi thành phố: sáu chục triệu tỷ. Đừng thử hết, hãy dùng heuristic hay xấp xỉ.'),
    (123.32, 'history',
     'Một chút lịch sử. Khoảng năm 825, nhà toán học al Khwarizmi ở Baghdad viết về cách tính với hệ số Ấn Độ. Bản dịch Latin gọi các quy trình đó là algorismus, và từ đó ra chữ algorithm. Năm 1968, Knuth biến thuật toán thành một ngành khoa học.'),
    (140.77, 'scale',
     'Bài học bốn: ở quy mô toàn cầu, chạy đúng trên laptop là chưa đủ. Đếm từ trên cả internet? Chia dữ liệu thành tám phần, tám máy cùng đếm một lúc, đó là bước map. Rồi gom các con số lại, đó là bước reduce.'),
    (158.22, 'puzzle',
     'Tóm lại: máy nhanh gấp nghìn lần cho thuật toán tuyến tính bài to gấp nghìn, bình phương gấp ba mươi mốt, còn hàm mũ chỉ thêm mười phần tử. Đố bạn: máy nhanh gấp một triệu lần. Thuật toán n mũ ba giải được bài to gấp mấy, và hai mũ n thêm được bao nhiêu phần tử?'),
]
