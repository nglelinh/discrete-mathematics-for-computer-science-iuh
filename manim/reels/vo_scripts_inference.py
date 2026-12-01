"""Lời dẫn tiếng Việt cho reel inference.py (bài 01-05).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Tám đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Máy chủ sập. Cảnh báo đỏ không bật. "
     "Có kết luận được là cơ sở dữ liệu bị ngắt không?"),
    (16.43, "plan",
     "Có bốn tiền đề. Đừng đoán — mình nối chúng bằng quy tắc suy diễn, từng dòng một. "
     "Hai kéo theo đầu: nếu CPU quá tải thì độ trễ tăng; nếu độ trễ tăng thì cảnh báo đỏ bật."),
    (46.43, "hs",
     "Tam đoạn luận giả định: từ c kéo theo l và l kéo theo a, suy ra c kéo theo a."),
    (61.82, "mt",
     "Quan sát thực tế: cảnh báo đỏ không bật, tức không a. "
     "Modus tollens: không a, mà c kéo theo a, vậy không c. CPU không quá tải."),
    (92.00, "ds",
     "Còn tiền đề: CPU quá tải hoặc cơ sở dữ liệu bị ngắt, c hoặc d. "
     "Tam đoạn luận tuyển: đã có không c, vậy phải là d. Cơ sở dữ liệu bị ngắt."),
    (122.20, "recap",
     "Không đoán mò. Từng bước một quy tắc, kết luận buộc phải đúng."),
    (136.80, "trap",
     "Giả sử cảnh báo đỏ lại bật. Có suy ra được CPU quá tải không?"),
    (152.00, "puzzle",
     "Đố bạn: từ c kéo theo a và a, suy ra c được không? "
     "Viết có hoặc không ở bình luận, mình sẽ đọc hết."),
]
