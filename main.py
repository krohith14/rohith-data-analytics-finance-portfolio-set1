# Review complete for Set 1
# Ready for full calculator project

print("=== Simple Finance Calculator ===")


buy_price = float(input("Enter buying price: "))
sell_price = float(input("Enter selling price: "))
units = int(input("Enter number of units: "))

profit = (sell_price - buy_price) * units

print("\nStock Result:")
print("Profit/Loss:", profit)

if profit > 0:
    print("Profit")
elif profit < 0:
    print("Loss")
else:
    print("No Profit No Loss")


energyLoad = int(input("\nEnter energy units: "))
rate = float(input("Enter cost per unit: "))

total_cost = energyLoad * rate

print("\nEnergy Result:")
print("Total Cost:", total_cost)

if energyLoad > 150:
    print("Energy Critical - Alert!")
else:
    print("Energy Normal")