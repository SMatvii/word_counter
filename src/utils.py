import os
import re
from datetime import datetime

HISTORY_FILE = "../data/history.txt"

def clean_text(text):
    cleaned = re.sub(r'\s+', ' ', text.strip())
    return cleaned

def save_to_history(text, word_count):
    try:
        os.makedirs("../data", exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        short_text = text[:50] + "..." if len(text) > 50 else text
        
        with open(HISTORY_FILE, 'a', encoding='utf-8') as file:
            file.write(f"{timestamp} | Слів: {word_count} | Текст: {short_text}\n")
    except Exception as e:
        print(f"⚠️ Не вдалося зберегти в історію: {e}")

def display_statistics():
    try:
        if not os.path.exists(HISTORY_FILE):
            print("📊 Історія порожня. Спочатку проаналізуйте якийсь текст!")
            return
        
        with open(HISTORY_FILE, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        
        if not lines:
            print("📊 Історія порожня.")
            return
        
        print("\n📊 СТАТИСТИКА ВИКОРИСТАННЯ")
        print("=" * 40)
        
        total_analyses = len(lines)
        word_counts = []
        
        print(f"🔢 Загальна кількість аналізів: {total_analyses}")
        print("\n📝 Остання історія:")
        
        recent_lines = lines[-5:] if len(lines) >= 5 else lines
        
        for line in recent_lines:
            parts = line.strip().split(" | ")
            if len(parts) >= 3:
                timestamp = parts[0]
                word_info = parts[1]
                text_info = parts[2]
                
                word_count = int(word_info.split(": ")[1])
                word_counts.append(word_count)
                
                print(f"   {timestamp} - {word_info} - {text_info}")
        
        if word_counts:
            avg_words = sum(word_counts) / len(word_counts)
            max_words = max(word_counts)
            min_words = min(word_counts)
            
            print(f"\n📈 Статистика слів:")
            print(f"   Середня кількість: {avg_words:.1f}")
            print(f"   Максимум: {max_words}")
            print(f"   Мінімум: {min_words}")
    
    except Exception as e:
        print(f"❌ Помилка при читанні статистики: {e}")

def count_words_in_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
            cleaned_content = clean_text(content)
            words = cleaned_content.split()
            return len(words)
    except Exception:
        return -1

