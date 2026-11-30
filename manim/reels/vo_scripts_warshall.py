"""Lời dẫn tiếng Việt cho reel warshall.py (bài 05-04).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Mỗi câu khớp một thay đổi trên hình. Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.55, "title",
     "Bốn thành phố, chỉ bốn chuyến bay thẳng."),
    (4.05, "q1",
     "Từ 1, quá cảnh bao nhiêu lần cũng được, có tới 4 không?"),
    (9.70, "q2",
     "Còn từ 4, có quay ngược về 1 không?"),
    (15.35, "unknown",
     "Mình mới biết các chuyến thẳng. Các đường quá cảnh vẫn đang bỏ ngỏ."),
    (20.90, "matrix",
     "Ghi bốn chuyến thẳng vào ma trận: 1 là có mũi tên."),
    (26.15, "init1s",
     "Mỗi số 1 khớp đúng một chuyến bay thẳng trên hình."),
    (32.20, "method",
     "Cho từng đỉnh k làm điểm quá cảnh, lần lượt từ 1 tới 4."),
    (38.50, "k1",
     "Bắt đầu với k bằng 1: cột 1 toàn 0, không ai bay vào 1, ma trận không đổi."),
    (55.80, "k2",
     "Sang k bằng 2. Hàng 1 và hàng 4 đã tới được 2, mà từ 2 chỉ tới 3."),
    (69.50, "add13",
     "Thêm cặp 1, 3: từ 1 qua 2 rồi tới 3."),
    (77.75, "add43",
     "Thêm cặp 4, 3: từ 4 qua 2 rồi tới 3."),
    (84.25, "k3",
     "Sang k bằng 3. Ba hàng đã tới được 3, mà từ 3 chỉ tới 4."),
    (97.85, "add14",
     "Thêm cặp 1, 4. Câu hỏi lúc nãy có câu trả lời: từ 1 tới được 4."),
    (104.85, "add24",
     "Thêm cặp 2, 4."),
    (111.13, "add44",
     "Thêm khuyên 4, 4: từ 4 đi một vòng qua 3 rồi về 4."),
    (117.73, "k4",
     "Sang k bằng 4. Cả bốn hàng đều tới được 4."),
    (129.88, "add22",
     "Thêm khuyên 2, 2."),
    (136.17, "add32",
     "Thêm cặp 3, 2."),
    (142.45, "add33",
     "Thêm khuyên 3, 3. Xong bốn vòng k."),
    (148.20, "col1",
     "Cột 1 vẫn toàn 0: không có đường nào quay về 1."),
    (154.45, "result",
     "Từ mọi đỉnh đều tới được cả cụm 2, 3, 4. Đó là bao đóng bắc cầu."),
    (160.88, "puzzle",
     "Đố bạn: nếu bỏ chuyến 4 tới 2, từ 1 còn tới 4 được không?"),
    (167.53, "ask",
     "Viết câu trả lời ở bình luận. Mình sẽ đọc hết."),
]
