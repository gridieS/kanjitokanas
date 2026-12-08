import random
import time

# ------------------------- CONFIG -------------------------
kana_chart = {
    # Basic kana
    #    "a": ("あ", "ア"), "i": ("い", "イ"), "u": ("う", "ウ"), "e": ("え", "エ"), "o": ("お", "オ"),
    #    "ka": ("か", "カ"), "ki": ("き", "キ"), "ku": ("く", "ク"), "ke": ("け", "ケ"), "ko": ("こ", "コ"),
    #    "sa": ("さ", "サ"), "shi": ("し", "シ"), "su": ("す", "ス"), "se": ("せ", "セ"), "so": ("そ", "ソ"),
    #    "ta": ("た", "タ"), "chi": ("ち", "チ"), "tsu": ("つ", "ツ"), "te": ("て", "テ"), "to": ("と", "ト"),
    #    "na": ("な", "ナ"), "ni": ("に", "ニ"), "nu": ("ぬ", "ヌ"), "ne": ("ね", "ネ"), "no": ("の", "ノ"),
    #    "ha": ("は", "ハ"), "hi": ("ひ", "ヒ"), "fu": ("ふ", "フ"), "he": ("へ", "ヘ"), "ho": ("ほ", "ホ"),
    #    "ma": ("ま", "マ"), "mi": ("み", "ミ"), "mu": ("む", "ム"), "me": ("め", "メ"), "mo": ("も", "モ"),
    #    "ya": ("や", "ヤ"), "yu": ("ゆ", "ユ"), "yo": ("よ", "ヨ"),
    "ra": ("ら", "ラ"),
    "ri": ("り", "リ"),
    "ru": ("る", "ル"),
    "re": ("れ", "レ"),
    "ro": ("ろ", "ロ"),
    #    "wa": ("わ", "ワ"), "wo": ("を", "ヲ"), "n": ("ん", "ン"),
    # Dakuten
    #    "ga": ("が", "ガ"), "gi": ("ぎ", "ギ"), "gu": ("ぐ", "グ"), "ge": ("げ", "ゲ"), "go": ("ご", "ゴ"),
    #    "za": ("ざ", "ザ"), "ji": ("じ", "ジ"), "zu": ("ず", "ズ"), "ze": ("ぜ", "ゼ"), "zo": ("ぞ", "ゾ"),
    #    "da": ("だ", "ダ"), "dji": ("ぢ", "ヂ"), "dzu": ("づ", "ヅ"), "de": ("で", "デ"), "do": ("ど", "ド"),
    #    "ba": ("ば", "バ"), "bi": ("び", "ビ"), "bu": ("ぶ", "ブ"), "be": ("べ", "ベ"), "bo": ("ぼ", "ボ"),
    # Handakuten
    #    "pa": ("ぱ", "パ"), "pi": ("ぴ", "ピ"), "pu": ("ぷ", "プ"), "pe": ("ぺ", "ペ"), "po": ("ぽ", "ポ"),
}


# Choose mode: "hiragana", "katakana", or "both"
practice_mode = "hiragana"

# Word length settings
min_kana_in_word = 2
max_kana_in_word = 4

# Delay between questions
delay_between_questions = 0.8
# ------------------------- END CONFIG -------------------------


def get_answer(kana_pair):
    if practice_mode == "hiragana":
        return kana_pair[0]
    elif practice_mode == "katakana":
        return kana_pair[1]
    elif practice_mode == "both":
        return random.choice(kana_pair)
    else:
        raise ValueError(
            "Invalid practice_mode! Choose 'hiragana', 'katakana', or 'both'."
        )


# All romaji keys
all_romaji = list(kana_chart.keys())

score = 0
total = 0

print("Kana Practice Trainer")
print(f"Practice Mode: {practice_mode.capitalize()}")
print(f"Word length: {min_kana_in_word}-{max_kana_in_word} kana")
print("Type 'exit' anytime to stop.")
print("-" * 40)

accuracy: float = 0.00

while True:
    word_length = random.randint(min_kana_in_word, max_kana_in_word)
    romaji_sequence = random.choices(all_romaji, k=word_length)

    full_romaji = "".join(romaji_sequence)
    full_answer = "".join(get_answer(kana_chart[romaji]) for romaji in romaji_sequence)

    print(f"Romaji: {full_romaji}")
    user_input = input("(Write it down in your notebook, then press Enter) ")

    if user_input.strip().lower() == "exit":
        break

    print(f"Answer: {full_answer}")
    correct = input("Did you get it right? (y/n): ").strip().lower()

    if correct == "y":
        score += 1
    elif correct == "n":
        pass
    else:
        print("Invalid input, counting as incorrect.")

    total += 1
    accuracy = (score / total) * 100

    print(f"Score: {score}/{total} | Accuracy: {accuracy:.1f}%")

    if accuracy >= 80:
        print("You're doing great! Keep it up!")
    elif accuracy >= 60:
        print("Not bad! Focus a bit more.")
    else:
        print("Keep practicing! It'll click soon!")

    print("-" * 40)
    time.sleep(delay_between_questions)

# After exiting
print("\nSession Ended!")
print(f"Final Score: {score}/{total}")
print(f"Final Accuracy: {accuracy:.1f}%")
if accuracy >= 80:
    print("Excellent work today!")
elif accuracy >= 60:
    print("Good effort! Keep practicing.")
else:
    print("Don't give up! Improvement is coming.")
