"""Lời dẫn tiếng Việt cho reel dpll_sat.py (bài 01-06).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Tám đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Ba biến, tám phép gán. Có phải duyệt cả tám mới biết công thức thỏa mãn không? "
     "Bốn ràng buộc CNF. Chưa có mệnh đề đơn vị, nên solver phải đoán một nhánh."),
    (31.43, "dec1",
     "Đoán nhánh một: gán x1 bằng T."),
    (46.03, "units1",
     "C1 đúng, bỏ. C2 còn mỗi x3, C4 còn mỗi không x3. Hai mệnh đề đơn vị trái ngược!"),
    (61.63, "conflict",
     "Lan truyền đơn vị: buộc x3 bằng T. Thế là C4 thành mệnh đề rỗng — mâu thuẫn. Nhánh này chết."),
    (77.43, "back",
     "Quay lui. Thử nhánh còn lại: gán x1 bằng F. "
     "C2 và C4 đúng, bỏ. C1 còn mỗi x2 — mệnh đề đơn vị, không cần đoán nữa."),
    (108.02, "sat",
     "Lan truyền: buộc x2 bằng T, rồi buộc x3 bằng F. "
     "Mọi mệnh đề đều đúng. Trả về SAT, chỉ đoán đúng một lần."),
    (139.02, "recap",
     "Không cần tám dòng bảng chân trị. Đoán một nhánh, lan truyền đơn vị làm nốt phần còn lại."),
    (154.02, "puzzle",
     "Đố bạn: nếu bỏ mệnh đề C4, nhánh x1 bằng T còn mâu thuẫn không? "
     "Viết có hoặc không ở bình luận, mình sẽ đọc hết."),
]
