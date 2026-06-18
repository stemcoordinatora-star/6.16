# Smart Prayer and Good Deeds Tracker

file_name = "prayer_tracker.txt"

prayers = {
    "Fajr": "Not Completed",
    "Dhuhr": "Not Completed",
    "Asr": "Not Completed",
    "Maghrib": "Not Completed",
    "Isha": "Not Completed"
}

good_deeds = []


def show_prayers():
    print("\n----- Daily Prayer List -----")
    for prayer, status in prayers.items():
        print(prayer, ":", status)


def mark_prayer_completed():
    prayer_name = input("Enter prayer name to mark completed: ").capitalize()

    if prayer_name in prayers:
        prayers[prayer_name] = "Completed"
        print(prayer_name, "has been marked as completed.")
    else:
        print("Invalid prayer name. Please enter Fajr, Dhuhr, Asr, Maghrib, or Isha.")


def add_good_deed():
    deed = input("Enter a good deed you did today: ")

    if deed != "":
        good_deeds.append(deed)
        print("Good deed added successfully.")
    else:
        print("Good deed cannot be empty.")


def show_good_deeds():
    print("\n----- Good Deeds List -----")

    if len(good_deeds) == 0:
        print("No good deeds added yet.")
    else:
        for number in range(len(good_deeds)):
            print(number + 1, "-", good_deeds[number])


def save_progress():
    try:
        with open(file_name, "w") as file:
            file.write("Smart Prayer and Good Deeds Tracker\n")
            file.write("----------------------------------\n\n")

            file.write("Prayer Progress:\n")
            for prayer, status in prayers.items():
                file.write(prayer + ": " + status + "\n")

            file.write("\nGood Deeds:\n")
            if len(good_deeds) == 0:
                file.write("No good deeds added.\n")
            else:
                for deed in good_deeds:
                    file.write("- " + deed + "\n")

        print("Progress saved successfully in", file_name)

    except:
        print("Something went wrong while saving the file.")


def read_progress():
    try:
        with open(file_name, "r") as file:
            print("\n----- Previous Progress -----")
            print(file.read())

    except FileNotFoundError:
        print("No previous progress found. Please save your progress first.")

    except:
        print("Something went wrong while reading the file.")


def show_reminder():
    print("\n----- Islamic Reminder -----")
    print("Small good deeds done regularly are loved by Allah.")
    print("Try your best to pray on time and do one good deed every day.")


while True:
    print("\n========== Smart Prayer and Good Deeds Tracker ==========")
    print("1. View daily prayers")
    print("2. Mark prayer as completed")
    print("3. Add good deed")
    print("4. View good deeds")
    print("5. Save progress")
    print("6. Read previous progress")
    print("7. Show Islamic reminder")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            show_prayers()

        elif choice == 2:
            mark_prayer_completed()

        elif choice == 3:
            add_good_deed()

        elif choice == 4:
            show_good_deeds()

        elif choice == 5:
            save_progress()

        elif choice == 6:
            read_progress()

        elif choice == 7:
            show_reminder()

        elif choice == 8:
            print("Thank you for using the tracker.")
            print("May Allah help you stay regular in prayers and good deeds.")
            break

        else:
            print("Invalid choice. Please select a number from 1 to 8.")

    except ValueError:
        print("Invalid input! Please enter numbers only.")