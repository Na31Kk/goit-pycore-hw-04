def calculate_salary_stats(file_path):
    person = 0
    total_salary = 0
    average_salary = 0
    try:
        with open(file_path, "r", encoding = "UTF-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                else: 
                    user_data = line.split(",")
                    total_salary += float(user_data[1])
                    person += 1
            if person >= 1:
                average_salary = total_salary / person
            else:
                print("Файл пустий.")
    except FileNotFoundError:
        print("Файл не знайдено. Перевірте шлях і назву файлу.")
    except UnicodeDecodeError:
        print("Помилка кодування файлу.")
    except (ValueError, IndexError):
        total_salary = 0
        print("Файл має некоректні дані.")
    return total_salary, average_salary


total, average = calculate_salary_stats("salaries.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")

