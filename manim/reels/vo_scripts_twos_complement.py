"""Lời dẫn tiếng Việt cho reel twos_complement.py (bài 09-03).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Thời điểm lấy từ mốc Marks bản 1080p60.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.55, "title",
     "Xin chào. Hôm nay mình xem máy tính giữ số âm bằng bù hai. "
     "Thanh ghi 4 bit chỉ có 16 mẫu, xếp thành một vòng như đồng hồ. "
     "Bên phải là 0 đến 7, bên trái là trừ 8 đến trừ 1. "
     "Bit đầu có trọng số trừ 8: bật lên thì thành số âm."),
    (18.50, "count",
     "Đếm lên từng bước cộng 1, từ 0 đến 7. "
     "Mỗi lần cộng, kim chạy quanh vòng, mẫu bit trên thanh ghi đổi theo."),
    (43.45, "overflow",
     "7 là số dương lớn nhất 4 bit. Cộng thêm 1, nhớ lan từ phải sang trái, "
     "thu được 1000. Bit dấu bật, đọc là trừ 8 chứ không phải 8. "
     "Hai số xa nhau nhất lại kề nhau trên vòng."),
    (64.75, "y2038",
     "Year 2038 giống hệt, chỉ là 32 bit. "
     "2 mũ 31 trừ 1 giây, ngày 19 tháng 1 năm 2038, cộng thêm 1 "
     "nhảy về trừ 2 mũ 31, tức năm 1901."),
    (74.05, "negate",
     "Lấy số đối của 5. Viết 5 là 0101, đảo từng bit được 1010, bằng trừ 6. "
     "Đó mới là bù một, lệch một bước. Cộng thêm 1, thành 1011, bằng trừ 5. "
     "Kiểm tra trọng số: trừ 8 cộng 2 cộng 1 bằng trừ 5. "
     "Trên vòng, 5 và trừ 5 đối xứng qua đỉnh 0."),
    (111.55, "subtract",
     "Muốn tính 6 trừ 5, chỉ cần cộng 6 với trừ 5. "
     "0110 cộng 1011, cộng từng cột từ phải sang trái."),
    (143.95, "result",
     "Bit nhớ thứ 5 tràn ra ngoài thanh ghi 4 bit, ta bỏ đi. "
     "Còn lại 0001, bằng 1. Đúng 6 trừ 5 bằng 1, không cần mạch trừ riêng."),
    (153.23, "recap",
     "Tóm lại: bit đầu có trọng số âm. 4 bit đi từ trừ 8 đến 7. "
     "Số đối là đảo bit rồi cộng 1. Phép trừ là cộng với số đối, bỏ bit nhớ tràn. "
     "Cực đại cộng 1 nhảy về cực tiểu âm. Đó chính là câu chuyện của Year 2038."),
]
