from utils import clean_text, save_to_history, display_statistics

def count_words(text):
    if not text.strip():
        return 0
    
    cleaned_text = clean_text(text)
    words = cleaned_text.split()
    return len(words)

def count_characters(text):
    total_chars = len(text)
    chars_no_spaces = len(text.replace(' ', ''))
    return total_chars, chars_no_spaces

def main():
    print("=" * 50)
    print("📝 ЛІЧИЛЬНИК СЛІВ")
    print("=" * 50)
    
    while True:
        print("\nОберіть опцію:")
        print("1. Підрахувати слова в реченні")
        print("2. Підрахувати слова з файлу")
        print("3. Показати статистику")
        print("4. Вийти")
        
        choice = input("\nВаш вибір (1-4): ").strip()
        
        if choice == "1":
            text = input("\nВведіть речення: ")
            
            if text.strip():
                word_count = count_words(text)
                total_chars, chars_no_spaces = count_characters(text)
                
                print(f"\n📊 Результати аналізу:")
                print(f"   Кількість слів: {word_count}")
                print(f"   Кількість символів (всього): {total_chars}")
                print(f"   Кількість символів (без пробілів): {chars_no_spaces}")
                
                save_to_history(text, word_count)
            else:
                print("❌ Введіть непустий текст!")
        
        elif choice == "2":
            filename = input("Введіть назву файлу (або залиште порожнім для sample_texts.txt): ")
            if not filename:
                filename = "../data/sample_texts.txt"
            
            try:
                with open(filename, 'r', encoding='utf-8') as file:
                    content = file.read()
                    word_count = count_words(content)
                    total_chars, chars_no_spaces = count_characters(content)
                    
                    print(f"\n📊 Результати аналізу файлу '{filename}':")
                    print(f"   Кількість слів: {word_count}")
                    print(f"   Кількість символів (всього): {total_chars}")
                    print(f"   Кількість символів (без пробілів): {chars_no_spaces}")
                    
                    save_to_history(f"Файл: {filename}", word_count)
            except FileNotFoundError:
                print(f"❌ Файл '{filename}' не знайдено!")
            except Exception as e:
                print(f"❌ Помилка при читанні файлу: {e}")
        
        elif choice == "3":
            display_statistics()
        
        elif choice == "4":
            print("\n👋 До побачення!")
            break
        
        else:
            print("❌ Неправильний вибір! Спробуйте ще раз.")

if __name__ == "__main__":
    main()

