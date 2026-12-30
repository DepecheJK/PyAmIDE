# Home budget: expenses and income in a CSV file, totals by category.
# MicroPython: 1.28 (Fabrice Labatut) - preferred; also runs on 1.29.
import time

FILE = "budget.csv"


def read():
    rows = []
    try:
        with open(FILE) as f:
            for line in f:
                p = line.strip().split(";")
                if len(p) == 4:
                    rows.append((p[0], p[1], float(p[2]), p[3]))
    except OSError:
        pass
    return rows


while True:
    cmd = input("\n(a)dd (s)ummary (l)atest (q)uit: ")
    if cmd == "a":
        try:
            amount = float(input("Amount (expenses with a minus): ").replace(",", "."))
        except ValueError:
            print("That is not a number")
            continue
        cat = input("Category: ") or "other"
        note = input("Description: ").replace(";", ",")
        with open(FILE, "a") as f:
            f.write("%04d-%02d-%02d;%s;%.2f;%s\n" % (time.localtime()[:3] + (cat, amount, note)))
    elif cmd == "s":
        month = input("Month YYYY-MM (Enter = all): ")
        sums, total = {}, 0
        for date, cat, amount, note in read():
            if date.startswith(month):
                sums[cat] = sums.get(cat, 0) + amount
                total += amount
        for cat in sorted(sums):
            print("  %-16s %10.2f" % (cat, sums[cat]))
        print("  %-16s %10.2f" % ("TOTAL", total))
    elif cmd == "l":
        for r in read()[-10:]:
            print("  %s %-12s %9.2f %s" % r)
    elif cmd == "q":
        break
