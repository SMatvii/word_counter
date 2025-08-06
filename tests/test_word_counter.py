import sys
import os
sys.path.append('../src')

from word_counter import count_words, count_characters
from utils import clean_text

def test_count_words():
    print("🧪 Тестування функції count_words...")
    
    text1 = "Привіт як справи"
    result1 = count_words(text1)
    expected1 = 3
    assert result1 == expected1, f"Тест 1 провалений: очікувалося {expected1}, отримано {result1}"
    print(f"✅ Тест 1 пройдено: '{text1}' = {result1} слів")
    
    text2 = ""
    result2 = count_words(text2)
    expected2 = 0
    assert result2 == expected2, f"Тест 2 провалений: очікувалося {expected2}, отримано {result2}"
    print(f"✅ Тест 2 пройдено: порожній текст = {result2} слів")
    
    text3 = "  Один   два    три  "
    result3 = count_words(text3)
    expected3 = 3
    assert result3 == expected3, f"Тест 3 провалений: очікувалося {expected3}, отримано {result3}"
    print(f"✅ Тест 3 пройдено: текст з пробілами = {result3} слів")
    
    text4 = "Це довге речення з багатьма словами для тестування функції підрахунку"
    result4 = count_words(text4)
    expected4 = 10
    assert result4 == expected4, f"Тест 4 провалений: очікувалося {expected4}, отримано {result4}"
    print(f"✅ Тест 4 пройдено: довге речення = {result4} слів")

def test_count_characters():
    print("\n🧪 Тестування функції count_characters...")
    
    text = "Привіт світ"
    total, no_spaces = count_characters(text)
    expected_total = 11
    expected_no_spaces = 10
    
    assert total == expected_total, f"Провал: очікувалося {expected_total}, отримано {total}"
    assert no_spaces == expected_no_spaces, f"Провал: очікувалося {expected_no_spaces}, отримано {no_spaces}"
    
    print(f"✅ Тест символів пройдено: '{text}' = {total} символів ({no_spaces} без пробілів)")

def test_clean_text():
    print("\n🧪 Тестування функції clean_text...")
    
    dirty_text = "  Це    текст   з   багатьма    пробілами  "
    clean = clean_text(dirty_text)
    expected = "Це текст з багатьма пробілами"
    
    assert clean == expected, f"Провал: очікувалося '{expected}', отримано '{clean}'"
    print(f"✅ Тест очистки пройдено: '{dirty_text}' -> '{clean}'")

def run_all_tests():
    print("🚀 ЗАПУСК ТЕСТІВ ЛІЧИЛЬНИКА СЛІВ")
    print("=" * 50)
    
    try:
        test_count_words()
        test_count_characters()
        test_clean_text()
        
        print("\n🎉 ВСІ ТЕСТИ ПРОЙДЕНІ УСПІШНО!")
        print("=" * 50)
    except AssertionError as e:
        print(f"\n❌ ТЕСТ ПРОВАЛЕНИЙ: {e}")
        print("=" * 50)
    except Exception as e:
        print(f"\n⚠️ ПОМИЛКА ТЕСТУВАННЯ: {e}")
        print("=" * 50)

if __name__ == "__main__":
    run_all_tests()


