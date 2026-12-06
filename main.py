amount = float(input("Enter transfer amount: GH₵"))

if amount <= 0:
    print("Invalid amount")

elif amount > 0 and amount <= 1000:
    fee = amount * 0.01
    total = amount + fee

    print("Transfer amount: GH₵", amount)
    print("Transaction fee: GH₵", fee)
    print("Total amount: GH₵", total)

else:
    fee = amount * 0.015
    total = amount + fee

    print("Transfer amount: GH₵", amount)
    print("Transaction fee: GH₵", fee)
    print("Total amount: GH₵", total)
