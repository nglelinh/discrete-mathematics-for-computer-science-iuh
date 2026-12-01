"""Lời dẫn tiếng Việt cho reel truth_tables.py (bài 01-03).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Tám đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Nếu trời mưa thì đường ướt. Câu này có cùng nghĩa với: "
     "nếu đường không ướt thì trời không mưa không? "
     "Nghe giống, nhưng đừng đoán — mình lập bảng."),
    (15.43, "plan",
     "Bốn dòng, hai biến p và q. Cột p, cột q trước: "
     "đúng-đúng, đúng-sai, sai-đúng, sai-sai. "
     "Rồi mới phủ định, rồi mới kéo theo."),
    (43.07, "neg",
     "Phủ định đổi T thành F, F thành T. "
     "Cột không p và không q xong. Giờ mới tính kéo theo."),
    (56.87, "impl",
     "Cột p kéo theo q. Chỉ sai ở dòng hai, khi đúng kéo theo sai. "
     "Ba dòng kia đều T."),
    (71.07, "cp",
     "Cột phản đảo: không q kéo theo không p. "
     "Dòng hai cũng ra F, các dòng khác đều T. "
     "Hai cột cuối trùng nhau từng dòng. Vậy hai câu cùng nghĩa — đó là luật phản đảo."),
    (99.83, "taut",
     "Cột so sánh luôn T: đây là hằng đúng. "
     "Không cần thuộc lòng, chỉ cần đọc bảng."),
    (114.03, "conv",
     "Còn câu đảo: nếu đường ướt thì trời mưa, tức q kéo theo p. "
     "Dòng hai và dòng ba lệch. Câu đảo không tương đương với câu gốc."),
    (142.62, "puzzle",
     "Đố bạn: dòng nào là phản ví dụ gọn nhất? "
     "p đúng, q sai, hay p sai, q đúng? "
     "Viết số dòng ở bình luận, mình sẽ đọc hết."),
]
