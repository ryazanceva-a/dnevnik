import json
import os

DATA_FILE = "diary.json"

def load_entries():
    """Загружает записи из файла с миграцией старых данных"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            entries = json.load(f)
            # Миграция: преобразуем старые записи в новый формат
            for entry in entries:
                if "approved" in entry:
                    entry["completed"] = entry.pop("approved")
                if "completed" not in entry:
                    entry["completed"] = False
            return entries
    return []

def save_entries(entries):
    """Сохраняет записи в файл"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)

def list_entries(entries):
    """Показывает все записи"""
    if not entries:
        print("\nНет записей.")
        return
    print("\n" + "-"*70)
    for i, e in enumerate(entries, 1):
        status = "✅ Выполнена" if e.get("completed", False) else "❌ Не выполнена"
        print(f"{i}. {e['date']} | {e['task']} | {e['hours']} ч | {status}")
    print("-"*70)

def add_entry(entries):
    """Добавляет новую запись"""
    print("\n--- Добавление записи ---")
    date = input("Дата (ГГГГ-ММ-ДД): ").strip()
    task = input("Задача: ").strip()
    try:
        hours = float(input("Часы: "))
    except ValueError:
        print("Ошибка: часы должны быть числом")
        return
    if not date or not task:
        print("Ошибка: дата и задача не могут быть пустыми")
        return
    entries.append({
        "date": date,
        "task": task,
        "hours": hours,
        "completed": False
    })
    save_entries(entries)
    print("✅ Запись добавлена")

def edit_entry(entries):
    """Редактирует задачу или часы"""
    list_entries(entries)
    try:
        idx = int(input("Номер записи для редактирования: ")) - 1
        if idx < 0 or idx >= len(entries):
            print("Ошибка: неверный номер")
            return
        entries[idx]["task"] = input("Новая задача: ") or entries[idx]["task"]
        try:
            new_hours = input("Новые часы: ")
            if new_hours:
                entries[idx]["hours"] = float(new_hours)
        except ValueError:
            print("Часы не изменены (не число)")
        save_entries(entries)
        print("✅ Запись отредактирована")
    except ValueError:
        print("Ошибка: введите число")

def mark_completed(entries):
    """Отмечает задачу как выполненную / не выполненную"""
    list_entries(entries)
    try:
        idx = int(input("Номер записи для изменения статуса выполнения: ")) - 1
        if 0 <= idx < len(entries):
            entries[idx]["completed"] = not entries[idx].get("completed", False)
            save_entries(entries)
            new_status = "выполнена" if entries[idx]["completed"] else "не выполнена"
            print(f"✅ Статус задачи изменён на '{new_status}'")
        else:
            print("Ошибка: неверный номер")
    except ValueError:
        print("Ошибка: введите число")

def delete_entry(entries):
    """Удаляет запись"""
    list_entries(entries)
    try:
        idx = int(input("Номер записи для удаления: ")) - 1
        if 0 <= idx < len(entries):
            removed = entries.pop(idx)
            save_entries(entries)
            print(f"❌ Удалена запись: {removed['task']}")
        else:
            print("Ошибка: неверный номер")
    except ValueError:
        print("Ошибка: введите число")

def filter_by_date(entries):
    """Фильтрует записи по дате"""
    date = input("Введите дату (ГГГГ-ММ-ДД): ").strip()
    filtered = [e for e in entries if e["date"] == date]
    if not filtered:
        print("Нет записей за эту дату")
    else:
        print(f"\nЗаписи за {date}:")
        for i, e in enumerate(filtered, 1):
            status = "✅" if e.get("completed", False) else "❌"
            print(f"{i}. {e['task']} | {e['hours']} ч | {status}")

def main():
    """Главная функция программы"""
    entries = load_entries()
    while True:
        print("\n" + "="*60)
        print("ДНЕВНИК ПРОИЗВОДСТВЕННОЙ ПРАКТИКИ")
        print("="*60)
        print("1. Показать все записи")
        print("2. Добавить запись")
        print("3. Редактировать запись")
        print("4. Отметить выполнение задачи")
        print("5. Удалить запись")
        print("6. Фильтр по дате")
        print("7. Выйти")
        choice = input("Выберите действие (1-7): ").strip()
        
        if choice == "1":
            list_entries(entries)
        elif choice == "2":
            add_entry(entries)
        elif choice == "3":
            edit_entry(entries)
        elif choice == "4":
            mark_completed(entries)
        elif choice == "5":
            delete_entry(entries)
        elif choice == "6":
            filter_by_date(entries)
        elif choice == "7":
            print("До свидания! Все записи сохранены.")
            break
        else:
            print("Ошибка: выберите 1–7")

if __name__ == "__main__":
    main()
