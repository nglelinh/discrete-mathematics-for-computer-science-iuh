"""Lời dẫn tiếng Việt cho reel topo_sort.py (bài 17-02).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.55, "title",
     "Xin chào. Hôm nay mình xếp lịch học năm môn có tiên quyết. "
     "Mỗi mũi tên nghĩa là môn gốc phải học trước môn ngọn. "
     "Toán rời rạc và Lập trình cùng dẫn vào Cấu trúc dữ liệu, "
     "rồi Cấu trúc dữ liệu dẫn vào Thuật toán và Hệ điều hành."),
    (15.45, "indeg",
     "Bước đầu, đếm bậc vào: mỗi môn còn bao nhiêu môn tiên quyết. "
     "Đi qua từng mũi tên, môn ở đầu mũi tên được cộng thêm một. "
     "Cấu trúc dữ liệu lên hai, Thuật toán và Hệ điều hành mỗi môn một. "
     "Toán rời rạc và Lập trình bằng không, học được ngay."),
    (45.03, "kahn",
     "Thuật toán Kahn đưa mọi môn bậc không vào hàng đợi. "
     "Mỗi bước rút một môn ra, ghi vào thứ tự, rồi gỡ các mũi tên đi ra từ nó. "
     "Rút Toán rời rạc, Cấu trúc dữ liệu còn một. "
     "Rút Lập trình, Cấu trúc dữ liệu về không, được vào hàng đợi. "
     "Rút Cấu trúc dữ liệu, cả Thuật toán lẫn Hệ điều hành về không. "
     "Cuối cùng rút nốt hai môn này."),
    (133.82, "done",
     "Đủ năm trên năm môn, ta có một thứ tự hợp lệ. "
     "Thứ tự topo không duy nhất: đổi chỗ Toán rời rạc và Lập trình vẫn đúng."),
    (152.35, "recap",
     "Tóm lại: chỉ đồ thị có hướng không chu trình mới sắp topo được. "
     "Kahn giữ hàng đợi các đỉnh bậc vào bằng không, "
     "rút một đỉnh, gỡ cạnh, giảm bậc. "
     "Xếp đủ n đỉnh là xong; còn đỉnh kẹt nghĩa là có chu trình. "
     "Thời gian chạy là O của V cộng E."),
]
