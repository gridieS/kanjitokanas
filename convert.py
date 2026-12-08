from pykakasi import kakasi


def kanji_to_kana(text: str, to_katakana: bool = False) -> str:
    """
    Convert all Kanji (and any Japanese text) in `text` to pure kana,
    preserving spaces and newlines.

    Args:
      text         The input string (may contain Kanji, kana, Latin, etc.).
      to_katakana  If True, output Katakana; otherwise, Hiragana.

    Returns:
      A string where every Japanese character is in the chosen kana script,
      with all original whitespace/newlines intact.
    """
    kks = kakasi()
    # J → target Japanese script; K → Katakana; H → Hiragana
    if to_katakana:
        kks.setMode("J", "K")
        kks.setMode("H", "K")
    else:
        kks.setMode("J", "H")
        kks.setMode("K", "H")
        kks.setMode("H", "H")
    converter = kks.getConverter()

    result = converter.do(text)
    result += " ".join(item["hepburn"] for item in kks.convert(result))
    # pykakasi’s converter.do() handles the entire string,
    # and preserves spaces/newlines unchanged.
    return result


if __name__ == "__main__":
    with open("text.txt", "r") as textfile:
        input_text = textfile.read()
    # input_text = "今日はいい天気ですね。\n明日も晴れるかな？"
    print("Original:\n", input_text)
    print("\nHiragana:\n", kanji_to_kana(input_text))
