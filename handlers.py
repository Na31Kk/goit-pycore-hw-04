def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact changed."
    else:
        return "Contact doesn't exist."


def contact_info(args, contacts):
    name = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return "Contact doesn't exist."

def all_contacts(contacts):
    if contacts:
        return "\n".join(
            f"{name}: {phone}" for name, phone in contacts.items()
        )
    return "Contacts doesn't exist."