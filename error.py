# =====================================================================
# Pearson Edexcel International GCSE Computer Science (Paper 2)
# Programming Task: School Event Ticket Calculator
# Instructions: Open this file in your editor, find and fix the 6 errors,
# test your code, and ensure it matches the required output criteria.
# =====================================================================

def process_tickets():
    total_cost = 0
    ticket_count = 0
    
    print("Welcome to the Ticket System") 
    print("Enter ticket price (type -1 to stop):")
    
    # ERROR 1 (Syntax / Input): Missing type casting or prompt structure
    price = input("Enter price: ")
    
    # ERROR 2 (Logic / Loop Condition): Using 'and' instead of 'or' creates an infinite loop
    while price != -1 and price != -2:
        
        # ERROR 3 (Runtime / Type Error): Trying to perform arithmetic on a string input type
        total_cost = total_cost + price
        ticket_count = ticket_count + 2
        
        price = float(input("Enter next price: "))

    # ERROR 4 (Logic / Calculation Error): Incorrect discount calculation formula (reduces total to 10% instead of applying 10% off)
    if total_cost > 50:
        total_cost = total_cost * 0.1

    # ERROR 5 (Runtime / Division by Zero): Division by total_cost instead of ticket_count
    average_price = total_cost / total_cost

    # ERROR 6 (Type Concatenation Error): Trying to concatenate non-string types directly in print
    print("Total Tickets Sold: " + ticket_count)
    print("Final Price: $", final_cost)

process_tickets()