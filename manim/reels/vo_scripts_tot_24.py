# Lời dẫn tiếng Việt cho reel Tree-of-Thoughts và Game of 24 (16-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Trò chơi 24: cho bốn số 4, 9, 10, 13. Dùng cộng, trừ, nhân, chia, mỗi số đúng một lần, sao cho kết quả bằng 24. Bạn thử nghĩ vài giây đi. Rồi xem một mô hình ngôn ngữ giải bài này thế nào.'),
    (18.52, 'cot',
     'Cách thường gặp là chuỗi suy nghĩ: viết từng bước một mạch từ trên xuống. 13 nhân 10 bằng 130, trừ 9 được 121, chia 4 ra ba mươi phẩy hai lăm. Sai rồi, nhưng mô hình không có cách quay lại. Bước đầu đã đi lạc thì cả bài hỏng.'),
    (35.98, 'expand',
     'Cây suy nghĩ làm khác: từ trạng thái gốc, mô hình đề xuất vài bước khả dĩ, mỗi bước là một nhánh. Nhánh A: 13 trừ 9 bằng 4, còn 4, 4, 10. Nhánh B: 4 nhân 9 bằng 36. Nhánh C: 13 nhân 10 bằng 130. Rồi chính mô hình chấm điểm từng nhánh.'),
    (53.45, 'prune',
     'Nhánh C còn số 130, quá lớn, cắt bỏ ngay, khỏi tốn công. Đào sâu nhánh A: từ 4, 4, 10, lấy 10 trừ 4 bằng 6, còn 4 và 6. Rồi 4 nhân 6 bằng 24. Tìm ra lời giải: 10 trừ cho 13 trừ 9, tất cả nhân 4.'),
    (70.92, 'explode',
     'Tại sao phải cắt tỉa? Từ bốn số, chọn hai số có sáu cách, ghép bằng sáu phép tính có thứ tự: 36 nhánh. Tầng hai đã có 648 nút, tầng ba 3888 lá. Số nút tăng theo b mũ d, nên một bộ chấm điểm tốt giúp cắt nhánh chết thật sớm.'),
    (88.38, 'beam',
     'Chiến lược thứ nhất là BFS kiểu beam. Mở rộng mọi nút ở tầng hiện tại, chấm điểm tất cả, rồi chỉ giữ lại ba nút điểm cao nhất để đi tiếp. Các nút còn lại bị bỏ. Cứ thế từng tầng một cho tới đích.'),
    (105.85, 'dfs',
     'Chiến lược thứ hai là DFS có quay lui. Đào sâu nhánh B trước: 13 cộng 10 được 23, còn 23 và 36, không ra 24, lùi lại. Thử 36 cộng 13 bằng 49, còn 10 và 49, cũng ngõ cụt, lùi về gốc. Sang nhánh A thì tìm ra 24.'),
    (123.32, 'eval',
     'Linh hồn của cây suy nghĩ là bộ chấm điểm. Với mỗi trạng thái, mô hình tự hỏi: từ đây còn với tới 24 không? 4 và 6: chắc chắn được. 4, 4, 10: có thể. 4, 9, 130: không thể, cắt. Đây chính là hàm lượng giá heuristic.'),
    (140.77, 'results',
     'Kết quả trong bài báo năm 2023: trên trò chơi 24, GPT 4 dùng chuỗi suy nghĩ chỉ giải đúng 4 phần trăm. Dùng cây suy nghĩ, giữ năm nhánh mỗi tầng, tỉ lệ vọt lên 74 phần trăm. Cùng một mô hình, chỉ khác ở thuật toán duyệt cây của chương 16.'),
    (158.22, 'puzzle',
     'Tóm lại: cây suy nghĩ biến lời giải thành tìm kiếm trên cây, với BFS beam hoặc DFS quay lui cộng một hàm đánh giá để cắt nhánh sớm. Đố bạn một bài rất khó: ra 24 từ bốn số 1, 5, 5, 5. Gợi ý: ở bước giữa phải dùng tới phân số.'),
]
