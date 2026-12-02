# Lời dẫn tiếng Việt cho reel SQL đa tập và Bloom filter 10 bit (04-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, 'hook',
     'Bảng A là khách mua sách, có 4 dòng ID: 1, 2, 2, 3. Bảng B là khách mua khóa học: 2, 3, 4. Chú ý: bảng SQL là đa tập, ID 2 xuất hiện hai lần trong A.'),
    (18.52, 'all',
     'UNION ALL nối hai bảng và giữ nguyên mọi bản sao. Bốn dòng của A cộng ba dòng của B: 7 dòng, trong đó 2 xuất hiện ba lần và 3 xuất hiện hai lần.'),
    (35.98, 'union',
     'UNION là phép hợp tập chuẩn: mọi bản sao gộp lại thành một. Ba token số 2 bay về cùng một ô, hai token số 3 cũng vậy. Còn đúng 4 dòng: 1, 2, 3, 4.'),
    (53.45, 'inter',
     'INTERSECT giữ các ID có ở cả hai bảng: 2 và 3. EXCEPT lấy A trừ B: chỉ còn khách 1, người mua sách nhưng chưa mua khóa học. Cả hai đều khử trùng như tập hợp.'),
    (70.92, 'join',
     'INNER JOIN xét đủ 12 cặp của tích Descartes 4 nhân 3, rồi giữ cặp có ID bằng nhau. Vì A có hai dòng ID 2, cặp 2, 2 xuất hiện hai lần, thêm cặp 3, 3: tổng cộng 3 dòng, không phải 2.'),
    (88.38, 'ins4',
     'Phần hai: Bloom filter 10 bit với hai hàm băm modulo 10. Chèn x bằng 4: h1 bằng 9, h2 bằng 14, vòng qua số 0 nên còn 4. Bật bit 9 và bit 4. Vòng tròn chính là phép mod.'),
    (105.85, 'ins7',
     'Chèn x bằng 7: h1 bằng 15, mod 10 là 5. h2 bằng 23, chạy hơn hai vòng, dừng ở 3. Bây giờ các bit 3, 4, 5 và 9 đang sáng, sáu bit còn lại vẫn bằng 0.'),
    (123.32, 'neg',
     'Hỏi 6: h1 ra 3, bit đang sáng, nhưng h2 ra 0, bit bằng 0. Chỉ cần một bit 0 là chắc chắn 6 chưa từng được chèn. Hỏi 2 cũng vậy: bit 5 sáng nhưng bit 8 tắt.'),
    (140.77, 'fp',
     'Hỏi 9: h1 bằng 19, ra bit 9. h2 bằng 29, cũng ra bit 9. Bit 9 đã được số 4 bật từ trước, nên bộ lọc báo có thể có. Nhưng 9 chưa từng được chèn: đó là dương tính giả, cái giá của mảng bit hữu hạn.'),
    (158.22, 'puzzle',
     'Đố bạn: chèn thêm x bằng 1. Bit nào được bật? Sau đó hỏi lại 6, bộ lọc vẫn chắc chắn trả lời không chứ? Và hỏi 8 thì sao? Viết ra ở bình luận, mình sẽ đọc hết.'),
]
