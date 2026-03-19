#inventory system
import sys

fruits = {
    "apple": 2,
    "banana": 5,
    "orange": 3,
    "mango": 4,
    "grape": 6,
    "pineapple": 2,
    "kiwi": 3,
    "strawberry": 7,
    "watermelon": 1,
    "papaya": 2
}

vegetables = {
    "carrot": 5,
    "broccoli": 3,
    "spinach": 4,
    "cabbage": 2,
    "cauliflower": 3,
    "tomato": 6,
    "potato": 8,
    "onion": 4,
    "bell pepper": 3,
    "cucumber": 5
}

def view_inventory(): 
        var = input("What inventory you wanna see? fruits or vegetables >> ").lower()
        if var == "fruits":
            for fruit, items in fruits.items():
                print(f"{fruit}: {items}" ,end= " ")
                print()

        elif var == "vegetables":
            for vegetable, items in vegetables.items():
                print(f"{vegetable}: {items}" ,end= " ")
                print()

        elif var not in ["fruits","vegetables"]:
            print("Invalid Choice!")
            

def edit_inventory():
        var = input("Fruits or Vegetables >> ").lower()
        while var not in ["fruits","vegetables"]:
            print("Invalid input!")
            var = input("Fruits or Vegetables >> ").lower()
        
        response = input("Add or remove >> ").lower()
        while response not in ["add", "remove"]:
            print("Invalid input!")
            response = input("Add or remove >> ").lower()

        if var == "fruits" and response == "add":
            new = input("Input you wanna add in fruits >> ")
            if new in fruits:
                print("Existing fruit already")
            else:
                stocks = int(input("Input the stocks of the new fruit >> "))
                fruits.update({new: stocks})
                print(f"Successfully added to {var}")

        elif var == "fruits" and response == "remove":
            new = input("Input you wanna remove in fruits >> ")
            if new in fruits:
                del fruits[new]
                print(f"Successfully removed to {var}")
            else:
                print(f"{new} doesn't exist!")
            
        elif var == "vegetables" and response == "add":
            new = input("Input you wanna add in vegetables >> ")
            if new in vegetables:
                print("Existing vegetable already")
            else:
                print(f"Successfully added to {var}")
                stocks = int(input("Input the stocks of the new vegetable >> "))
                vegetables.update({new: stocks})
                print(f"Successfully added to {var}")

        elif var == "vegetables" and response == "remove":
            new = input("Input you wanna remove in vegetables >> ")
            if new in vegetables:
                del fruits[new]
                print(f"Successfully removed to {var}")
            else:
                print(f"{new} doesn't exist!")



def find_inventory():
        find = input("Enter the product >> ").lower()

        if find in fruits or find  in vegetables:
            if find in fruits:
                print(f"{find} is in fruits inventory")
            elif find in vegetables:
                print(f"{find} is in vegetables inventory")
        else:
            print(f"{find} is not in inventory")

def stocks():
    product = input("Enter the product >> ").lower()
    if product in fruits:
        stock = fruits.get(product)
        print(f"{product} has {stock} in stock.")
    elif product in vegetables:
        stock = vegetables.get(product)
        print(f"{product} has {stock} in stock.")
    else:
        print(f"{product} is not in inventory.")

def withdraw_restock():
    item = input("Enter the product >> ").lower()
    if item in fruits:
        option = input("Withdraw or Restock >> ").lower()
        if option == "withdraw":
            quantity = int(input("Enter the quantity to withdraw >> "))
            stock = fruits.get(item)
            if quantity > stock:
                print("Insufficient stock!")
            elif quantity <= stock:
                new_stock = stock - quantity
                fruits.update({item: new_stock})
                print(f"Successfully withdrawed>> {item}: {new_stock}.")

                if new_stock == 0:
                    del fruits[item]
                    print(f"{item} is out of stock and removed from inventory.")
    
        elif option == "restock":
            quantity = int(input("Enter the quantity to restock >> "))
            stock = fruits.get(item)
            new_stock = stock + quantity
            fruits.update({item: new_stock})
            print(f"Successfully restocked>> {item}: {new_stock}.")
    
    elif item in vegetables:
        option = input("Withdraw or Restock >> ").lower()
        if option == "withdraw":
            quantity = int(input("Enter the quantity to withdraw >> "))
            stock = vegetables.get(item)
            if quantity > stock:
                print("Insufficient stock!")
            elif quantity <= stock:
                new_stock = stock - quantity
                vegetables.update({item: new_stock})
                print(f"Successfully withdrawed>> {item}: {new_stock}.")

                if new_stock == 0:
                    del vegetables[item]
                    print(f"{item} is out of stock and removed from inventory.")
    
        elif option == "restock":
            quantity = int(input("Enter the quantity to restock >> "))
            stock = vegetables.get(item)
            new_stock = stock + quantity
            vegetables.update({item: new_stock})
            print(f"Successfully restocked>> {item}: {new_stock}.")
    
            
def loop():
        print()
        another = input("Return to menu? Y/N >> ").lower()
        while another not in ["y","n"]:
            print("Invalid Choice!")
            another = input("Return to menu? Y/N >> ").lower()

        if another == "y":
            print()
            return
        elif another == "n":
            print("Thank you for visiting!")
            sys.exit()

def main():
    print("Mang Tomas Inventory System")
    while True:
        print()
        print("-----------------------------")
        print("1. View inventory")
        print("2. Add or remove inventory")
        print("3. Find inventory")
        print("4. View Current Stock")
        print("5. Withdraw or Restock")
        print("0. To escape")
        print("-----------------------------")

        choice = input(">> ")
        if choice == "1":
            view_inventory()
            loop()
            continue
        elif choice == "2":
            edit_inventory()
            loop()
            continue
        elif choice == "3":
            find_inventory()
            loop()
            continue
        elif choice == "4":
            stocks()
            loop()
            continue
        elif choice == "5":
            withdraw_restock()
            loop()
            continue
        elif choice == "0":
            print("Thank you for visiting!")
            break
        else:
            print("Invalid Command!")
            break
         
main()



    





