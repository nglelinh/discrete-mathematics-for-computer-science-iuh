"""Lời dẫn tiếng Việt cho reel hanoi_recurrence.py (bài 10-01).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Tám đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Ba đĩa, chuyển cả tháp từ A sang C. Không được đặt đĩa lớn lên đĩa nhỏ. "
     "Bao nhiêu bước? Luật vàng: đĩa lớn hơn không được nằm trên đĩa nhỏ hơn."),
    (26.75, "plan2",
     "Muốn chuyển 3 đĩa, trước hết chuyển tháp 2 sang cột phụ B. "
     "Theo dõi từng bước: nhỏ sang C, giữa sang B, rồi nhỏ lên B."),
    (40.65, "finish",
     "Xong tháp 2 ở B. Giờ đĩa lớn nhất đi một bước sang đích C. "
     "Rồi chuyển tháp 2 từ B lên C, đặt lên đĩa lớn."),
    (66.95, "seven",
     "Bảy bước. Đó là hai lần chuyển tháp 2, cộng một bước đĩa lớn: 3 cộng 3 cộng 1."),
    (79.95, "rec",
     "Viết thành hệ thức: số bước n đĩa bằng hai lần số bước n trừ 1, cộng 1. "
     "Một đĩa: 1 bước. Hai đĩa: 3. Ba đĩa vừa thấy: 7. Bốn đĩa: 2 nhân 7 cộng 1 bằng 15."),
    (106.35, "closed",
     "Dãy 1, 3, 7, 15: mỗi số kém đúng một đơn vị so với lũy thừa của 2. "
     "Công thức đóng: 2 mũ n, trừ 1. Kiểm tra: 2 mũ 3 trừ 1 bằng 7. Khớp."),
    (131.95, "recap",
     "Đây chính là quan hệ truy hồi: giá trị sau viết bằng giá trị trước."),
    (144.55, "puzzle",
     "Đố bạn: năm đĩa, H của 5 bằng bao nhiêu bước? Dùng H 5 bằng 2 nhân H 4, cộng 1. "
     "Viết số ở bình luận, mình sẽ đọc hết."),
]
