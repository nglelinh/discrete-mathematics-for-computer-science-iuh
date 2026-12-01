# Lời dẫn tiếng Việt cho reel Lean kiểm tra chứng minh quy nạp 2·sum(n)=n(n+1) (03-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Một chứng minh quy nạp cho hai nhân tổng từ không đến n, bằng n nhân n cộng 1. Lean không tin chữ viết tay. Máy kiểm tra từng bước thế nào?"),
    (18.50, "goals",
     "Bộ kiểm tra kiểu tự sinh đúng hai mục tiêu: cơ sở, và bước từ k sang k cộng 1. Không thể bỏ sót một trong hai."),
    (35.95, "base",
     "Mục tiêu cơ sở: hai nhân sum của không, phải bằng không nhân một. Đây là bước nhiều người viết tay hay quên."),
    (53.40, "rfl",
     "Nhân rút gọn hai vế, còn 0 bằng 0. Khớp bằng tính phản xạ, tactic rfl. Mục tiêu cơ sở đóng."),
    (70.85, "ih",
     "Giả thiết quy nạp: 2 nhân sum k bằng k nhân k cộng 1. Phải chứng minh điều tương tự cho k cộng 1, vế phải là k cộng 1 nhân k cộng 2."),
    (88.30, "expand",
     "Khai triển định nghĩa đệ quy: sum của k cộng 1 là sum k cộng k cộng 1. Nhân 2 vào, được 2 sum k cộng 2 nhân k cộng 1."),
    (105.75, "rewrite",
     "Thay đúng giả thiết ih vào chỗ 2 nhân sum k. Còn k nhân k cộng 1, cộng 2 nhân k cộng 1."),
    (123.20, "factor",
     "Gom nhân tử k cộng 1, ra k cộng 1 nhân k cộng 2. Khớp một trăm phần trăm vế phải. Bước quy nạp đóng."),
    (140.65, "moral",
     "Cả hai mục tiêu đóng. AI có thể đề xuất các bước, nhưng nhân Lean soát từng bước. Quên cơ sở, hoặc dùng biến chưa chứng minh, là lỗi đỏ."),
    (158.10, "puzzle",
     "Đố bạn: nếu chỉ viết bước quy nạp, quên mục tiêu cơ sở, Lean có chấp nhận chứng minh không? Mục tiêu nào còn mở? "
     "Viết câu trả lời ở bình luận, mình sẽ đọc hết."),
]
