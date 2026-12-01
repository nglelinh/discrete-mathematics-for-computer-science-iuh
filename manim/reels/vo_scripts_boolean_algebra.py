"""Lời dẫn tiếng Việt cho reel boolean_algebra.py (bài 13-01).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Tám đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Mạch F bằng x cộng x nhân y: một cổng AND và một cổng OR. "
     "Cổng AND có thừa không?"),
    (16.55, "x0",
     "x tắt, y tắt: tích xy bằng 0, tổng cũng 0, đèn tắt. "
     "x tắt, y bật: tích vẫn 0, đèn vẫn tắt. "
     "Nhánh AND không cứu được khi x bằng 0."),
    (46.35, "x1",
     "x bật, y tắt: nhánh x thẳng vào OR đã đủ để đèn bật. "
     "x bật, y bật: đèn vẫn bật. Cả bốn dòng, cột x cộng xy luôn bằng cột x."),
    (76.75, "abs",
     "Luật hấp thụ: x cộng x nhân y bằng x. "
     "Cổng AND thừa, bỏ được, mạch còn mỗi dây x."),
    (92.45, "dual",
     "Nguyên lý đối ngẫu: đổi cộng thành nhân, nhân thành cộng. "
     "Từ đẳng thức vừa rồi, được ngay x nhân (x cộng y) bằng x, không cần chứng minh lại."),
    (108.35, "dm",
     "Còn luật De Morgan: phủ định của tổng bằng tích các phủ định. "
     "Cột (x cộng y) phủ định và cột x' nhân y' trùng nhau từng dòng."),
    (139.15, "trap",
     "Sai lầm hay gặp: đảo biến mà quên đảo phép. "
     "Phủ định của tổng không phải là tổng các phủ định."),
    (154.65, "puzzle",
     "Đố bạn: với x bằng 0, y bằng 1, (x cộng y) phủ định và x' cộng y' có bằng nhau không? "
     "Viết có hoặc không ở bình luận, mình sẽ đọc hết."),
]
