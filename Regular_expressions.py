import re
from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
# pprint(contacts_list)
# pprint(contacts_list[0])
# pprint(contacts_list[0][0])

# first_row = []
# for contact in contacts_list:
#   first_row.append(contact)
# print(first_row)

# first_row = []
# for contact in contacts_list:
#   first_row.append(contact[0:3])
# print(first_row)

# abbreviation = []
# for a in first_row:
#   abbreviation.append(" ".join(a))
# print(abbreviation)

abbreviation = []
for a in contacts_list:
    #abbreviation.append(" ".join(a).strip())
    abbreviation.append(" ".join(a))
print(abbreviation)

lastname = []
firstname = []
surname = []
organization = []
position = []
phone = []
email = []
for full_name in abbreviation:
    # Split each full name into individual parts
    name_parts = full_name.split(' ')
    if len(name_parts) >= 1:
        lastname.append(name_parts[0])
    if len(name_parts) >= 2:
        firstname.append(name_parts[1])
    if len(name_parts) >= 3:
        surname.append(name_parts[2])
    if len(name_parts) >= 4:
        organization.append(name_parts[3])
    if len(name_parts) >= 5:
        position.append(name_parts[4])
    if len(name_parts) >= 6:
        phone.append(name_parts[5])
    if len(name_parts) >= 7:
        email.append(name_parts[6])

    # improved_abbreviation = []
# for item in abbreviation:
#   improved_abbreviation.append(item.strip(' '))
# print(improved_abbreviation)

# lastname = []
# firstname = []
# surname = []
# for full_name in improved_abbreviation:
#   # Split each full name into individual parts
#   name_parts = full_name.split(' ')
#   if len(name_parts) >= 1:
#     lastname.append(name_parts[0])
#   if len(name_parts) >= 2:
#     firstname.append(name_parts[1])
#   if len(name_parts) >= 3:
#     surname.append(name_parts[2])

print(lastname)
print(firstname)
print(surname)

print(organization)
print(position)
print(phone)
print(email)

pattern = re.compile(r'(\+7|8)\s*\(*(\d{3})\)*\s*\-*(\d{3})\-*(\d{2})\-*(\d{2})(\s*\(*(доб\.)*\s*(\d+)\)*)*')
substr_pattern = r'+7(\2)\3-\4-\5 \6'
standardized_contacts = []
standardized_phones_list = []  # Collect all standardized phones
for contact in contacts_list:
    standardized_contact = contact.copy()  # Make a copy to avoid modifying original
    if len(contact) > 5 and contact[5]:  # Check if phone column exists and has content
        # Apply regex substitution to the phone number
        standardized_phone = pattern.sub(substr_pattern, contact[5])
        standardized_contact[5] = standardized_phone
        standardized_phones_list.append(standardized_phone)
        # print(standardized_contact[5])
        pprint(standardized_phone)
    standardized_contacts.append(standardized_contact)

print(standardized_phones_list)

from collections import OrderedDict


def remove_duplicates(standardized_contacts: list) -> list:
    k = 0
    while k < len(standardized_contacts) - 1:
        for list1, list2 in zip(standardized_contacts[k], standardized_contacts[k + 1]):
            if list1[0] == list2[0] and list1[1] == list2[1]:
                new_list = list(OrderedDict.fromkeys(standardized_contacts[k] + standardized_contacts[k + 1]))
                standardized_contacts.remove(standardized_contacts[k + 1])
                standardized_contacts.remove(standardized_contacts[k])
                standardized_contacts.append(new_list)
            break
        k += 1
    return standardized_contacts

unique_data_list = remove_duplicates(standardized_contacts)
print(unique_data_list)

# # TODO 2: сохраните получившиеся данные в другой файл
# # код для записи файла в формате CSV
# with open("phonebook.csv", "w", encoding="utf-8") as f:
#     datawriter = csv.writer(f, delimiter=',')
#     # Вместо contacts_list подставьте свой список
#     # Create rows by combining lastname, firstname, surname for each person
#     rows = []
#     max_length = max(len(lastname), len(firstname), len(surname), len(standardized_phones_list))
#
#     for i in range(max_length):
#         row = []
#         # Add lastname if available
#         if i < len(lastname):
#             row.append(lastname[i])
#         else:
#             row.append('')
#
#         # Add firstname if available
#         if i < len(firstname):
#             row.append(firstname[i])
#         else:
#             row.append('')
#
#         # Add surname if available
#         if i < len(surname):
#             row.append(surname[i])
#         else:
#             row.append('')
#
#         # Add phone if available
#         if i < len(standardized_phones_list):
#             row.append(standardized_phones_list[i])
#         else:
#             row.append('')
#
#         rows.append(row)
#
#     # Write all rows to CSV
#     datawriter.writerows(rows)

# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  # Вместо contacts_list подставьте свой список
  datawriter.writerows(unique_data_list)

