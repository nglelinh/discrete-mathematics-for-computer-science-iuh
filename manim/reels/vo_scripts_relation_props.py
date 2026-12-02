# Lời dẫn tiếng Việt cho reel chẩn đoán 4 tính chất quan hệ (05-02).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Trên tập 1, 2, 3, xét ba quan hệ. R1 gồm ba khuyên và cặp 1, 2. R2 chỉ có ba khuyên, là quan hệ đồng nhất. R3 gồm 1 đến 2 và 2 đến 3. Ta chẩn đoán bốn tính chất, mỗi kết luận Sai phải có phản ví dụ.'),
    (18.52, 'refl',
     'Phản xạ: mọi đỉnh phải có khuyên. R1 và R2 đủ ba khuyên nên Đúng. R3 không có khuyên nào, phản ví dụ: thiếu cặp 1, 1. Vậy R3 Sai.'),
    (35.98, 'sym',
     'Đối xứng: có mũi tên a đến b thì phải có mũi tên ngược b về a. R1 có 1 đến 2 nhưng thiếu 2 về 1, Sai. R2 chỉ có khuyên, khuyên tự đối xứng, Đúng. R3 có 1 đến 2, thiếu chiều về, Sai.'),
    (53.45, 'anti',
     'Phản đối xứng: với hai đỉnh khác nhau, không được có mũi tên cả hai chiều. Soi cả ba quan hệ, không có cặp nào đi hai chiều. Cả ba đều Đúng, kể cả R2.'),
    (70.92, 'trans',
     'Bắc cầu: cứ đi được hai bước a đến b đến c thì phải có cung tắt a đến c. R1: các đường hai bước đều kết thúc ở cặp đã có. R2 hiển nhiên Đúng. R3 đi 1 đến 2 đến 3 nhưng thiếu 1 đến 3, Sai.'),
    (88.38, 'table',
     'Gom lại thành bảng. R1: phản xạ, phản đối xứng, bắc cầu, nhưng không đối xứng. R2 đúng cả bốn. R3 chỉ phản đối xứng. Mỗi ô Sai đều đã có một phản ví dụ cụ thể.'),
    (105.85, 'both',
     'Điểm đáng nhớ: R2 vừa đối xứng vừa phản đối xứng. Ma trận của nó là ma trận đơn vị, lật qua đường chéo vẫn y nguyên. Các cặp trên đường chéo không bao giờ vi phạm phản đối xứng.'),
    (123.32, 'mt',
     'Kiểm tra đối xứng bằng ma trận: lật qua đường chéo rồi so. Với R1, số 1 ở hàng 1 cột 2 lật xuống hàng 2 cột 1, nơi ma trận gốc là 0. M khác M chuyển vị, nên R1 không đối xứng.'),
    (140.77, 'msq',
     'Bắc cầu cũng kiểm tra được bằng ma trận: tích Boolean M nhân M ghi lại mọi đường đi hai bước. R3 bình phương có số 1 ở hàng 1 cột 3, nhưng M gốc là 0 ở đó. Thiếu đúng cặp 1, 3.'),
    (158.22, 'puzzle',
     'Đố bạn: cần thêm ít nhất bao nhiêu cặp để R3 trở thành bắc cầu? Và cần thêm bao nhiêu cặp để R3 vừa phản xạ vừa đối xứng? Viết ra ở bình luận, mình sẽ đọc hết.'),
]
