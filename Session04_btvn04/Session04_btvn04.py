count = 0
bingo = 79
while True:
    count += 1
    game = int(input(f"Lượt đoán {count} - Nhập số của bạn: "))
    if game > bingo:
        print(f"=> Gợi ý: số của bạn lớn hơn mã số may mắn!")
    elif game < bingo:
        print(f"=> Gợi ý: số của bạn nhỏ hơn mã số may mắn!")
    elif game == bingo:
        print(f"=> Chúc mừng! Bạn đã đoán chính xác số may mắn!")
        break
    if count >= 5:
        break
print("---TRÒ CHƠI KẾT THÚC---")