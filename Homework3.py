# The purpose of this assignment is to demonstrate mastery of dictionaries, requests, and adaptation

import requests

response = requests.get(
    'https://raw.githubusercontent.com/priscian/nlp/master/OpenNLP/models/coref/acronyms.txt'
)
text_lines = response.text.splitlines()
acronyms = {}

for line in text_lines:
    parts = line.split("\t", 1)
    if len(parts) == 2:
        acro = parts[0].strip()
        meaning = parts[1].strip()
        if acro in acronyms:
            acronyms[acro] += ", " + meaning
        else:
            acronyms[acro] = meaning

print("Hi there! I can look up acronyms for you! ({} loaded)".format(len(acronyms)))

while True:
    u_acro = input("Enter an acronym (or type 'quit' to exit): ").strip()
    if u_acro.lower() == 'quit':
        print("Goodbye.")
        break

    if u_acro in acronyms:
        print("{} is short for {}".format(u_acro, acronyms[u_acro]))
    else:
        print("Acronym {} was not found in the list".format(u_acro))
        add_choice = input("Would you like to add '{}' to the dictionary? (y/n): ".format(u_acro)).strip().lower()
        if add_choice == 'y':
            new_meaning = input("Enter the meaning for '{}': ".format(u_acro)).strip()
            if new_meaning:
                acronyms[u_acro] = new_meaning
                print("Added '{}' -> '{}'.".format(u_acro, new_meaning))
