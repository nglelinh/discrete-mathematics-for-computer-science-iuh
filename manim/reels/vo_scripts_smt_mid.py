# Lời dẫn tiếng Việt cho reel SMT bắt tràn i32 của mid=(low+high)/2 (02-05).
# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Công thức điểm giữa quen thuộc: mid bằng low cộng high, chia 2. Low và high đều không âm. Mid có thể ra số âm không?"),
    (18.50, "bound",
     "Trên kiểu i32, số lớn nhất là 2 mũ 31 trừ 1, hơn 2 tỷ 147 triệu. Cộng vượt trần thì quay vòng theo bù 2, có thể ra số âm."),
    (35.95, "query",
     "Gửi Z3 một truy vấn phủ định: tìm low, high không âm, low không vượt high, nhưng mid tính trong i32 lại nhỏ hơn 0."),
    (53.40, "sat",
     "Z3 trả về SAT, kèm một phản ví dụ: low và high cùng bằng 2 mũ 30, tức 1 tỷ 073 triệu."),
    (70.85, "sum",
     "Cộng hai số: 2 mũ 30 cộng 2 mũ 30 bằng 2 mũ 31, tức 2 tỷ 147 triệu 483 nghìn 648. Lớn hơn trần i32 đúng một đơn vị."),
    (88.30, "wrap",
     "Trong i32, 2 mũ 31 quay vòng thành âm 2 tỷ 147 triệu. Chia 2, mid bằng âm 1 tỷ 073 triệu — vượt ra ngoài biên mảng."),
    (105.75, "danger",
     "Low và high đều dương, vậy mà mid âm. Công thức cũ từng sống gần hai mươi năm trong tìm kiếm nhị phân trước khi bị bắt."),
    (123.20, "fix",
     "Bản sửa chuẩn: mid bằng low cộng hiệu high trừ low, chia 2. Không cộng hai số lớn với nhau, nên không vượt trần i32."),
    (140.65, "unsat",
     "Hỏi lại đúng truy vấn phủ định trên công thức mới, Z3 trả về UNSAT. Đó là chứng minh: không một cặp hợp lệ nào còn làm mid âm."),
    (158.10, "puzzle",
     "Đố bạn: ngoài cặp low bằng high bằng 2 mũ 30, nêu một cặp low, high khác cũng làm mid âm trong i32. "
     "Viết hai số ở bình luận, mình sẽ đọc hết."),
]
