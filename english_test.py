import random

# 定義單字庫 (單字: 翻譯)
word_bank = {
    "persistence": "堅持不懈",
    "innovation": "創新",
    "algorithm": "演算法",
    "efficiency": "效率",
    "collaboration": "協作"
}

def start_quiz():
    words = list(word_bank.keys())
    random.shuffle(words)  # 打亂題目順序
    
    score = 0
    print("--- 歡迎來到英文單字挑戰！ ---")
    print(f"總共有 {len(words)} 題，準備好了嗎？\n")

    for word in words:
        answer = input(f"請輸入 '{word}' 的中文意思: ")
        
        if answer == word_bank[word]:
            print("✅ 答對了！太棒了！")
            score += 1
        else:
            print(f"❌ 可惜答錯了。正確答案是: {word_bank[word]}")
        print("-" * 20)

    print(f"\n測驗結束！你的得分是: {score}/{len(words)}")

if __name__ == "__main__":
    start_quiz()