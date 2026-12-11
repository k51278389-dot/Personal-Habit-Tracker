
from storage import load_data, save_data
from datetime import date


def add_habit():
    data = load_data()

    name = input("Enter habit name: ").strip()
    category = input("Enter habit category: ").strip()

    if not name or not category:
        print("Habit name and category cannot be empty.")
        return

    # Prevent duplicate habit names
    for habit in data["habits"]:
        if habit["name"].lower() == name.lower():
            print("Habit already exists.")
            return

    # Generate a unique ID
    habit_id = max(
        (habit["id"] for habit in data["habits"]),
        default=0
    ) + 1

    new_habit = {
        "id": habit_id,
        "name": name,
        "category": category,
        "created_at": date.today().isoformat()
    }

    data["habits"].append(new_habit)
    save_data(data)

    print("Habit added successfully!")


def view_habits():
    data = load_data()

    if not data["habits"]:
        print("No habits found.")
        return

    print("\n========== YOUR HABITS ==========")

    for habit in data["habits"]:
        print(
            f"ID: {habit['id']} | "
            f"Name: {habit['name']} | "
            f"Category: {habit['category']}"
        )


def delete_habit():
    data = load_data()

    if not data["habits"]:
        print("No habits available to delete.")
        return

    view_habits()

    try:
        habit_id = int(input("\nEnter habit ID to delete: "))

        habit = next(
            (h for h in data["habits"] if h["id"] == habit_id),
            None
        )

        if habit is None:
            print("Habit not found.")
            return

        data["habits"].remove(habit)

        # Remove associated tracking records
        data["records"] = [
            record for record in data["records"]
            if record["habit_id"] != habit_id
        ]

        save_data(data)
        print("Habit and its tracking records deleted successfully.")

    except ValueError:
        print("Please enter a valid numeric ID.")


def track_habit():
    data = load_data()

    if not data["habits"]:
        print("No habits available. Add a habit first.")
        return

    view_habits()

    try:
        habit_id = int(input("\nEnter habit ID: "))

        habit = next(
            (h for h in data["habits"] if h["id"] == habit_id),
            None
        )

        if habit is None:
            print("Habit not found.")
            return

        tracking_date = input(
            "Enter date (YYYY-MM-DD), or press Enter for today: "
        ).strip()

        if tracking_date:
            tracking_date = date.fromisoformat(tracking_date)
        else:
            tracking_date = date.today()

        if tracking_date > date.today():
            print("Future dates are not allowed.")
            return

        status = input("Completed? (y/n): ").strip().lower()

        if status not in ("y", "n"):
            print("Invalid status. Enter y or n.")
            return

        completed = status == "y"

        # Check whether a record already exists
        record = next(
            (
                r for r in data["records"]
                if r["habit_id"] == habit_id
                and r["date"] == tracking_date.isoformat()
            ),
            None
        )

        if record:
            record["completed"] = completed
            print("Existing tracking record updated.")

        else:
            data["records"].append({
                "habit_id": habit_id,
                "date": tracking_date.isoformat(),
                "completed": completed
            })

            print("Progress recorded successfully.")

        save_data(data)

    except ValueError:
        print("Invalid input. Use a valid date (YYYY-MM-DD) and numeric habit ID.")


def view_records():
    data = load_data()

    if not data["records"]:
        print("No tracking records found.")
        return

    print("\n========== TRACKING HISTORY ==========")

    for record in sorted(
        data["records"],
        key=lambda r: r["date"],
        reverse=True
    ):
        habit = next(
            (h for h in data["habits"] if h["id"] == record["habit_id"]),
            None
        )

        habit_name = habit["name"] if habit else "Unknown Habit"
        status = "Completed" if record["completed"] else "Incomplete"

        print(
            f"{record['date']} | "
            f"{habit_name} | "
            f"{status}"
        )
