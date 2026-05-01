bill = float(input("Enter Total Bill Amt: $"))
percent = float(input("Enter Tip Percent: "))
ppl = int(input("Enter Number of People: "))

tip = (bill * (percent / 100)) / ppl

print(f"Total Tip: ${tip * ppl:.2f} | Tip Per Person: ${tip:.2f}")