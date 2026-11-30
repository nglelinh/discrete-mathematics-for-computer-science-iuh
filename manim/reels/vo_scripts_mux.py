"""Lời dẫn tiếng Việt cho reel mux.py.

Bản phát hành đầu tiên là video không tiếng. File này để thu âm và ghép lời sau
(ElevenLabs / Gemini TTS). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm được ghi từ mốc Marks khi render bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.60, "title",
     "Xin chào. Hôm nay mình nói về bộ chọn kênh hai-trên-một, tiếng Anh gọi là multiplexer, viết tắt MUX."),
    (10.23, "idea",
     "MUX hai-trên-một chọn một trong hai tín hiệu I0, I1, đưa ra ngõ Y. "
     "Bit điều khiển S quyết định đường nào được chọn. "
     "S bằng không thì Y bằng I0. S bằng một thì Y bằng I1."),
    (33.73, "expr",
     "Biểu thức Boole: Y bằng I0 nhân không S, cộng I1 nhân S. "
     "Khi S bằng không, không S bằng một, chỉ số hạng I0 còn lại. "
     "Khi S bằng một, không S bằng không, chỉ số hạng I1 còn lại. "
     "Đó chính là câu if–else ở mức phần cứng: Y bằng S chấm hỏi I1, hai chấm, I0."),
    (59.73, "truth",
     "Bảng chân trị chỉ hai hàng. S bằng không, ngõ ra sao chép I0. S bằng một, ngõ ra sao chép I1."),
    (78.13, "diagram",
     "Sơ đồ cổng: đảo S bằng một cổng NOT. "
     "AND trên nhận I0 và không S. AND dưới nhận I1 và S. "
     "Hai kết quả ấy vào cổng OR, cho ra Y."),
    (101.88, "example",
     "Thử một trường hợp cụ thể: giữ I0 bằng không, I1 bằng một, chỉ đổi S. "
     "S bằng không thì Y bằng I0, bằng không. "
     "S bằng một thì Y bằng I1, bằng một. "
     "Đầu ra bám đúng ngõ được chọn. Không lưu trạng thái — đây là mạch tổ hợp."),
    (126.23, "alu",
     "Trong ALU, nhiều phép toán chạy song song: cộng, AND, OR. "
     "MUX chọn kết quả nào được đưa ra, theo mã lệnh — các bit chọn chính là opcode. "
     "Tổng quát, MUX hai mũ k trên một dùng k bit chọn. "
     "Một MUX hai mũ n trên một còn cài được bất kỳ hàm Boole n biến, đó là ý tưởng LUT của FPGA."),
    (151.73, "recap",
     "Tóm lại: Y bằng I0 nhân không S, cộng I1 nhân S. "
     "S bằng không lấy I0, S bằng một lấy I1. "
     "Hai AND, một NOT, một OR — đúng vai trò if–else ở phần cứng. "
     "Trong ALU, opcode chính là bit chọn của MUX."),
]
