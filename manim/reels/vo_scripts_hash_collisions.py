# Lời dẫn tiếng Việt cho reel kỳ vọng va chạm hash, công thức Matt Might (09-08).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Phòng 23 người. Xác suất có ít nhất một cặp trùng sinh nhật khoảng 50,7%. Vậy trung bình có bao nhiêu lần trùng?"),
    (15.50, "twoq",
     "Hai câu hỏi khác nhau. P trả lời có hay không. E trả lời trung bình bao nhiêu lần phần tử mới đụng giá trị đã có."),
    (29.95, "three",
     "Ba người cùng ngày 01/07. Người một: không trùng. Người hai: một lần. Người ba: một lần. Tổng hai lần đụng, không phải ba cặp."),
    (58.40, "boxes",
     "Cùng phép đếm trên bảng băm: bốn khóa, ba hộp. Trước hết xem một kịch bản cụ thể, rồi lấy kỳ vọng trên mọi kịch bản."),
    (74.60, "drop",
     "Khóa một vào hộp 1, khóa hai vào hộp 2. Khóa ba và bốn cũng rơi vào hộp 1: đúng hai lần va chạm trong kịch bản này."),
    (89.05, "empty",
     "Xác suất một hộp còn trống sau bốn lần ném: hai phần ba mũ bốn, bằng 16/81. Kỳ vọng trống 16/27, khoảng 0,59. "
     "Hộp có người 65/27. Kỳ vọng va chạm bằng 4 trừ 65/27, ra 43/27, khoảng 1,59. Không phải 2."),
    (117.50, "formula",
     "Công thức đóng: n trừ D, cộng D nhân ((D trừ 1) trên D) mũ n. Hai mươi ba người, 365 ngày: E khoảng 0,68. Không phải 50%."),
    (131.95, "clinic",
     "Một nghìn bệnh nhân, năm trăm mã bệnh. (499/500) mũ 1000 gần e mũ trừ 2, khoảng 0,135. Kỳ vọng khoảng 568 lần trùng cần rà soát."),
    (146.40, "moral",
     "P dùng khi thiết kế UUID hay session ID: có rủi ro va chạm hay không. E dùng khi tính khối lượng việc rà soát hồ sơ trùng."),
    (160.85, "puzzle",
     "Đố bạn: bốn người cùng ngày 01/07. Số lần trùng theo Might bằng bao nhiêu? Số cặp phân biệt bằng bao nhiêu? "
     "Viết hai số ở bình luận, mình sẽ đọc hết."),
]
