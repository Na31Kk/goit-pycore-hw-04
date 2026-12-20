from parser import parse_input
from handlers import add_contact, change_contact, contact_info

def main():
    contacts ={}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ").strip().lower()
        command, *args = parse_input(user_input)

        if command == "hello":
            print("How can I help you?")

        elif command in ["exit", "close"]:
            print("Good bye!")
            break

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(contact_info(args, contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
        