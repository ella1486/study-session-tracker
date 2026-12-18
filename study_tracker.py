
# ==========================================
# STUDY SESSION TRACKER
# Persistent CSV Project
# ==========================================

import csv
import os
from datetime import date

# CSV file name
FILE_NAME = "study_sessions.csv"

# CSV column headings
FIELDNAMES = ["subject", "duration", "date"]


# ==========================================
# PART 1: FILE INITIALIZATION
# ==========================================

def initialize_file():
    """Create the CSV file with headers if it doesn't exist."""

    try:
        if not os.path.exists(FILE_NAME):
            with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
                writer.writeheader()

            print("Study session file created successfully.")

        return True

    except (OSError, csv.Error) as error:
        print(f"File initialization error: {error}")
        return False


# ==========================================
# PART 2: INPUT VALIDATION
# ==========================================

def get_valid_int(prompt, minimum, maximum):
    """Get a whole number within the specified range."""

    while True:
        try:
            value = int(input(prompt).strip())

            if minimum <= value <= maximum:
                return value

            print(f"Enter a number between {minimum} and {maximum}.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_valid_subject():
    """Get a subject that is not empty."""

    while True:
        subject = input("Enter subject: ").strip()

        if subject:
            return subject

        print("Subject cannot be empty. Please try again.")


# ==========================================
# PART 3: LOGGING A STUDY SESSION
# ==========================================

def log_session():
    """Collect and save a new study session."""

    print("\n--- Log Study Session ---")

    subject = get_valid_subject()

    duration = get_valid_int(
        "Enter study duration in minutes: ", 1, 600
    )

    session_date = date.today().isoformat()

    session = {
        "subject": subject,
        "duration": duration,
        "date": session_date
    }

    try:
        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writerow(session)

        print("\nStudy session saved successfully!")
        print(f"Subject: {subject}")
        print(f"Duration: {duration} minutes")
        print(f"Date: {session_date}")

    except (OSError, csv.Error) as error:
        print(f"Could not save study session: {error}")


# ==========================================
# PART 4: SUMMARIZING BY SUBJECT
# ==========================================

def print_summary():
    """Calculate total study minutes for each subject."""

    totals = {}

    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != FIELDNAMES:
                print("Error: Invalid CSV file headings.")
                return

            for row in reader:
                try:
                    subject = row["subject"].strip()
                    duration = int(row["duration"])

                    if not subject or duration <= 0:
                        continue

                    totals[subject] = totals.get(subject, 0) + duration

                except (ValueError, TypeError, KeyError):
                    print("Skipping an invalid study session.")

    except FileNotFoundError:
        print("No study sessions found yet.")
        return

    except (OSError, csv.Error, UnicodeError) as error:
        print(f"Could not read study sessions: {error}")
        return

    if not totals:
        print("No study sessions recorded yet.")
        return

    # Sort subjects from most studied to least studied
    sorted_totals = sorted(
        totals.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("\n--- Study Summary ---")

    for subject, minutes in sorted_totals:
        print(f"{subject}: {minutes} minutes")

    grand_total = sum(totals.values())

    print("----------------------")
    print(f"Total study time: {grand_total} minutes")


# ==========================================
# PART 5: MAIN PROGRAM
# ==========================================

def main():
    """Run the Study Session Tracker."""

    if not initialize_file():
        print("Cannot start without a working CSV file.")
        return

    while True:
        print("\n====== STUDY SESSION TRACKER ======")
        print("1. Log a study session")
        print("2. View study summary")
        print("3. Exit")

        choice = input("\nChoose an option (1-3): ").strip()

        if choice == "1":
            log_session()

        elif choice == "2":
            print_summary()

        elif choice == "3":
            print("Thank you for using Study Session Tracker!")
            break

        else:
            print("Invalid choice. Please choose 1, 2, or 3.")


# ==========================================
# START PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
