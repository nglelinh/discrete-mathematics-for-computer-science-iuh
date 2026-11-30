"""Lời dẫn tiếng Việt cho reel logical_ops.py (bài 01-02).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Tám đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Mật khẩu đúng, tài khoản chưa khóa, nhưng thiết bị lạ và quên OTP. "
     "Điều kiện vào là p và q và, không r hoặc s. Vào được không?"),
    (13.85, "and",
     "Phép hội, dấu và: p và q đều phải đúng. Ở đây cả hai đều T, nên p và q bằng T."),
    (26.23, "or",
     "Thiết bị lạ, r đúng, nên không r là F. OTP cũng F. "
     "Phép tuyển, dấu hoặc: không r hoặc s. F hoặc F vẫn là F."),
    (51.00, "deny",
     "Cả biểu thức: T và T và F. Một vế sai thì phép hội thành F. Từ chối đăng nhập."),
    (63.80, "allow",
     "Nhập OTP, s thành T. F hoặc T bằng T. Ba vế đều đúng, được vào."),
    (76.60, "impl",
     "Còn phép kéo theo, nếu p thì q. Chỉ sai trong đúng một trường hợp. "
     "Hàng một: đúng kéo theo đúng, kết quả đúng. "
     "Hàng hai: đúng kéo theo sai — đây là hàng duy nhất ra F."),
    (115.10, "vacuous",
     "Hai hàng dưới: giả thiết sai thì kéo theo vẫn đúng, dù kết luận đúng hay sai. "
     "Nhớ: phép kéo theo chỉ sai khi đúng kéo theo sai. Các hàng còn lại đều T."),
    (140.50, "puzzle",
     "Đố bạn: không mưa, nhưng đường vẫn ướt. "
     "Câu «nếu mưa thì đường ướt» đúng hay sai? "
     "Viết T hoặc F ở bình luận, mình sẽ đọc hết."),
]
