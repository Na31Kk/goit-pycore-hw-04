from parser import parse_input
import handlers

def main():
    contacts ={}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ").strip()
        command, *args = parse_input(user_input)

        if command == "hello":
            print("How can I help you?")

        elif command in ["exit", "close"]:
            print("Good bye!")
            break

        elif command == "add":
            print(handlers.add_contact(args, contacts))

        elif command == "change":
            print(handlers.change_contact(args, contacts))

        elif command == "phone":
            print(handlers.contact_info(args, contacts))

        elif command == "all":
            print(handlers.all_contacts(contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
        