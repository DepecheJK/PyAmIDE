# Address book: adding, searching, export to CSV.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import json

FILE = "contacts.json"
FIELDS = ("name", "phone", "email", "address")
try:
    with open(FILE) as f:
        book = json.load(f)
except (OSError, ValueError):
    book = []


def save():
    with open(FILE, "w") as f:
        json.dump(book, f)


def show(c, i):
    print("%2d. %s" % (i + 1, " | ".join(c.get(k, "") for k in FIELDS)))


while True:
    cmd = input("\n(a)dd (s)earch (l)ist (d)elete (e)xport (q)uit: ")
    if cmd == "a":
        book.append({k: input(k + ": ") for k in FIELDS})
        book.sort(key=lambda c: c["name"].lower())
        save()
    elif cmd in ("s", "l"):
        q = input("Search: ").lower() if cmd == "s" else ""
        for i, c in enumerate(book):
            if q in " ".join(c.values()).lower():
                show(c, i)
    elif cmd == "d":
        n = input("Number: ")
        if n.isdigit() and 0 < int(n) <= len(book):
            book.pop(int(n) - 1)
            save()
    elif cmd == "e":
        with open("contacts.csv", "w") as f:
            f.write(";".join(FIELDS) + "\n")
            for c in book:
                f.write(";".join(c.get(k, "") for k in FIELDS) + "\n")
        print("Saved contacts.csv")
    elif cmd == "q":
        break
