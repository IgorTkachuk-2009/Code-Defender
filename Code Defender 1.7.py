# Защитник Кода - Полная версия с СЕМЬЮ уровнями
import random
import time
 
# Глобальные переменные
player_name = ""
score = 0
current_level = 0
 
def print_slow(text, delay=0.03):
    """Функция для печати текста с эффектом печатающей машинки"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()
 
def level_door():
    """Первый уровень: Дверь-шлюз"""
    global score  # ДОЛЖНО БЫТЬ ПЕРВОЙ СТРОЧКОЙ!
    print_slow("\n" + "="*50)
    print_slow("УРОВЕНЬ 1: ДВЕРЬ-ШЛЮЗ")
    print_slow("="*50)
    print_slow(f"\n{player_name}, вы подходите к главному шлюзу.")
    print_slow("Система безопасности требует ввести 4-значный цифровой код.")
    print_slow("Но датчики повреждены — показывают только диапазон от 1 до 15.")
    print_slow("У вас есть 4 попытки, чтобы подобрать код и проникнуть в систему.\n")
    
    secret = random.randint(1, 15)
    attempts = 4
    
    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"⟹  Попытка {attempt}/{attempts}. Введите число: "))
        except ValueError:
            print_slow("❌ Ошибка! Нужно ввести ЦИФРУ.")
            continue
            
        if guess < 1 or guess > 15:
            print_slow("⚠  Число должно быть от 1 до 15!")
        elif guess < secret:
            print_slow("📈 Код больше!")
        elif guess > secret:
            print_slow("📉 Код меньше!")
        else:
            print_slow(f"\n✅ Верно, {player_name}! Код {secret} принят.")
            print_slow("⚡ Шлюз с громким гулом открывается перед вами.")
            print_slow("Вы проникаете в центральный серверный зал.")
            score += 100
            return True
    
    print_slow(f"\n💥 Доступ запрещён! Сработала сигнализация.")
    print_slow(f"Правильный код был: {secret}.")
    print_slow("Придется начинать сначала...")
    return False
 
def level_maze():
    """Второй уровень: Лабиринт данных"""
    global score
    print_slow("\n" + "="*50)
    print_slow("УРОВЕНЬ 2: ЛАБИРИНТ ДАННЫХ")
    print_slow("="*50)
    print_slow(f"\n{player_name}, вы в серверном зале.")
    print_slow("Данные текут по световым туннелям, образуя сложный лабиринт.")
    print_slow("Нужно выбрать правильный путь, чтобы добраться до ядра системы.\n")
    
    correct_path = 2
    choices = {
        1: "Пойти по красному туннелю (пахнет перегревом)",
        2: "Пойти по синему туннелю (слышен ровный гул)",
        3: "Пойти по зелёному туннелю (мерцает аварийными сигналами)"
    }
    
    print_slow("Перед вами три световых туннеля:")
    for key, value in choices.items():
        print_slow(f"{key}. {value}")
    
    attempts = 2
    for attempt in range(1, attempts + 1):
        try:
            choice = int(input(f"\n⟹  Выбор (1-3), попытка {attempt}/{attempts}: "))
        except ValueError:
            print_slow("❌ Нужно выбрать цифру 1, 2 или 3!")
            continue
            
        if choice not in [1, 2, 3]:
            print_slow("❌ Только 1, 2 или 3!")
        elif choice == correct_path:
            print_slow("\n✅ Правильно! Синий туннель ведет прямо к ядру.")
            print_slow("🌀 Вы успешно миновали ловушки ложных данных.")
            print_slow("Перед вами открывается доступ к центральному процессору.")
            score += 150
            return True
        else:
            print_slow("❌ Неверный путь! Вы попали в петлю данных.")
            if attempt < attempts:
                print_slow("Вас возвращает к началу выбора...")
    
    print_slow(f"\n💥 Вы заблудились в лабиринте навсегда.")
    print_slow("Система распознала чужеронное присутствие...")
    return False
 
def level_cipher():
    """Третий уровень: Шифр Цезаря"""
    global score
    print_slow("\n" + "="*50)
    print_slow("УРОВЕНЬ 3: ШИФР ЦЕЗАРЯ")
    print_slow("="*50)
    print_slow(f"\n{player_name}, вы нашли зашифрованное сообщение от предыдущего защитника.")
    print_slow("Оно может содержать код отключения вируса.")
    print_slow("Сообщение закодировано шифром Цезаря со сдвигом на 3 буквы вперед.\n")
    
    encrypted_word = "ФГУГЦТЕ"
    decoded_word = "САРАТОВ"
    
    print_slow(f"Зашифрованное слово: {encrypted_word}")
    print_slow("Подсказка: А=Г, Б=Д, В=Е... (сдвиг +3)")
    print_slow("Введите расшифрованное слово (кириллицей, заглавными буквами):")
    
    attempts = 3
    for attempt in range(1, attempts + 1):
        answer = input(f"\n⟹  Ваш ответ, попытка {attempt}/{attempts}: ").strip().upper()
        
        if answer == decoded_word:
            print_slow("\n✅ Блестяще! Вы расшифровали сообщение.")
            print_slow(f"📜 Текст: '{decoded_word}'. Это место рождения создателя системы.")
            print_slow("🔓 Вы получаете доступ к архивам безопасности.")
            score += 175
            return True
        else:
            print_slow("❌ Неверно!")
            if attempt == 1:
                print_slow("💡 Подсказка: первая буква 'Ф' расшифровывается как 'С'")
            elif attempt == 2:
                print_slow("💡 Подсказка: это город на Волге")
    
    print_slow(f"\n💥 Время вышло! Правильный ответ: {decoded_word}")
    print_slow("Архивы остаются заблокированными...")
    return False
 
def level_memory():
    """Четвертый уровень: Испытание памяти"""
    global score
    print_slow("\n" + "="*50)
    print_slow("УРОВЕНЬ 4: ИСПЫТАНИЕ ПАМЯТИ")
    print_slow("="*50)
    print_slow(f"\n{player_name}, вы достигли модуля оперативной памяти.")
    print_slow("Вирус перегружает кэш-память ложными данными.")
    print_slow("Запомните последовательность цифр, которая появится на экране.\n")
    
    time.sleep(2)
    
    sequence_length = 6
    sequence = [str(random.randint(0, 9)) for _ in range(sequence_length)]
    sequence_str = " ".join(sequence)
    
    print_slow("🌀 ЗАПОМНИТЕ ПОСЛЕДОВАТЕЛЬНОСТЬ:")
    print_slow(f"          {sequence_str}")
    
    for i in range(5, 0, -1):
        print_slow(f"⏳ {i}...")
        time.sleep(1)
    
    print("\n" * 30)
    print_slow("🌀 ВРЕМЯ ВВОДИТЬ! Введите цифры через пробел.")
    
    try:
        user_input = input(f"⟹  Ваш ответ ({sequence_length} цифр через пробел): ").strip()
        user_sequence = user_input.split()
        
        if user_sequence == sequence:
            print_slow("\n✅ Идеальная память! Вы очистили кэш-память.")
            print_slow("⚡ Система начинает работать стабильнее.")
            score += 200
            return True
        else:
            print_slow(f"\n❌ Ошибка! Ваш ответ: {' '.join(user_sequence)}")
            print_slow(f"🌀 Правильная последовательность: {sequence_str}")
            
    except:
        print_slow("\n❌ Ошибка формата ввода!")
    
    print_slow("\n💥 Память перегружена ложными данными...")
    return False
 
def level_logic():
    """Пятый уровень: Логическая головоломка"""
    global score
    print_slow("\n" + "="*50)
    print_slow("УРОВЕНЬ 5: ЛОГИЧЕСКАЯ ГОЛОВОЛОМКА")
    print_slow("="*50)
    print_slow(f"\n{player_name}, вы обнаружили блок логики вируса.")
    print_slow("Чтобы обойти защиту, решите три логические задачи.\n")
    print_slow("У вас 60 секунд на все три задачи!")
    
    questions = [
        {
            "question": "1. Что тяжелее: 1 кг железа или 1 кг пуха?",
            "options": ["1) Железа", "2) Пуха", "3) Одинаково"],
            "answer": 3,
            "hint": "Вес измеряется в килограммах..."
        },
        {
            "question": "2. У Маши 3 яблока, у Пети 5 яблок. Сколько яблок у них вместе?",
            "options": ["1) 7", "2) 8", "3) 9", "4) 15"],
            "answer": 2,
            "hint": "Простое сложение..."
        },
        {
            "question": "3. Что идет, не двигаясь с места?",
            "options": ["1) Поезд", "2) Время", "3) Река", "4) Автомобиль"],
            "answer": 2,
            "hint": "Это абстрактное понятие..."
        }
    ]
    
    start_time = time.time()
    correct_answers = 0
    
    for i, q in enumerate(questions):
        print_slow(f"\n{q['question']}")
        for opt in q['options']:
            print_slow(f"   {opt}")
        
        try:
            answer = int(input(f"⟹  Ваш ответ (1-{len(q['options'])}): "))
        except:
            print_slow("❌ Нужно ввести цифру!")
            continue
            
        if answer == q['answer']:
            print_slow("✅ Верно!")
            correct_answers += 1
        else:
            print_slow(f"❌ Неверно. {q['hint']}")
        
        elapsed = time.time() - start_time
        if elapsed > 60:
            print_slow(f"\n⏰ Время вышло! Прошло {int(elapsed)} секунд.")
            break
    
    if correct_answers >= 2:
        print_slow(f"\n✅ Отлично! Вы решили {correct_answers} из 3 задач.")
        print_slow("🔓 Логический блок деактивирован.")
        score += 225
        return True
    else:
        print_slow(f"\n💥 Слишком много ошибок! Только {correct_answers} правильных ответов.")
        return False
 
def level_hacking():
    """Шестой уровень: Хакерская атака"""
    global score
    print_slow("\n" + "="*50)
    print_slow("УРОВЕНЬ 6: ХАКЕРСКАЯ АТАКА")
    print_slow("="*50)
    print_slow(f"\n{player_name}, вирус начал контратаку!")
    print_slow("Он генерирует защитные коды, которые нужно быстро обезвредить.")
    print_slow("У вас есть 5 попыток взломать 5-значный код.\n")
    print_slow("После каждой попытки система покажет, сколько цифр на правильном месте.")
    
    code = random.sample(range(0, 10), 5)
    code_str = ''.join(map(str, code))
    
    attempts = 5
    print_slow(f"🔢 Введите 5-значный код (цифры от 0 до 9, без повторений)")
    
    for attempt in range(1, attempts + 1):
        while True:
            guess = input(f"\n⟹  Попытка {attempt}/{attempts}. Ваш код: ").strip()
            
            if len(guess) != 5 or not guess.isdigit():
                print_slow("❌ Нужно ровно 5 цифр!")
                continue
            
            if len(set(guess)) != 5:
                print_slow("❌ Цифры не должны повторяться!")
                continue
                
            break
        
        correct_place = 0
        correct_digit = 0
        
        for i in range(5):
            if guess[i] == code_str[i]:
                correct_place += 1
            elif guess[i] in code_str:
                correct_digit += 1
        
        print_slow(f"   📊 На своих местах: {correct_place}, не на своих: {correct_digit}")
        
        if correct_place == 5:
            print_slow(f"\n✅ Взлом завершен! Код {code_str} обезврежен.")
            print_slow("⚡ Защитные системы вируса отключены.")
            score += 250
            return True
    
    print_slow(f"\n💥 Вирус заблокировал все попытки доступа.")
    print_slow(f"Правильный код был: {code_str}")
    return False
 
def level_virus():
    """Седьмой уровень: Вирус-репликатор"""
    global score
    print_slow("\n" + "="*50)
    print_slow("УРОВЕНЬ 7: ФИНАЛЬНАЯ БИТВА С ВИРУСОМ")
    print_slow("="*50)
    print_slow(f"\n{player_name}, вы достигли ядра системы!")
    print_slow("Перед вами — сам вирус 'Нуль-Кракер'.")
    print_slow("Он непрерывно клонирует себя, создавая строки кода.")
    print_slow("Ваша задача — найти паттерн и обезвредить репликацию.\n")
    
    pattern = "1010"
    virus_string = pattern * 3 + "?"
    
    print_slow(f"Вирус сгенерировал строку: {virus_string}")
    print_slow("Какой символ должен быть на месте '?' чтобы продолжить последовательность?")
    print_slow("Подсказка: паттерн состоит из четырёх символов.")
    
    print_slow("\n🌀 Анализ паттерна...")
    time.sleep(2)
    print_slow("💡 Подсказка 1: Посмотрите на первые 4 символа")
    time.sleep(2)
    print_slow("💡 Подсказка 2: Строка повторяется каждые 4 символа")
    time.sleep(2)
    print_slow("💡 Подсказка 3: Последний символ паттерна = первому символу следующего")
    
    attempts = 3
    for attempt in range(1, attempts + 1):
        answer = input(f"\n⟹  Ваш ответ (1 символ), попытка {attempt}/{attempts}: ").strip()
        
        if answer == "1":
            print_slow("\n" + "⚡" * 30)
            print_slow("✅ БИНГО! Вы нашли паттерн: '1010'.")
            print_slow("⚡ Вы вводите стоп-код, и вирус начинает самоуничтожаться.")
            print_slow("💾 Система постепенно возвращается под контроль.")
            score += 300
            return True
        else:
            print_slow("❌ Неверно! Вирус успел создать ещё одну копию.")
            if attempt < attempts:
                remaining = attempts - attempt
                print_slow(f"⚠  Осталось попыток: {remaining}")
    
    print_slow(f"\n💥 Вирус вышел из-под контроля!")
    print_slow("Он захватил все системы. Миссия провалена...")
    return False
 
def main():
    global player_name, score, current_level
     # =========== ТЕРМИНАЛЬНАЯ ЗАСТАВКА ===========
    print("\n" * 3)
    print(" " * 15 + "▛▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▜")
    print(" " * 15 + "▌                                          ▐")
    print(" " * 15 + "▌         ЗАЩИТНИК КОДА                   ▐")
    print(" " * 15 + "▌         Терминальная версия            ▐")
    print(" " * 15 + "▌                                          ▐")
    print(" " * 15 + "▙▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▟")
    
    time.sleep(1)
    
    # Загрузка системы
    print("\n" + " " * 20 + "Инициализация системы...")
    for i in range(1, 6):
        time.sleep(0.3)
        bar = "[" + "█" * i + " " * (5-i) + "]"
        print(f" " * 20 + f"Модуль {i}: {bar}")
    
    time.sleep(0.5)
    print("\n" + " " * 20 + "✓ СИСТЕМА ГОТОВА")
    time.sleep(1)
    
    # Очистка экрана (просто много пустых строк)
    print("\n" * 50)
    # =========== КОНЕЦ ЗАСТАВКИ ===========
    
    # Дальше идёт твоя обычная игра
    print("="*60)
    print("              ЗАЩИТНИК КОДА - РАСШИРЕННАЯ ВЕРСИЯ")
    print("="*60)
    print_slow("\nГод 2147. Искусственный интеллект 'Нуль-Кракер' вышел из-под контроля.")
    print_slow("Он угрожает уничтожить все цифровые инфраструктуры Земли.")
    print_slow("Вы — последний специалист по кибербезопасности.\n")
    time.sleep(1)
    
    player_name = input("⟹  Ваше кодовое имя, агент: ").strip()
    if not player_name:
        player_name = "Агент 007"
    
    print_slow(f"\nДобро пожаловать, {player_name}!")
    print_slow("Ваша миссия — пройти 7 испытаний и остановить вирус.")
    
    levels = [level_door, level_maze, level_cipher, level_memory, 
              level_logic, level_hacking, level_virus]
    level_names = [
        "Дверь-Шлюз", 
        "Лабиринт Данных", 
        "Шифр Цезаря", 
        "Испытание Памяти",
        "Логическая Головоломка",
        "Хакерская Атака",
        "Финальная Битва с Вирусом"
    ]
    
    current_level = 0
    while current_level < len(levels):
        print_slow("\n" + "🔷" * 30)
        print_slow(f"          УРОВЕНЬ {current_level + 1} из {len(levels)}")
        print_slow(f"          {level_names[current_level]}")
        print_slow("🔷" * 30)
        
        choice = input("1. Начать уровень\n2. Посмотреть счёт\n3. Сдаться\n⟹  Выбор: ").strip()
        
        if choice == "1":
            print_slow(f"\n⏳ Подготовка к уровню...")
            time.sleep(2)
            
            if levels[current_level]():
                print_slow(f"\n🎉 УРОВЕНЬ '{level_names[current_level]}' ПРОЙДЕН!")
                print_slow(f"Ваш текущий счёт: {score} очков")
                current_level += 1
                if current_level < len(levels):
                    print_slow("\n📊 ПРОГРЕСС: " + "█" * current_level + "░" * (len(levels) - current_level))
                    print_slow(f"   Пройдено: {current_level}/{len(levels)} уровней")
                    print_slow("\nПереход к следующему уровню через 5 секунд...")
                    time.sleep(5)
            else:
                retry = input(f"\n⟹  Попробовать уровень '{level_names[current_level]}' снова? (да/нет): ").lower()
                if retry not in ['да', 'yes', 'y', 'д']:
                    break
        elif choice == "2":
            print_slow(f"\n📊 ВАШ ПРОГРЕСС:")
            print_slow(f"   Счёт: {score} очков")
            print_slow(f"   Пройдено: {current_level} из {len(levels)} уровней")
            print_slow(f"   Следующий: {level_names[current_level] if current_level < len(levels) else 'Завершено!'}")
        elif choice == "3":
            confirm = input("Вы уверены, что хотите сдаться? (да/нет): ").lower()
            if confirm in ['да', 'yes', 'y', 'д']:
                print_slow("\nВы отступаете... Вирус побеждает.")
                break
        else:
            print_slow("❌ Неверная команда.")
    
    print_slow("\n" + "✨" * 40)
    if current_level == len(levels):
        print_slow("                     ПОБЕДА!")
        print_slow(f"{player_name}, вы обезвредили вирус 'Нуль-Кракер'!")
        print_slow(f"Итоговый счёт: {score} очков")
        
        if score >= 1200:
            rating = "⭐⭐⭐⭐⭐ ГЕНИЙ КИБЕРБЕЗОПАСНОСТИ ⭐⭐⭐⭐⭐"
        elif score >= 1000:
            rating = "⭐⭐⭐⭐ ОТЛИЧНЫЙ СПЕЦИАЛИСТ ⭐⭐⭐⭐"
        elif score >= 800:
            rating = "⭐⭐⭐ ХОРОШИЙ ЗАЩИТНИК ⭐⭐⭐"
        else:
            rating = "⭐⭐ НАЧИНАЮЩИЙ АГЕНТ ⭐⭐"
            
        print_slow(f"Ваш рейтинг: {rating}")
    else:
        print_slow("                     МИССИЯ ПРОВАЛЕНА")
        print_slow(f"Вы прошли {current_level} из {len(levels)} уровней.")
        print_slow(f"Итоговый счёт: {score} очков")
    print_slow("✨" * 40)
    
    replay = input("\n⟹  Хотите сыграть ещё раз? (да/нет): ").lower()
    if replay in ['да', 'yes', 'y', 'д']:
        print_slow("\n🌀 Перезапуск системы...")
        time.sleep(2)
        score = 0
        current_level = 0
        main()
 
if __name__ == "__main__":
    main()
