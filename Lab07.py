# Lab 07: Multi-Subject Flashcard Manager with File IO

import ast
import os
import random


def create_subject():
    subject = input("\nEnter the new subject name: ").strip()
    if not subject:
        print("Subject name cannot be empty.")
        return

    deck = {}
    print("Enter flashcards for '{}'. Leave the term blank (press Enter) when finished.".format(subject))
    while True:
        term = input("  Enter term (or press Enter to finish): ").strip()
        if not term:
            break
        definition = input("  Enter definition/answer: ").strip()
        deck[term] = definition

    if not deck:
        print("No flashcards entered; subject was not saved.")
        return

    filename = "{}.txt".format(subject)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(str(deck))
    print("Saved {} flashcard(s) to '{}'.".format(len(deck), filename))


def quiz_deck(deck, subject_name):
    if not deck:
        print("Deck '{}' is empty.".format(subject_name))
        return

    terms = list(deck.keys())
    print("\nStarting quiz on '{}' ({} cards).".format(subject_name, len(terms)))
    while True:
        term = random.choice(terms)
        print("\nTerm: {}".format(term))
        cmd = input("Ready? (Press Enter to see definition, or type 'q' to quit quiz): ").strip().lower()
        if cmd in ('q', 'quit'):
            print("Ending quiz.")
            break
        print("Definition: {}".format(deck[term]))
        again = input("Continue quizzing? (Enter for next card, 'q' to quit): ").strip().lower()
        if again in ('q', 'quit'):
            print("Ending quiz.")
            break


def load_saved_subject():
    txt_files = sorted(f for f in os.listdir('.') if f.endswith('.txt') and os.path.isfile(f))
    if not txt_files:
        print("\nNo saved subject (.txt) files found in the current folder.")
        return

    print("\nSaved subjects:")
    for idx, fname in enumerate(txt_files, start=1):
        print("  {}. {}".format(idx, fname[:-4]))

    selection = input("Pick a subject by number or name: ").strip()
    chosen_file = None
    if selection.isdigit() and 1 <= int(selection) <= len(txt_files):
        chosen_file = txt_files[int(selection) - 1]
    else:
        candidate = selection if selection.endswith('.txt') else selection + '.txt'
        if candidate in txt_files:
            chosen_file = candidate

    if not chosen_file:
        print("Invalid selection.")
        return

    try:
        with open(chosen_file, "r", encoding="utf-8") as f:
            content = f.read()
        # ast.literal_eval safely reconstructs dictionary literals saved as strings
        deck = ast.literal_eval(content)
        if not isinstance(deck, dict):
            print("File '{}' does not contain a valid flashcard dictionary.".format(chosen_file))
            return
    except (OSError, SyntaxError, ValueError) as err:
        print("Could not load '{}': {}".format(chosen_file, err))
        return

    quiz_deck(deck, chosen_file[:-4])


print("Welcome to the Flashcard Study Manager.")
while True:
    print("\n--- Main Menu ---")
    print("1. New subject (create and save deck)")
    print("2. Saved subject (load deck and quiz)")
    print("3. Quit")

    choice = input("Select an option (1-3): ").strip()
    if choice == '1':
        create_subject()
    elif choice == '2':
        load_saved_subject()
    elif choice == '3':
        print("Have a nice day!")
        break
    else:
        print("Invalid option. Enter 1, 2, or 3.")
