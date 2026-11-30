"""Lời dẫn tiếng Việt cho reel warshall.py (bài 05-04).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Các nhịp được gộp thành 8 đoạn, mỗi đoạn phủ vài thay đổi trên hình.
Thời điểm lấy từ mốc Marks bản 1080p60; đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.55, "hook",
     "Bốn thành phố, chỉ bốn chuyến bay thẳng. "
     "Từ 1, quá cảnh bao nhiêu lần cũng được, có tới 4 không? "
     "Còn từ 4, có quay ngược về 1 không?"),
    (15.35, "known",
     "Mình mới biết các chuyến thẳng, còn đường quá cảnh thì đang bỏ ngỏ. "
     "Ghi bốn chuyến vào ma trận: mỗi số 1 khớp đúng một mũi tên trên hình."),
    (32.20, "method",
     "Cho từng đỉnh k làm điểm quá cảnh, lần lượt từ 1 tới 4. "
     "k bằng 1: cột 1 toàn 0, không ai bay vào 1, nên ma trận không đổi."),
    (55.80, "k2",
     "Sang k bằng 2. Hàng 1 và hàng 4 đã tới được 2, mà từ 2 chỉ tới 3. "
     "Thêm cặp 1, 3: từ 1 qua 2 rồi tới 3. Thêm cặp 4, 3 cũng như vậy."),
    (84.25, "k3",
     "Sang k bằng 3. Ba hàng đã tới được 3, từ 3 chỉ tới 4. "
     "Thêm cặp 1, 4 — vậy câu hỏi lúc nãy có câu trả lời: từ 1 tới được 4. "
     "Thêm cặp 2, 4, rồi khuyên 4, 4: từ 4 đi một vòng qua 3 rồi về 4."),
    (117.73, "k4",
     "Sang k bằng 4, cả bốn hàng đều tới được 4. "
     "Thêm khuyên 2, 2, cặp 3, 2 và khuyên 3, 3. Xong bốn vòng k."),
    (148.20, "result",
     "Cột 1 vẫn toàn 0: không có đường nào quay về 1. "
     "Từ mọi đỉnh đều tới được cả cụm 2, 3, 4. Đó là bao đóng bắc cầu."),
    (160.88, "puzzle",
     "Đố bạn: nếu bỏ chuyến 4 tới 2, từ 1 còn tới 4 được không? "
     "Viết câu trả lời ở bình luận, mình sẽ đọc hết."),
]
