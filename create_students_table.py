"""
Скрипт для создания таблицы с учениками и их оценками.
"""

import pandas as pd
import random


def create_students_table(num_students: int = 10, num_subjects: int = 5) -> pd.DataFrame:
    """
    Создает таблицу с учениками и их оценками по предметам.

    Args:
        num_students: Количество учеников
        num_subjects: Количество предметов

    Returns:
        DataFrame с данными об учениках и оценках
    """
    # Список предметов
    subjects = ['Математика', 'Русский язык', 'Физика', 'Химия', 'История']
    
    # Генерируем имена учеников
    first_names = ['Иван', 'Мария', 'Александр', 'Анна', 'Дмитрий', 
                   'Елена', 'Сергей', 'Ольга', 'Андрей', 'Наталья']
    last_names = ['Иванов', 'Петров', 'Сидоров', 'Смирнов', 'Кузнецов',
                  'Попов', 'Васильев', 'Соколов', 'Михайлов', 'Новиков']
    
    # Создаем список данных для таблицы
    data = []
    
    for i in range(num_students):
        # Генерируем имя ученика
        student_name = f"{last_names[i]} {first_names[i]}"
        
        # Создаем словарь для строки данных
        row = {'Ученик': student_name}
        
        # Генерируем оценки по каждому предмету (от 2 до 5)
        for subject in subjects[:num_subjects]:
            grade = random.randint(2, 5)
            row[subject] = grade
        
        data.append(row)
    
    # Создаем DataFrame
    df = pd.DataFrame(data)
    
    return df


def main():
    """Основная функция для создания и сохранения таблицы."""
    # Создаем таблицу
    df = create_students_table(num_students=10, num_subjects=5)
    
    # Сохраняем в CSV
    df.to_csv('students_grades.csv', index=False, encoding='utf-8-sig')
    
    # Выводим таблицу на экран
    print("Таблица учеников с оценками:")
    print(df.to_string(index=False))
    print(f"\nТаблица сохранена в файл 'students_grades.csv'")


if __name__ == '__main__':
    main()

