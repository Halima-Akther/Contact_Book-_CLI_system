import json
import os

CONTACT_FILE = "contacts.json"


def load_contacts():
    if os.path.exists(CONTACT_FILE):
        try:
            with open(CONTACT_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []


def save_contacts(contacts):
    with open(CONTACT_FILE, "w") as file:
        json.dump(contacts, file, indent=4)
