# Lời dẫn tiếng Việt cho reel gợi ý kết bạn bằng M_R bình phương (05-06).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Mạng xã hội nhỏ có bốn người: An, Bình, Chi, Dũng. Bốn cặp bạn: An với Bình, An với Chi, Bình với Dũng, Chi với Dũng. An và Dũng chưa kết bạn. Hệ thống nên gợi ý ai cho An?'),
    (18.52, 'adj',
     'Viết quan hệ bạn bè thành ma trận kề 4 nhân 4. Ô i, j bằng 1 khi i và j là bạn. Vì tình bạn hai chiều, ma trận đối xứng qua đường chéo.'),
    (35.98, 'paths',
     'Một người bạn chung chính là một đường đi hai bước. Từ An qua Bình đến Dũng, và từ An qua Chi đến Dũng. Có đúng 2 đường, nghĩa là An và Dũng có 2 bạn chung.'),
    (53.45, 'cell14',
     'Phép nhân ma trận thường làm đúng việc đếm đó. Ô An, Dũng của M bình phương là hàng An nhân cột Dũng: 0 nhân 0, cộng 1 nhân 1, cộng 1 nhân 1, cộng 0 nhân 0, bằng 2. Mỗi tích bằng 1 là một bạn chung.'),
    (70.92, 'cell23',
     'Tương tự, ô Bình, Chi bằng 1 nhân 1 cộng 0 cộng 0 cộng 1 nhân 1, bằng 2. Hai bạn chung là An và Dũng. Bình và Chi cũng là một cặp nên được gợi ý.'),
    (88.38, 'full',
     'Tính hết 16 ô, ta được M bình phương. Đường chéo toàn số 2, còn các số 2 ngoài đường chéo nằm đúng ở hai cặp chưa là bạn: An với Dũng, Bình với Chi.'),
    (105.85, 'diag',
     'Vì sao đường chéo bằng 2? Ô An, An đếm đường đi hai bước từ An quay về An: An qua Bình rồi về, An qua Chi rồi về. Đó chính là bậc của An, tức số bạn An đang có.'),
    (123.32, 'suggest',
     'Đọc hàng An của M bình phương. Bỏ ô đường chéo, vì đó là bậc. Bỏ những người đã là bạn, Bình và Chi. Còn lại Dũng với điểm 2 bạn chung: ứng viên sáng giá nhất.'),
    (140.77, 'bool',
     'Đây là phép hợp thành quan hệ R hợp R. Nhân Boolean chỉ trả lời có đường hai bước hay không. Nhân số học còn đếm số đường, nên cho điểm xếp hạng gợi ý. Mạng xã hội thật dùng chính ý tưởng này ở quy mô lớn.'),
    (158.22, 'puzzle',
     'Đố bạn: thêm người thứ năm là Em, bạn của Bình và Dũng. Tính hàng Em của M bình phương: hệ thống gợi ý ai cho Em, và mỗi người có bao nhiêu bạn chung? Viết ra ở bình luận, mình sẽ đọc hết.'),
]
