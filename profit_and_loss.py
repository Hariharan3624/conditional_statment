real_amount = float(input("please type in the real amount: "))
sale_amount = float(input("please type in the selling amount:"))

if (real_amount < sale_amount):
    profit = sale_amount-real_amount
    print("total profit is",profit)

else:
    print("there is no profit only loss.")