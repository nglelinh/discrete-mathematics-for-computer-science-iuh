# Lời dẫn tiếng Việt cho reel cardinality: 1 triệu DNS qps, nén GROUP BY, HyperLogLog (09-09).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Một triệu truy vấn DNS mỗi giây. Tổng hợp xong, bảng còn bao nhiêu dòng? Phụ thuộc cột bạn chọn để gom nhóm."),
    (16.50, "rcode",
     "Gom theo mã phản hồi: khoảng mười giá trị. Một triệu dòng còn tối đa mười dòng. Tỷ lệ nén một trăm nghìn lần."),
    (31.95, "qname",
     "Gom theo tên miền trong đợt tấn công subdomain ngẫu nhiên: 950.000 giá trị phân biệt. Nén chỉ 1,05 lần. Hầu như không giảm được dòng nào."),
    (47.40, "bound",
     "Tỷ lệ nén bị chặn trên bởi N chia lực lượng cột. Khi số giá trị phân biệt gần bằng số dòng thô, tổng hợp không còn là phép màu."),
    (62.85, "incident",
     "Bảng tổng hợp theo zone chỉ thấy tín hiệu mờ: zone hơi chậm. Nhật ký chưa gom mới chỉ ra vài tên miền cụ thể bị chậm bất thường."),
    (78.30, "hll",
     "Cần biết có bao nhiêu tên miền khác nhau? Không lưu từng khóa. HyperLogLog ước lượng lực lượng với vài kilobyte, sai số khoảng một phần trăm."),
    (93.75, "zeros",
     "Hàm băm biến mỗi khóa thành chuỗi bit như tung đồng xu. Xác suất k bit 0 đầu bằng 2 mũ trừ k. Thấy năm số 0: khoảng 32 giá trị phân biệt."),
    (109.20, "regs",
     "Một thanh ghi dễ lệch. Chia bốn giỏ, nhớ số 0 dài nhất: 4, 5, 4 và 3. Trung bình điều hòa: tổng 2 mũ trừ M bằng 9/32. "
     "Nhân 0,532 với 16, chia 9/32, ra khoảng 30,3 phần tử phân biệt. Chỉ lưu bốn số nguyên."),
    (140.10, "moral",
     "Cột ít giá trị phân biệt để theo dõi xu hướng. Cột nhiều giá trị: dùng HyperLogLog hoặc nhật ký lấy mẫu để tìm đúng khóa gây sự cố."),
    (155.55, "puzzle",
     "Đố bạn: nếu chuỗi băm bắt đầu bằng sáu bit 0, ước lượng số giá trị phân biệt khoảng bao nhiêu? Viết một số ở bình luận, mình sẽ đọc hết."),
]
