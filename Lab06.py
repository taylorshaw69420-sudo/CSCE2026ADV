# Lab 06: Debugging and Exception Handling

# ==============================================================================
# STEP 1: Flawed code (commented out so it does not execute)
# ==============================================================================
# This program reads exam scores from a text file (one score per line), computes
# the average score, lets the user inspect a specific score by 1-based index,
# and looks up a grade message by letter grade.
#
# Five distinct errors that can occur in the flawed code below:
# 1. FileNotFoundError:
#    Happens when the user enters a filename that does not exist in the folder
#    (e.g., "missing.txt" or a typo). open(filename, "r") immediately crashes.
# 2. ValueError:
#    Happens when a line in the file contains non-numeric text (e.g., "N/A" or a
#    header like "Score") so float(line) fails, OR when the user enters letters
#    instead of an integer for the score index so int(input(...)) fails.
# 3. ZeroDivisionError:
#    Happens when the file is empty (0 valid scores), making len(scores) == 0,
#    so sum(scores) / len(scores) divides by zero.
# 4. IndexError:
#    Happens when the user enters a score number that is out of bounds (e.g., 0
#    or 99 when there are only 5 scores), so scores[pick - 1] fails.
# 5. KeyError:
#    Happens when the user enters a letter grade key that is not present in the
#    grade_notes dictionary (e.g., "E" or "Z"), so grade_notes[grade] fails.
#
# --- FLAWED VERSION ---
# filename = input("Enter the scores filename: ")
# f = open(filename, "r")
# scores = [float(line.strip()) for line in f]
# f.close()
# avg = sum(scores) / len(scores)
# print("Average score:", avg)
# pick = int(input("Enter a score number to inspect (1-based): "))
# print("Selected score:", scores[pick - 1])
# grade_notes = {"A": "Excellent", "B": "Good", "C": "Satisfactory", "D": "Passing", "F": "Failing"}
# grade = input("Enter a letter grade (A/B/C/D/F) for feedback: ").upper()
# print("Feedback:", grade_notes[grade])


# ==============================================================================
# STEP 2: Fixed code with proactive and reactive error handling
# ==============================================================================
# How each issue is addressed:
# 1. FileNotFoundError -> Reactive: caught in the try-except block with a clear
#    message when the specified file cannot be opened.
# 2. ValueError -> Reactive: caught when converting file lines to float (skipping
#    bad lines with a warning) and caught in the outer try-except if the user
#    enters a non-integer index.
# 3. ZeroDivisionError -> Reactive & Proactive: caught explicitly if no valid
#    scores were loaded (len(scores) == 0), preventing an unhandled division crash.
# 4. IndexError -> Proactive + Reactive: checked that 1 <= pick <= len(scores)
#    (preventing negative-index wraparound too) and handled via except IndexError.
# 5. KeyError -> Proactive: checked with `in` (or dict.get) before indexing, and
#    caught cleanly if an invalid grade key is requested.

grade_notes = {
    "A": "Excellent",
    "B": "Good",
    "C": "Satisfactory",
    "D": "Passing",
    "F": "Failing",
}

filename = input("Enter the scores filename: ").strip()

try:
    scores = []
    with open(filename, "r", encoding="utf-8") as f:
        for line_num, raw_line in enumerate(f, start=1):
            text = raw_line.strip()
            if not text:
                continue
            try:
                scores.append(float(text))
            except ValueError:
                print("Warning: skipping non-numeric value on line {}: '{}'".format(line_num, text))

    avg = sum(scores) / len(scores)
    print("Loaded {} valid score(s). Average score: {:.2f}".format(len(scores), avg))

    pick = int(input("Enter a score number to inspect (1 to {}): ".format(len(scores))))
    if pick < 1 or pick > len(scores):
        raise IndexError("Score number {} is out of range (1 to {}).".format(pick, len(scores)))
    print("Selected score #{}: {}".format(pick, scores[pick - 1]))

    grade = input("Enter a letter grade (A/B/C/D/F) for feedback: ").strip().upper()
    if grade in grade_notes:
        print("Feedback: {}".format(grade_notes[grade]))
    else:
        print("Unknown grade '{}'. Valid grades are: {}.".format(grade, ", ".join(grade_notes.keys())))

except FileNotFoundError:
    print("Error: File '{}' was not found. Check the filename and path.".format(filename))
except ZeroDivisionError:
    print("Error: File '{}' contained no valid numeric scores, so the average cannot be calculated.".format(filename))
except ValueError:
    print("Error: Invalid integer entered for the score index.")
except IndexError as err:
    print("Error: {}".format(err))
finally:
    print("Score inspection session finished.")
