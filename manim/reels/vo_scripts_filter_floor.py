# Lời dẫn tiếng Việt cho reel chứng minh sàn log2(1/epsilon) bit mỗi khóa bằng chuồng bồ câu (08-04).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Bộ lọc Bloom, xor hay binary fuse đều cho phép một tỷ lệ dương tính giả epsilon. Với epsilon bằng 1 phần 256, không bộ lọc nào dùng được ít hơn 8 bit mỗi khóa. Ta sẽ chứng minh điều đó chỉ bằng phép đếm chuồng bồ câu.'),
    (18.52, 'setup',
     'Thu nhỏ bài toán: vũ trụ có 16 khóa, và ta cần lưu một tập S gồm 2 khóa, ví dụ 3 và 9. Có tổ hợp 16 chập 2, bằng 120 tập S khác nhau có thể xảy ra. Đó là 120 con bồ câu.'),
    (35.98, 'exact',
     'Một cấu trúc m bit chỉ có 2 mũ m trạng thái, đó là các chuồng. Muốn trả lời chính xác tuyệt đối, mỗi tập S phải có trạng thái riêng, nên 2 mũ m ít nhất 120, tức cần 7 bit. Ít hơn, hai tập buộc phải chung một trạng thái.'),
    (53.45, 'accept',
     'Bây giờ cho phép sai: epsilon bằng 1 phần 4. Trong 14 khóa không thuộc S, bộ lọc được nói có nhầm với tối đa 3 phẩy 5, tức 3 khóa. Vậy mỗi trạng thái của bộ lọc tương ứng một tập chấp nhận A chứa S, có nhiều nhất 5 khóa.'),
    (70.92, 'cover',
     'Cùng một trạng thái đó trả lời đúng cho mọi tập S hai khóa nằm gọn trong A. Đếm các cặp trong 5 khóa: 5 chập 2 bằng 10. Mỗi cạnh sáng là một tập S. Vậy mỗi chuồng chứa tối đa 10 con bồ câu.'),
    (88.38, 'count',
     'Giờ là nguyên lý chuồng bồ câu: 120 con bồ câu, mỗi chuồng chứa nhiều nhất 10, nên cần ít nhất 12 chuồng. 2 mũ m phải lớn hơn hoặc bằng 12, tức m ít nhất log 2 của 12, khoảng 3 phẩy 58, làm tròn lên 4 bit.'),
    (105.85, 'general',
     'Tổng quát hóa: số chuồng nhân sức chứa mỗi chuồng phải phủ hết số tập. Khi vũ trụ lớn hơn rất nhiều so với n, tỷ số đó xấp xỉ 1 chia epsilon mũ n. Lấy log: m ít nhất n nhân log 2 của 1 chia epsilon. Với ví dụ, 2 nhân 2 bằng đúng 4 bit.'),
    (123.32, 'chart',
     'Vẽ sàn đó theo epsilon: mỗi lần giảm epsilon một nửa, sàn tăng đúng 1 bit mỗi khóa. Bloom filter cổ điển nằm trên sàn 44 phần trăm. Mọi thiết kế mới chỉ có thể tiến sát đường vàng, còn vùng dưới nó là bất khả theo nguyên lý chuồng bồ câu.'),
    (140.77, 'limit',
     'Đẩy epsilon về 0 thì sàn tăng không ngừng, và tại epsilon bằng 0 ta quay về bài toán lưu chính xác: mỗi tập một chuồng, 120 chuồng, gần 7 bit. Dương tính giả không phải lỗi thiết kế, mà là cái giá để có ít chuồng hơn bồ câu.'),
    (158.22, 'puzzle',
     'Đố bạn: vẫn vũ trụ 16 khóa và tập 2 khóa, nhưng giờ epsilon bằng 1 phần 8. Mỗi trạng thái phục vụ được tối đa bao nhiêu tập S? Cần ít nhất bao nhiêu trạng thái, và bao nhiêu bit? Viết phép đếm của bạn ở bình luận nhé.'),
]
