
from storage import load_data
from datetime import date, timedelta


def daily_progress():
    data = load_data()

    habits = data["habits"]
    records = data["records"]

    if not habits:
        print("No habits available.")
        return

    today = date.today().isoformat()

    today_records = [
        r for r in records if r["date"] == today
    ]

    completed = sum(1 for r in today_records if r["completed"])
    total = len(habits)

    percentage = (completed / total) * 100

    print("\n========== DAILY PROGRESS ==========")
    print(f"Total Habits: {total}")
    print(f"Completed: {completed}")
    print(f"Incomplete / Not Tracked: {total - completed}")
    print(f"Completion Rate: {percentage:.2f}%")


def weekly_progress():
    data = load_data()
    habits = data["habits"]
    records = data["records"]

    if not habits:
        print("No habits available.")
        return

    today = date.today()
    total = 0
    completed = 0

    print("\n========== WEEKLY PROGRESS ==========")

    for habit in habits:
        created = date.fromisoformat(habit["created_at"])
        age = (today - created).days

        # First 7 days: grace period
        if age < 7:
            eligible_days = age + 1

            habit_records = [
                r for r in records
                if r["habit_id"] == habit["id"]
                and created <= date.fromisoformat(r["date"]) <= today
            ]

            habit_completed = sum(
                1 for r in habit_records if r["completed"]
            )

            print(f"\nHabit: {habit['name']}")
            print(f"Days elapsed: {eligible_days}/7")
            print(f"Completed days: {habit_completed}")
            print(f"Days remaining: {7 - eligible_days}")

        # After 7 days: rolling 7-day progress
        else:
            start_date = today - timedelta(days=6)

            habit_records = [
                r for r in records
                if r["habit_id"] == habit["id"]
                and start_date <= date.fromisoformat(r["date"]) <= today
            ]

            habit_completed = sum(
                1 for r in habit_records if r["completed"]
            )

            percentage = (habit_completed / 7) * 100

            total += 7
            completed += habit_completed

            print(f"\nHabit: {habit['name']}")
            print("Status: Active Tracking")
            print(f"Completed days: {habit_completed}/7")
            print(f"Completion rate: {percentage:.2f}%")

    if total > 0:
        overall_percentage = (completed / total) * 100

        print("\n---------- OVERALL PROGRESS ----------")
        print(f"Completed Habit-Days: {completed}")
        print(f"Total Eligible Habit-Days: {total}")
        print(f"Overall Completion Rate: {overall_percentage:.2f}%")
    else:
        print("\nNo habits have completed their grace periods yet.")


def current_streak(habit_id):
    data = load_data()

    completed_dates = {
        date.fromisoformat(r["date"])
        for r in data["records"]
        if r["habit_id"] == habit_id and r["completed"]
    }

    streak = 0
    current_date = date.today()

    while current_date in completed_dates:
        streak += 1
        current_date -= timedelta(days=1)

    return streak


def best_streak(habit_id):
    data = load_data()

    completed_dates = sorted({
        date.fromisoformat(r["date"])
        for r in data["records"]
        if r["habit_id"] == habit_id and r["completed"]
    })

    if not completed_dates:
        return 0

    best = 1
    current = 1

    for i in range(1, len(completed_dates)):

        if completed_dates[i] == completed_dates[i - 1] + timedelta(days=1):
            current += 1
        else:
            current = 1

        best = max(best, current)

    return best


def habit_statistics():
    data = load_data()

    habits = data["habits"]
    records = data["records"]

    if not habits:
        print("No habits available.")
        return

    print("\n========== HABIT STATISTICS ==========")

    for habit in habits:

        habit_records = [
            r for r in records
            if r["habit_id"] == habit["id"]
        ]

        total = len(habit_records)
        completed = sum(1 for r in habit_records if r["completed"])

        percentage = (completed / total * 100) if total > 0 else 0

        print(f"\nHabit: {habit['name']}")
        print(f"Category: {habit['category']}")
        print(f"Total Tracked Days: {total}")
        print(f"Completed Days: {completed}")
        print(f"Consistency: {percentage:.2f}%")
        print(f"Current Streak: {current_streak(habit['id'])} days")
        print(f"Best Streak: {best_streak(habit['id'])} days")