# Global counter for generating new unique ITEM IDS
item_id_counter = 1000
inventory=[]

def add_inventory_item():
    global item_id_counter

    print("\nAdding Inventory Item:")

    # Collect staff inputs
    item_name = input ("Enter Item Name: ")
    quantity = int(input("Enter Quantity:"))
    price = float(input("Enter Price per Item:"))

    # Assign unique Item ID
    item_id = item_id_counter
    item_id_counter += 1

    # Display item details
    print(f"\nItem Name:{item_name} ")
    print(f"Item ID:{item_id}")
    print(f"Quantity:{quantity}")
    print(f"Price per Item:${price:.2f}")

    # Return item details
    return  item_name, item_id, quantity, price



#Task 2
def calculate_total_value():
    print("\nCalculating Total Inventory Value...\n")


    # Call Task 1 function to get item details
    item_name, item_id, quantity, price = add_inventory_item()

   

    # Calculate total value
    total_value = quantity * price

    # Display result
    print(f"\nTotal Value:${total_value:.2f}")

    return total_value
 



def update_inventory():
    print("\nUpdating Inventory Item:\n")

    # Ask user for Item ID
    item_id = int(input("Enter Item ID to update: "))

    # Find item in inventory (list of lists)
    item_index = None
    for i, item in enumerate(inventory):
        if item[1] == item_id:  # Item ID is at index 0
            item_index = i
            break

    # If not found
    if item_index is None:
        print("Item not found. Please check the Item ID and try again.")
        return

    # Ask for updated values
    new_quantity = int(input("Enter New Quantity: "))
    new_price = float(input("Enter New Price per item: $"))

    # Update the stored item
    inventory[item_index][2] = new_quantity   # Quantity at index 2
    inventory[item_index][3] = new_price      # Price at index 3

    # Confirmation message
    print("\nInventory Updated:")
    print(
        f"Item ID {item_id} updated to Quantity {new_quantity} "
        f"and Price ${new_price:.2f}."
    )




def display_inventory_item():
    print("\nDisplaying Inventory Item:\n")

    # Ask the user for the Item ID
    item_id = int(input("Enter Item ID to display: "))

    # Search for the item in the inventory list
    item_found = None
    for item in inventory:
        if item[1] == item_id:   # Item ID stored at index 0
            item_found = item
            break

    # If not found
    if item_found is None:
        print("Item not found. Please check the Item ID and try again.")
        return

    # Retrieve item details
    name = item_found[1]        # Name at index 1
    quantity = item_found[2]    # Quantity at index 2
    price = item_found[3]       # Price at index 3

    # Calculate total value
    total_value = quantity * price

    # Display info
    print(f"Item Name: {name}")
    print(f"Item ID: {item_id}")
    print(f"Quantity: {quantity}")
    print(f"Price per Item: ${price:.2f}")
    print(f"Total Value: ${total_value:.2f}")

while True:
   
    item_name, item_id, quantity, price = add_inventory_item()
    if item_name == "exit":
        break
    inventory.append([item_name, item_id, quantity, price])
    total= calculate_total_value()


# Call the function (place outside)
update_inventory()