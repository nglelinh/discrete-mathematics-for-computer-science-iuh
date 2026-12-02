# Lời dẫn tiếng Việt cho reel đưa CNF về 3CNF, đồng khả thỏa (20-08).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Bài toán ba SAT yêu cầu mỗi mệnh đề có đúng ba literal. Nhưng công thức CNF thông thường có mệnh đề dài một, hai, năm, cả chục literal. Để chứng minh ba SAT cũng khó như SAT, ta cần một phép biến đổi nhanh biến mọi CNF thành ba CNF mà không đổi việc khả thỏa.'),
    (18.52, 'two',
     'Mệnh đề hai literal thì thêm một biến phụ u: viết hai mệnh đề, một có u, một có phủ định của u. Nếu hai literal gốc cùng sai, dù u đúng hay sai vẫn có một mệnh đề sai. Nếu ít nhất một literal đúng thì cả hai mệnh đề đúng. Vậy phép biến đổi giữ nguyên khả năng thỏa.'),
    (35.98, 'one',
     'Mệnh đề chỉ một literal thì thêm hai biến phụ u và v, rồi viết bốn mệnh đề với bốn cách chọn dấu cho u và v. Nếu literal ℓ sai, thì với mỗi cách gán u, v luôn có đúng một mệnh đề trong bốn mệnh đề sai. Nên cả bốn chỉ thỏa khi ℓ đúng.'),
    (53.45, 'chain',
     'Mệnh đề dài, ví dụ năm literal, được tách thành dây chuyền các mệnh đề ba literal. Mỗi biến phụ y xuất hiện hai lần: lần đầu ở dạng dương, lần sau ở dạng phủ định, như một chiếc cầu nối hai mệnh đề kề nhau. Năm literal cần hai biến phụ và ba mệnh đề.'),
    (70.92, 'sound',
     'Vì sao đúng? Giả sử một literal nào đó đúng, chẳng hạn ℓ ba. Mệnh đề đầu cần y một đúng, mệnh đề giữa đã có ℓ ba đúng, mệnh đề cuối cần phủ định y hai đúng nên y hai sai. Chọn y một đúng, y hai sai thì cả ba mệnh đề đều thỏa.'),
    (88.38, 'complete',
     'Chiều ngược lại: nếu mọi literal gốc đều sai thì mệnh đề đầu buộc y một đúng. Khi đó mệnh đề giữa buộc y hai đúng. Nhưng mệnh đề cuối cần phủ định y hai đúng. Mâu thuẫn. Vậy dây chuyền thỏa được khi và chỉ khi có ít nhất một literal gốc đúng.'),
    (105.85, 'size',
     'Còn kích thước: mệnh đề k literal sinh ra k trừ hai mệnh đề và k trừ ba biến phụ. Mệnh đề một literal thành bốn, mệnh đề hai literal thành hai. Tổng kích thước tăng chỉ tuyến tính, nên phép biến đổi chạy trong thời gian đa thức.'),
    (123.32, 'equi',
     'Lưu ý: công thức mới không tương đương logic với công thức cũ, vì có thêm biến phụ. Nhưng chúng đồng khả thỏa: công thức cũ thỏa được khi và chỉ khi công thức mới thỏa được. Với một phép quy dẫn, đồng khả thỏa là đủ.'),
    (140.77, 'conclude',
     'Ghép các mảnh lại: SAT quy dẫn đa thức về ba SAT, và ba SAT thuộc NP vì chứng chỉ là phép gán. Vậy ba SAT là NP đầy đủ. Đây là điểm xuất phát quen thuộc cho nhiều phép quy dẫn khác, như sang bài toán nhóm hay phủ đỉnh.'),
    (158.22, 'puzzle',
     'Tóm lại: mệnh đề ngắn thì đệm biến phụ, mệnh đề dài thì tách thành dây chuyền, và công thức mới đồng khả thỏa với công thức cũ. Đố bạn: một mệnh đề có bảy literal được tách thành bao nhiêu mệnh đề ba literal và dùng bao nhiêu biến phụ?'),
]
