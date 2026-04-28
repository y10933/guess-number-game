import random

while True:

    answer = random.randint(1, 100)
    guess = 0
    count = 0

    print("\n🎮 猜數字遊戲（1～100）")

    while guess != answer:
        guess = int(input("請輸入你的猜測："))
        count += 1

        if guess > answer:
            print("📈 太大了！")
        elif guess < answer:
            print("📉 太小了！")
        else:
            print("🎉 猜對了！")
            print("總共猜了", count, "次")

    again = input("要再玩一次嗎？(y/n)：")

    if again.lower() != "y":
        print("👋 結束遊戲")
        break
