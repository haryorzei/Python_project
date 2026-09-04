bill = float(input("Enter total bill: "))
num = int(input("Enter number of people: "
) )
tip = float(input("Enter tip percentage: "
) )
total_tip = bill * tip / 100
final_bill = bill + total_tip
each = float(final_bill / num)
print()
print(f"Total Tip: N{total_tip}")
print(f"Final Bill: N{final_bill}")
print(f"Each person pays: N{each}")
