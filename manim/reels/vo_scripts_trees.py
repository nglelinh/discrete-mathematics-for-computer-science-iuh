"""Lời dẫn tiếng Việt cho reel trees.py (bài 16-01).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Tám đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Năm ngôi nhà, năm con đường, nhìn đã thấy một vòng. "
     "Đi 1, rồi 2, 5, 3, và về lại 1. "
     "Có chu trình thì chưa phải là cây."),
    (18.45, "tree",
     "Bỏ đúng một cạnh của vòng. Còn 4 cạnh, 5 đỉnh: E bằng V trừ 1. "
     "Vẫn liên thông, không còn vòng. Đây mới là cây."),
    (35.95, "path",
     "Từ 4 tới 3 chỉ có một đường. Theo dõi viên bi vàng. "
     "Giữa mọi cặp đỉnh, đúng một đường đi đơn: đó là đặc trưng của cây."),
    (55.45, "add",
     "Thêm lại cạnh 3–5: ngay lập tức có đúng một chu trình. "
     "Cây cộng một cạnh thì ra đúng một vòng, không còn là cây. "
     "Gỡ cạnh thừa đi, E lại bằng V trừ 1."),
    (80.95, "cut",
     "Còn nếu xóa một cạnh của cây, chẳng hạn 1–3? "
     "Đỉnh 3 tách ra, mất liên thông. Cây không chịu mất cạnh nào. "
     "Gắn lại cạnh 1–3, năm nhà lại thành một cây."),
    (106.95, "leaves",
     "Ba đỉnh bậc 1: 3, 4 và 5, đó là các lá. "
     "Mọi cây có từ hai đỉnh trở lên đều có ít nhất hai lá. "
     "Ngắt lá 4 cùng cạnh nối của nó: còn 4 đỉnh, 3 cạnh, vẫn là cây."),
    (133.25, "root",
     "Chọn 1 làm gốc. Mỗi nhà còn lại có đúng một đường từ gốc, như thư mục. "
     "Ba cách nói cùng một điều: liên thông không vòng, E bằng V trừ 1, và đúng một đường đi."),
    (151.65, "puzzle",
     "Đố bạn: sáu đỉnh, sáu cạnh, vẫn liên thông. Đây có phải là cây? "
     "Viết câu trả lời ở bình luận, mình sẽ đọc hết."),
]
