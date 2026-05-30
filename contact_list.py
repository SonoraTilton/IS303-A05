"""
Sonora Tilton

IS303 - A05

Contact List program- adds contacts, can search by name, can list by group, count total contacts

Inputs
- name
- number
- group (work, family, friends, ward)

processes
- class contact knows name, number, and group
- container class contact book has contacts
    - add contact using name, number, and group
    - search by name using name
    - list by group using group
    - count contacts (len)
- add new contacts while user says yes

outputs
- displays searched contact in f-string
- displays total count in f-string
- filtered group list


"""

class Contact:
    def __init__(self, name, number, group):
        self.name = name
        self.number = number
        self.group = group

    def __str__(self):
        return f"{self.name} | {self.number} | {self.group}"
    
class ContactBook:
    def __init__(self):
        self.contacts = []

    def __str__(self):
        if not self.contacts:
            return "No contacts have been entered."
        return "\n".join(str(contact) for contact in self.contacts)

    def add_contact(self, name, number, group):
        new_contact = Contact(name, number, group)
        self.contacts.append(new_contact)

    def search_by_name(self, name):
        for contact in self.contacts:
            if contact.name == name:
                return contact
        return "No contact found."
    
    def list_by_group(self, group):
        group_match = []
        for contact in self.contacts:
            if contact.group == group:
                group_match.append(contact)
        if not group_match:
            return "No contacts listed in that group."
        return group_match

    def count_contacts(self):
        number_contacts = len(self.contacts)
        return f"Total contacts: {number_contacts}"


add_new_contact = ContactBook()
add_contact = "yes"
while add_contact == "yes":
    name = input("What is the person's name? " ).title()
    number = input("What is the person's phone number? ").strip()
    group = input("How do you know this person? friend/family/work/church/other ").title()
    add_new_contact.add_contact(name, number, group)
    add_contact = input("Would you like to add another contact? ").lower().strip()

#search by name
search = input("Who are you searching for? ").title()
result = add_new_contact.search_by_name(search)
print(result)

group_request = input("What group would you like to find? ").title()
result = add_new_contact.list_by_group(group_request)
if isinstance(result, list):
    for contact in result:
        print(contact)
else:
    print(result)

total_contacts = add_new_contact.count_contacts()
print(total_contacts)