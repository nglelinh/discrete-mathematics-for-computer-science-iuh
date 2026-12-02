# Lời dẫn tiếng Việt cho reel Tập lũy thừa và chuỗi bit 3-bit (04-01).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Tập A có ba phần tử a, b, c. Câu hỏi: A có bao nhiêu tập con, và làm sao liệt kê đủ mà không sót, không trùng cái nào?'),
    (18.50, 'choice',
     'Mỗi phần tử chỉ có hai lựa chọn độc lập: được chọn vào tập con, ghi 1, hoặc không được chọn, ghi 0. Ba phần tử, ba công tắc.'),
    (35.97, 'tree',
     'Vẽ thành cây quyết định: tầng một hỏi a, tầng hai hỏi b, tầng ba hỏi c. Đi trái là 0, đi phải là 1. Mỗi đường từ gốc xuống lá là một cách chọn.'),
    (52.98, 'leaves',
     'Ghi lại các bước rẽ, mỗi lá thành một chuỗi 3 bit, từ 000 đến 111. Đọc bit theo thứ tự a, b, c là biết ngay tập con tương ứng.'),
    (70.45, 'mask',
     'Đây là bitmask. Với mask 101, bit của a bằng 1 nên a vào tập, bit của b bằng 0 nên b ở ngoài, bit của c bằng 1 nên c vào. Kết quả là tập a, c.'),
    (87.92, 'count',
     'Muốn liệt kê đủ mà không trùng, chỉ cần đếm mask từ 0 đến 7. Mỗi số đúng một tập con, mỗi tập con đúng một số. Đây là song ánh giữa tập lũy thừa và chuỗi bit.'),
    (105.38, 'pop',
     'Xếp các tập con theo số phần tử, cũng là số bit 1 trong mask. Ta được 1 tập rỗng, 3 tập một phần tử, 3 tập hai phần tử và 1 tập đầy đủ: hàng 1, 3, 3, 1 của tam giác Pascal.'),
    (122.85, 'trap',
     'Cái bẫy kinh điển: tập a là tập con của A, đúng. Nhưng tập a không phải phần tử của A, vì phần tử của A là chữ a, không phải tập chứa a. Còn tập a lại là phần tử của tập lũy thừa P của A.'),
    (140.30, 'double',
     'Thêm phần tử thứ tư là d. Mỗi tập con cũ sinh ra đúng hai tập mới: không có d, hoặc có d. Số tập con gấp đôi, từ 8 lên 16. Tổng quát, n phần tử cho 2 mũ n tập con.'),
    (157.75, 'puzzle',
     'Đố bạn hai câu. Một: mask 110 ứng với tập con nào của a, b, c? Hai: nếu A có 5 phần tử, có bao nhiêu tập con chứa a? Viết ra ở bình luận, mình sẽ đọc hết.'),
]
