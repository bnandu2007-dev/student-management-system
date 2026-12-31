import sqlite3

db = sqlite3.connect("results.db")
db.execute("""CREATE TABLE IF NOT EXISTS students(
    roll TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    python INTEGER CHECK(python BETWEEN 0 AND 100),
    c INTEGER CHECK(c BETWEEN 0 AND 100),
    sql INTEGER CHECK(sql BETWEEN 0 AND 100))""")

def add():
    roll = input("Roll no: ").strip()
    name = input("Name: ").strip()
    try:
        marks = [int(input(f"{s} marks: ")) for s in ("Python", "C", "SQL")]
        with db:
            db.execute("INSERT INTO students VALUES(?,?,?,?,?)", (roll, name, *marks))
        print("Saved.")
    except ValueError:
        print("Marks must be whole numbers.")
    except sqlite3.IntegrityError:
        print("Duplicate roll no or marks outside 0-100.")

def show():
    rows = db.execute("""SELECT roll, name, python+c+sql AS total
                         FROM students ORDER BY total DESC""").fetchall()
    for rank, (roll, name, total) in enumerate(rows, 1):
        print(f"{rank}. {roll}  {name}  {total}/300  {total/3:.1f}%")
    if not rows:
        print("No records yet.")

def delete():
    with db:
        n = db.execute("DELETE FROM students WHERE roll=?", (input("Roll no: ").strip(),)).rowcount
    print("Deleted." if n else "Not found.")

actions = {"1": add, "2": show, "3": delete}
while True:
    ch = input("\n1.Add  2.Rank list  3.Delete  4.Exit: ").strip()
    if ch == "4":
        break
    actions.get(ch, lambda: print("Invalid choice."))()
