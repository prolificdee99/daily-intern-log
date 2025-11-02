def add_log():
    date = input("Enter today's date (YYYY-MM-DD): ")
    tasks = input("What tasks did you complete today? ")
    challenges = input("What challenges did you face? ")
    lessons = input("What did you learn today? ")

    with open("intern_log.txt", "a") as file:
        file.write(f"Date: {date}\n")
        file.write(f"Tasks: {tasks}\n")
        file.write(f"Challenges: {challenges}\n")
        file.write(f"Lessons: {lessons}\n")
        file.write("-" * 40 + "\n")

    print("\n✅ Log saved successfully!\n")


def view_logs():
    print("\n📘 Internship Logs:\n")
    try:
        with open("intern_log.txt", "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No logs found yet! Add a new entry first.")


def main():
    while True:
        print("\n--- DAILY INTERN LOG ---")
        print("1. Add a new log")
        print("2. View all logs")
        print("3. Exit")

        choice = input("Choose an option (1/2/3): ")

        if choice == "1":
            add_log()
        elif choice == "2":
            view_logs()
        elif choice == "3":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice, please try again.")


main()
