import time,sys

RESET = "\033[0m"
YELLOW = "\033[93m"
RED = "\033[91m"
GREEN = "\033[92m"
BLUE = "\033[94m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"

def typing(text,delay):
    for i in text:
        time.sleep(delay)
        sys.stdout.write(i)
        sys.stdout.flush()

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return a / b

def calculator():
    typing(CYAN+"=== Welcome to CLI Calculator ==="+RESET,0.1)
    
    while True:
        print(YELLOW + "\nSelect operation:" + RESET)
        print(f"{MAGENTA}1.{RESET} Add (+)")
        print(f"{MAGENTA}2.{RESET} Subtract (-)")
        print(f"{MAGENTA}3.{RESET} Multiply (*)")
        print(f"{MAGENTA}4.{RESET} Divide (/)")
        print(f"{MAGENTA}5.{RESET} Exit")
        
        choice = input(BLUE+"Enter choice (1/2/3/4/5): "+RESET)
        
        if choice == '5':
            typing(GREEN+"\nExiting the calculator. Goodbye!"+RESET,0.05)
            break
        
        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input(CYAN+"Enter first number: "+RESET))
                num2 = float(input(CYAN+"Enter second number: "+RESET))
            except ValueError:
                print(RED + "❌ Invalid input! Please enter numeric values." + RESET)
                continue
            
            match choice:
                case '1':
                    print(GREEN + f"\n✅ Result: {add(num1, num2)}" + RESET)
                case '2':
                    print(GREEN + f"\n✅ Result: {subtract(num1, num2)}" + RESET)
                case '3':
                    print(GREEN + f"\n✅ Result: {multiply(num1, num2)}" + RESET)
                case '4':
                    print(GREEN + f"\n✅ Result: {divide(num1, num2)}" + RESET)
                case _:
                    print(RED + "\n❌ Invalid choice! Please select a valid operation." + RESET)
        else :
            print(RED + "❌ Invalid choice! Please select 1-5." + RESET)

if __name__ == "__main__":
    calculator()
