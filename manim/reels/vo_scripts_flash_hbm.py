# Lời dẫn tiếng Việt cho reel lưu lượng HBM FlashAttention vs Attention chuẩn (10-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Chuỗi 4.096 token, chiều ẩn 64. Attention chuẩn ghi một ma trận N nhân N ra bộ nhớ HBM. Bao nhiêu phần tử? Chia khối tiết kiệm được mấy lần?"),
    (18.50, "square",
     "N nhân N bằng 4.096 bình phương, đúng 16 triệu 777 nghìn 216, khoảng 16,78 triệu phần tử. Cả ma trận điểm S lẫn ma trận softmax P đều từng đó."),
    (35.95, "bottleneck",
     "Trên GPU, SRAM trên chip rất nhỏ nhưng nhanh. HBM chậm hơn hàng chục lần. Điểm nghẽn thật sự là số byte đi qua lại, không phải số phép nhân."),
    (53.40, "tile",
     "FlashAttention chia khối vừa khít SRAM, M bằng 65.536 phần tử. Lưu lượng HBM còn bậc N bình phương nhân d bình phương, chia M. d bằng 64, nên d bình phương bằng 4.096."),
    (70.85, "ratio",
     "Tỷ số d bình phương trên M: 4.096 chia 65.536, đúng bằng 1 trên 16. Lưu lượng HBM còn một phần mười sáu so với ghi ma trận N nhân N."),
    (88.30, "bars",
     "Cùng N, cùng d: Attention chuẩn khoảng 16,78 triệu phần tử trên HBM, Flash còn khoảng 1,05 triệu. Giảm đúng 16 lần."),
    (105.75, "stats",
     "Softmax online giữ hai thống kê trên mỗi khối: m là max theo hàng, ell là tổng chuẩn hóa. Khối 1: m bằng 2, ell bằng 1. Khối 2: m bằng 3, ell bằng 1."),
    (123.20, "merge",
     "Gộp như chia để trị: m mới là max của 2 và 3, bằng 3. Ell mới bằng e mũ 2 trừ 3 nhân 1, cộng e mũ 0 nhân 1. Một trên e cộng 1, khoảng 1,368."),
    (140.65, "moral",
     "Kết quả khớp attention chuẩn, từng phần tử. Tư duy truy hồi của chương không đổi; điểm khác là đại lượng chi phí lúc này đo lưu lượng HBM, đúng nút thắt trên GPU."),
    (158.10, "puzzle",
     "Đố bạn: nếu N tăng lên 8.192, cùng d bằng 64 và M bằng 65.536, hệ số giảm lưu lượng còn 16 lần không? Vì sao? "
     "Viết câu trả lời ở bình luận, mình sẽ đọc hết."),
]
