name = input("Enter name: ")
pan = input("Enter PAN number: ")
balance = float(input("Enter balance: "))
adhar=input("enter adhar number:")

print("1.Deposit  2.Withdraw")
choice = int(input("Enter choice: "))

amount = float(input("Enter amount: "))

if choice == 1:
    balance += amount
elif choice == 2:
    if amount <= balance:
        balance -= amount
    else:
        print("Insufficient balance")

print("Name:", name)
print("PAN:", pan)
print("Balance:", balance)