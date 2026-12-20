from pathlib  import Path
from colorama import Fore, init
import sys

init(autoreset=True)

def directories_map(path: Path, prefix = ""):
    if path.exists():
        if path.is_dir():
            try:
                entries = list(path.iterdir())
            except PermissionError:
                print(f"{prefix}{Fore.RED}[немає доступу]")
                return
            for element in entries:
                if element.is_dir():
                    print(f"{prefix}{Fore.BLUE}{element.name}/")
                    directories_map(element, prefix = prefix + "  ")
                else:
                    print(f"{prefix}{Fore.GREEN}{element.name}")
        else:
            print(f"{Fore.RED}Вказаний аргумент не є директорією")
    else:
        print(f"{Fore.RED}Шлях не існує")


if __name__ == "__main__":
    if len(sys.argv) >= 2:
        directories_map(Path(sys.argv[1]))
    else:
        print("Аргументів не знайдено")