#inventory system
import sys

#list of items
fruits = ["apple", "banana", "orange", "mango", "grape", "pineapple", "kiwi", "strawberry", "watermelon", "papaya"]
vegetables = ["carrot", "broccoli", "spinach", "cabbage", "cauliflower", "tomato", "potato", "onion", "bell pepper", "cucumber"]

#list of functions
def view_inventory(): 
        var = input("What inventory you wanna see? fruits or vegetables >> ").lower()
        if var == "fruits":
            for fruit in fruits:
                print(fruit, end= " ")
                print()

        elif var == "vegetables":
            for vegetable in vegetables:
                print(vegetable, end= ", ")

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
                fruits.append(new)
                print(f"Successfully added to {var}")

        elif var == "fruits" and response == "remove":
            new = input("Input you wanna remove in fruits >> ")
            if new in fruits:
                fruits.remove(new)
                print(f"Successfully removed to {var}")
            else:
                print(f"{new} doesn't exist!")
            
        elif var == "vegetables" and response == "add":
            new = input("Input you wanna add in vegetables >> ")
            if new in vegetables:
                print("Existing vegetable already")
            else:
                vegetables.append(new)
                print(f"Successfully added to {var}")

        elif var == "vegetables" and response == "remove":
            new = input("Input you wanna remove in vegetables >> ")
            if new in vegetables:
                vegetables.remove(new)
                print(f"Successfully removed to {var}")
            else:
                print(f"{new} doesn't exist!")



def find_inventory():
        find = input("Enter the product >> ").lower()
        var = input("Fruits or vegetables >> ").lower()

        if var == "fruits":
            if find in fruits:
                print(f"{find} is in Fruits") 

            else:
                print(f"{find} is not in {var}")
                    
        elif var == "vegetables":
            if find in vegetables:
                print(f"{find} is in Vegetables") 
            else:
                print(f"{find} is not in {var}")

        else:
            return 
          
    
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
        print("1. View inventory")
        print("2. Add or remove inventory")
        print("3. Find inventory")
        print("0. To escape")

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
        elif choice == "0":
            print("Thank you for visiting!")
            break
        else:
            print("Invalid Command!")
            break
         
main()



    






