#Create Dictionary
grocery_inventory = {
    "Milk": ("Dairy", 3.50, 8),
    "Eggs": ("Dairy", 5.50, 30),
    "Bread": ("Bakery", 2.99, 15),
    "Apples": ("Producee", 1.50, 50)
}
name, category, price, stock = grocery_inventory


#Checking Eggs
#print(grocery_inventory.get("Eggs"))

eggs_details = grocery_inventory.get("Eggs")

if (eggs_details[1] > 5):
    grocery_inventory.update({"Eggs": ("Dairy", 4.50, 30)})
    print("Eggs are too expensive, reducing the price by $1.")
else:
    print("The price of Eggs are reasonable.")

#Adding Tomatoes
grocery_inventory.update({"Tomatoes": ("Produce", 1.20, 30)})
print("Inventory after adding Tomatoes:", grocery_inventory)

milk_stock = grocery_inventory.get("Milk")

if(milk_stock[2] < 10):
    grocery_inventory.update({"Milk": ("Dairy", 3.50, (8 + 20))})
    print("Milk needs to be restocked. Increasing stock by 20 units.")
else:
    print("Milk has sufficent stock.")

apples_price = grocery_inventory.get("Apples")

if(apples_price[1] > 2):
    grocery_inventory.pop("Apples")
    print("Apples removed from inventory due to high price.")


print("Updated inventory: ",grocery_inventory)
