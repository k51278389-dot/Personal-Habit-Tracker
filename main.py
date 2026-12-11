
from habit_manager import add_habit, view_habits, delete_habit, track_habit, view_records
from progress import daily_progress, weekly_progress, current_streak, best_streak, habit_statistics
from storage import initialize_data


def display_menu():
    print("\n" + "=" * 40)
    print("       PERSONAL HABIT TRACKER")
    print("=" * 40)
    print("1. Add New Habit")
    print("2. View All Habits")
    print("3. Delete Habit")
    print("4. Track Daily Progress")
    print("5. View Tracking History")
    print("6. View Progress Dashboard")
    print("7. View Individual Habit Statistics")
    print("8. Exit")
    print("=" * 40)

def main():
    try:
        initialize_data()

        while True:
            display_menu()

            try:
                choice = int(input("Enter your choice (1-8): "))
            except ValueError:
                print("Invalid input. Please enter a numeric choice.")
                continue

            if choice == 1:
                add_habit()

            elif choice == 2:
                view_habits()

            elif choice == 3:
                delete_habit()

            elif choice == 4:
                track_habit()

            elif choice == 5:
                view_records()

            elif choice == 6:
                daily_progress()
                weekly_progress()

            elif choice == 7:
                habit_statistics()

            elif choice == 8:
                print("\nThank you for using Personal Habit Tracker!")
                break

            else:
                print("Invalid choice. Enter a number between 1 and 8.")

    except (EOFError, KeyboardInterrupt):
        print("\nApplication interrupted. Exiting...")

    except (OSError, ValueError) as e:
        print(f"Application error: {e}")


if __name__ == "__main__":
    main()