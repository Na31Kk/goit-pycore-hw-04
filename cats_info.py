def get_cats_info(path):
    cats_info = []
    try:
        with open(path, "r", encoding = "UTF-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                else:
                    parts = line.split(",")
                    cat = {
                        "id" : parts[0],
                        "name" : parts[1],
                        "age" : parts[2]
                    }
                    cats_info.append(cat)
        return cats_info
    except FileNotFoundError:
        print("Файл не знайдено. Перевірте шлях і назву файлу.")
        return []
    except UnicodeDecodeError:
        print("Помилка кодування файлу.")
        return []
    except (ValueError, IndexError):
        print("Файл має некоректні дані.")
        return []

cats_info = get_cats_info("cats.txt")
print(cats_info)
