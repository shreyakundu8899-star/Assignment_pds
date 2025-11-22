"""1.	Given list of items purchased in a file display the following: No of items purchased, No of free items,
 Amount to pay, Discount given, Final amount paid
Concepts: files, dictonary

Sample output for purchase-1.txt file:
No of items purchased: 5 
No of free items: 2
Amount to pay: 485
Discount given: 80
Final amount paid: 405"""



def process_purchases(filename):
    total_items_purchased = 0
    total_free_items = 0
    total_amount_to_pay = 0
    total_discount_given = 0

    try:
        with open(filename, 'r') as file:
            for line in file:
                # Correct format: ItemName,Quantity,Price,FreeItems
                item,qty,price,free = line.strip().split(',')

                qty = int(qty)
                price = float(price)
                free = int(free)

                total_items_purchased += qty
                total_free_items += free
                total_amount_to_pay += qty * price

        # Discount rule: 40 rupees for each free item
        total_discount_given = total_free_items * 40
        
        final_amount = total_amount_to_pay - total_discount_given

        print("No of items purchased:", total_items_purchased)
        print("No of free items:", total_free_items)
        print("Amount to pay:", total_amount_to_pay)
        print("Discount given:", total_discount_given)
        print("Final amount paid:", final_amount)

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")

process_purchases("process_purchases.txt")