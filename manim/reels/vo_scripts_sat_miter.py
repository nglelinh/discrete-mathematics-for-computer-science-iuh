# Lời dẫn tiếng Việt cho reel SAT kiểm chứng tương đương mạch (13-08).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Hai mạch tổ hợp: C1 là mạch gốc, C2 là bản sau tối ưu. Chúng có bằng nhau trên mọi đầu vào? Không thể vét 2 mũ n bằng tay."),
    (18.50, "miter",
     "Ghép hai ngõ ra vào một cổng XOR, được mạch miter. M bằng 1 đúng khi hai mạch khác nhau trên đầu vào đó."),
    (35.95, "hunt",
     "Mục tiêu của bộ giải: tìm một đầu vào x sao cho M bằng 1, nghĩa là hai mạch cho kết quả khác nhau. Đó chính là phản ví dụ."),
    (53.40, "tseitin",
     "Mã hóa mạch thành CNF bằng Tseitin: mỗi cổng thêm một biến phụ và chỉ tốn 3 đến 4 mệnh đề. Số mệnh đề tăng tuyến tính, không nở theo hàm mũ."),
    (70.85, "and",
     "Cổng AND: z khi và chỉ khi x và y. Viết thành ba mệnh đề: không x cộng không y cộng z, rồi x cộng không z, rồi y cộng không z."),
    (88.30, "check",
     "Kiểm tra tay: x và y cùng 1, mệnh đề đầu ép z bằng 1. Nếu x bằng 0, mệnh đề thứ hai ép z bằng 0. Đúng định nghĩa AND, không cần khai triển SOP."),
    (105.75, "cdcl",
     "Bộ giải CDCL gán thử. Mỗi lần gặp mâu thuẫn, nó phân tích nguyên nhân và học thêm một mệnh đề, để không bao giờ lặp lại nhánh sai đó."),
    (123.20, "sat",
     "Nếu bộ giải trả SAT, nó chỉ đích danh vector đầu vào làm hai mạch khác nhau. Đó là lỗi, bắt được trước khi đưa chip đi sản xuất."),
    (140.65, "unsat",
     "Nếu trả về UNSAT, M không bao giờ bằng 1. Hai mạch giống nhau trên cả 2 mũ n đầu vào. Đó là chứng minh toán học, không phải lời đoán."),
    (158.10, "puzzle",
     "Đố bạn: viết ba mệnh đề Tseitin cho cổng OR, z khi và chỉ khi x hoặc y. Ba mệnh đề đó là gì? "
     "Viết ra ở bình luận, mình sẽ đọc hết."),
]
