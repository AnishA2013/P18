cost = float(input("Enter the cost of the item/s in pounds : "))
amount_paid = float(input("Enter the amount paid in pounds : "))
tip = float(input("Enter the tip amount in pounds or 0 if none: "))

if amount_paid < cost:
        print("Amount paid is less than the cost. Please pay the full amount.")

elif amount_paid == cost:
        print("Thank you for your payment. No change is due.")

else:
    def change(cost, amount_paid, tip):
        return amount_paid - tip - cost
print("The change due is: £", change(cost, amount_paid, tip))