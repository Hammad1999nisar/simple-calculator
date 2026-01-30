import tkinter as tk  # Tkinter library for GUI development

# Function to perform calculation 
def calculate():
    try:
        # Get numbers entered by the user and convert them into float
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        
        # Get the selected operator
        op = operator.get()
        
        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            # Check division by zero
            if num2 == 0:
                output.config(text="Cannot divide by zero.")
                return
            result = num1 / num2
        else:
            output.config(text="Select an operator.")
            return
        
        # Display result
        output.config(text=f"Result: {result}")
    
    # Handle invalid input errors
    except ValueError:
        output.config(text="Please enter valid numbers.")

# Create main application window
root = tk.Tk()
root.title("Simple Calculator")

# Entry field for first number
entry1 = tk.Entry(root)
entry1.pack()

# Variable to store selected operator
operator = tk.StringVar(root)
operator.set('+')  # Default operator

# Dropdown menu for operators
ops = tk.OptionMenu(root, operator, '+', '-', '*', '/')
ops.pack()

# Entry field for second number
entry2 = tk.Entry(root)
entry2.pack()

# Button to trigger calculations
button = tk.Button(root, text="Calculate", command=calculate)
button.pack()

# Label to display output result
output = tk.Label(root, text="")
output.pack()

# Run the GUI application loop
root.mainloop()