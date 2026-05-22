# simple_calculator.py - Client 18

def run_calc():
    print("🌟🌟🌟🌟🌟")
    print("Basic Functional Terminal Calculator")
    print("🌟🌟🌟🌟🌟")
    
    calculator_active = True
    while calculator_active:
        print("\n[1] Addition | [2] Subtraction | [3] Multiplication | [4] Division | [5] Exit")
        menu_pick = input("Select operation index: ").strip()
        
        if menu_pick == '5':
            print("System shutting down...")
            calculator_active = False
            continue
        if menu_pick not in ['1', '2', '3', '4']:
            print("Invalid list choice selection. Please select between 1 and 5.")
            continue
            
        try:
            num_val1 = float(input("Enter first numeric number: "))
            num_val2 = float(input("Enter second numeric number: "))
            
            if menu_pick == '1':
                res = num_val1 + num_val2
                print(f"Result outcome calculation: {num_val1} + {num_val2} = {res}")
            elif menu_pick == '2':
                res = num_val1 - num_val2
                print(f"Result outcome calculation: {num_val1} - {num_val2} = {res}")
            elif menu_pick == '3':
                res = num_val1 * num_val2
                print(f"Result outcome calculation: {num_val1} * {num_val2} = {res}")
            elif menu_pick == '4':
                if num_val2 == 0:
                    print("Calculation Error: Cannot compute division values with zero!")
                else:
                    res = num_val1 / num_val2
                    print(f"Result outcome calculation: {num_val1} / {num_val2} = {res}")
                    
        except ValueError:
            print("Input error. Please make sure to type numbers only.")

if __name__ == '__main__':
    run_calc()
