# Program to print even numbers in a given range
# JIRA: KAN-3

def print_even_numbers(start, end):
    """
    Print all even numbers in the given range (inclusive).
    
    Args:
        start (int): The starting number of the range
        end (int): The ending number of the range
    """
    try:
        start = int(start)
        end = int(end)
        
        if start > end:
            print("Error: Start number should be less than end number")
            return
            
        print(f"\nEven numbers between {start} and {end}:")
        for num in range(start, end + 1):
            if num % 2 == 0:
                print(num, end=" ")
        print("\n")
        
    except ValueError:
        print("Error: Please enter valid numbers")

if __name__ == "__main__":
    try:
        start = input("Enter the start number: ")
        end = input("Enter the end number: ")
        print_even_numbers(start, end)
    except KeyboardInterrupt:
        print("\nProgram terminated by user")
