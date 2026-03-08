# ==========================
# GAWAIN TO-DO LIST
# ==========================

from datetime import datetime, date, timedelta


# -----------------------------------
# PRIORITY COLORS
# -----------------------------------
def priority_color(priority):
    if priority == "low":
        return "\033[32mlow\033[0m"
    elif priority == "medium":
        return "\033[33mmedium\033[0m"
    elif priority == "high":
        return "\033[31mhigh\033[0m"
    else:
        return "\033[90mnone\033[0m"


PRIORITY_MAP = {"high": 3, "medium": 2, "low": 1, "none": 0}


# -----------------------------------
# SORTING
# -----------------------------------
def sort_gawain(gawain, sort_by):

    if sort_by == "priority":
        return sorted(
            gawain,
            key=lambda t: PRIORITY_MAP.get(t.get("priority", "none"), 0),
            reverse=True,
        )

    elif sort_by == "deadline":

        def deadline_key(task):
            deadline = task.get("deadline", "none")
            if deadline == "none":
                return datetime.max
            try:
                return datetime.strptime(deadline, "%m-%d-%Y")
            except ValueError:
                return datetime.max

        return sorted(gawain, key=deadline_key)

    elif sort_by == "status":
        return sorted(gawain, key=lambda t: t.get("done", False))

    else:
        return gawain


# -----------------------------------
# SHOW TASKS
# -----------------------------------
def show_gawain(gawain):
    if not gawain:
        print("\nNo tasks yet!")
        return

    print("\n--- TASK LIST ---")
    for i, task in enumerate(gawain, 1):
        status = "✓" if task.get("done") else "✗"
        priority = priority_color(task.get("priority", "none"))
        deadline = task.get("deadline", "none")
        print(f"{i}. [{status}] {task['text']} | Priority: {priority} | Deadline: {deadline}")
    print("------------------")


# -----------------------------------
# ADD TASK
# -----------------------------------
def add_gawain(gawain):
    print("\n--- ADD TASK (0 to cancel) ---")
    task = input("Enter task: ").strip()

    if task == "0":
        print("Cancelled.")
        return

    priority = input("Priority (low/medium/high): ").lower().strip()
    if priority not in ["low", "medium", "high"]:
        priority = "none"

    deadline = input("Deadline (MM-DD-YYYY or blank): ").strip()
    if deadline == "":
        deadline = "none"

    gawain.append({
        "text": task,
        "done": False,
        "priority": priority,
        "deadline": deadline
    })

    print("Task Added!")


# -----------------------------------
# MARK DONE
# -----------------------------------
def mark_done(gawain):
    show_gawain(gawain)
    if not gawain:
        return

    try:
        index = int(input("Task number to mark done (0 to cancel): ")) - 1

        if index == -1:
            print("Cancelled.")
            return

        gawain[index]["done"] = True
        gawain[index]["completed_at"] = date.today().isoformat()
        print("Task Marked Done!")

    except:
        print("Invalid choice.")


# -----------------------------------
# DELETE TASK
# -----------------------------------
def delete_gawain(gawain):
    show_gawain(gawain)
    if not gawain:
        return

    try:
        index = int(input("Task number to delete (0 to cancel): ")) - 1

        if index == -1:
            print("Cancelled.")
            return

        gawain.pop(index)
        print("Task Deleted!")

    except:
        print("Invalid choice.")


# -----------------------------------
# STATISTICS
# -----------------------------------
def show_stats(gawain):
    total = len(gawain)
    done = sum(1 for t in gawain if t.get("done"))
    not_done = total - done

    print("\n--- STATISTICS ---")
    print(f"Total Tasks: {total}")
    print(f"Completed: {done}")
    print(f"Remaining: {not_done}")
    print("------------------")


# -----------------------------------
# MAIN MENU
# -----------------------------------
def main():
    gawain = []  # Stored in memory only

    while True:
        print("""
==========================
---- GAWAIN TO-DO LIST ----
1. View Tasks
2. Add Task
3. Mark Task as Done
4. Delete Task
5. Show Statistics
6. Quit
==========================
""")

        choice = input("Choose option: ").strip()

        if choice == "1":
            show_gawain(gawain)
        elif choice == "2":
            add_gawain(gawain)
        elif choice == "3":
            mark_done(gawain)
        elif choice == "4":
            delete_gawain(gawain)
        elif choice == "5":
            show_stats(gawain)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
