# Lời dẫn tiếng Việt cho reel tô màu đồ thị, đồ thị hai phía và ghép cặp Hall (17-03).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Sáu môn thi. Hai môn nối nhau nếu có sinh viên học cả hai, nên không thể thi cùng ca. Mỗi ca thi là một màu, hai đỉnh kề nhau phải khác màu. Câu hỏi: cần ít nhất bao nhiêu ca, tức bao nhiêu màu?'),
    (18.52, 'greedy',
     'Cách tham lam: đi lần lượt từng đỉnh, tô màu có số thứ tự nhỏ nhất mà hàng xóm chưa dùng. Theo thứ tự T1, L1, T2, L2, T3, L3: xanh, xanh, cam, cam, rồi T3 kề với cả xanh lẫn cam, phải mở màu thứ ba.'),
    (35.98, 'optimal',
     'Nhưng nhìn kỹ: mọi cạnh đều nối hàng trên với hàng dưới. Tô cả hàng trên màu xanh, cả hàng dưới màu cam là xong, chỉ hai ca thi. Tham lam phụ thuộc thứ tự duyệt và có thể tệ hơn tối ưu rất xa. Sắc số của đồ thị này bằng 2.'),
    (53.45, 'odd',
     'Thử chu trình năm đỉnh. Tô xen kẽ xanh, cam, xanh, cam, xanh. Đỉnh thứ năm xanh lại kề đỉnh một cũng xanh. Đụng! Chu trình có số đỉnh lẻ thì không thể tô bằng hai màu, phải thêm màu thứ ba.'),
    (70.92, 'bipartite',
     'Từ đó có một định lý đẹp: đồ thị là hai phía khi và chỉ khi tô được bằng hai màu, khi và chỉ khi không có chu trình lẻ. Kiểm tra rất nhanh bằng BFS, tô xen kẽ theo từng tầng. Nhưng hỏi tô được bằng ba màu không thì đã là bài NP đầy đủ.'),
    (88.38, 'hall_bad',
     'Chuyển sang ghép cặp. Ba ứng viên A, B, C và ba công việc. A chỉ làm được J1, B cũng chỉ J1, C làm được cả ba. Xét nhóm A và B: hai người nhưng chung lại chỉ biết một việc. Định lý Hall nói: vậy là không thể xếp đủ việc cho cả ba.'),
    (105.85, 'hall_ok',
     'Sửa lại: B biết thêm J2, còn C làm J2 và J3. Giờ kiểm tra cả bảy nhóm con: mỗi người, mỗi cặp, và cả ba. Nhóm nào cũng biết số việc ít nhất bằng số người. Điều kiện Hall thoả mãn, nên chắc chắn tồn tại cách ghép hoàn hảo.'),
    (123.32, 'augment',
     'Tìm cách ghép bằng đường tăng. Giả sử đã ghép B với J1, C với J3. A chỉ biết J1 mà J1 đã có người. Đi đường A, J1, B, J2: đảo trạng thái các cạnh trên đường này. B chuyển sang J2, A nhận J1. Ghép đủ ba cặp.'),
    (140.77, 'hardness',
     'Bản đồ độ khó: kiểm tra hai phía và ghép cặp trên đồ thị hai phía đều giải nhanh trong thời gian đa thức. Nhưng tô ba màu là NP đầy đủ, tính đúng sắc số là NP khó. Vì vậy lịch thi thật thường dùng tham lam kèm heuristic.'),
    (158.22, 'puzzle',
     'Tóm lại: hai phía tương đương hai màu, tương đương không có chu trình lẻ; định lý Hall cho biết khi nào ghép được đủ cặp. Đố bạn: bánh xe W5 gồm chu trình năm đỉnh cộng một đỉnh ở tâm nối với tất cả. Cần ít nhất bao nhiêu màu?'),
]
