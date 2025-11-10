# BASIC ARITHMETIC FUCTIONS
#-------------------------------------------------------------------------------
import math
import tkinter as tk
from tkinter import messagebox

def add(a, b):               #addition part
    return a + b
def subtract(a, b):           # subtraction part
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        print('Error. Division by zero')
        return None
    return a / b
def modulus(a, b):
    if b == 0:
        print('Error. Division by zero')
        return None
    return a % b
def exponent(a, b):
    return a ** b
def square_root(a):
    if a < 0:
        print("Error: Cannot take square root")
        return None
    return math.sqrt(a)

#----------------------------------------------------------------------------------------------------------------
# SECOND PART OF THE INPUNT HANDLEING
#---------------------------------------------------------------------------------------------------------------
def get_number_input(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalind input! please enter a number.")
#-----------------------------------------------------------------------------------------------------------------
# THIRD PART. ON THE HISTORY TRACKING
#-----------------------------------------------------------------------------------------------------------------
history = []

def update_history(num1,operation,num2,result):
    if operation =="√":
        entry = f"{num1} {operation} {num2} = {result}"
        history.append(entry)
def display_history():
    if not history:
        print("No calculation yet")
    else:
        print(
            '\n---Calculation History---'
        )  
        for record in history:
            print(
                record
                )          
def clear_history():
    history.clear()
    print(
        "History cleared."
        )
#-----------------------------------------------------------------------------------------------------------------------
# PART FOUR MEMOR FUCTION
#------------------------------------------------------------------------------------------------------------------------

memory = 0.0
def memory_add(value):
    global memory
    memory += value
def memory_subtract(value):
    global memory
    memory -= value
def memory_recall():
    return memory
def memory_clear():
    global memory
    memory = 0.0
      
#------------------------------------------------------------------------------------------------------------------------
      # CONSOLE CALCULATOR
#-------------------------------------------------------------------------------------------------------------------------
def calculator_menu():
    while True:
        print("\n---python Calculator---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Mutiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Exponent")
        print("7. Square Root")
        print("8. Show History")
        print("9. Clear History")
        print("10. Memory fuctions")
        print("11. Exit")

        choice = input("choose an option (1-11):")
        if choice =="11":
            print("Exiting calculator. Goodbye!")
            break
        elif choice =="8":
            display_history()
        elif choice =="9":
            clear_history()
        elif choice =="10":
            memory_menu()
        elif choice in ['1','2','3','4','5','6',]:
            num1 = get_number_input("Enter first number:")
            num2 = get_number_input("Enter second number:")
            if choice =="1":
                result = add(num1,num2,); op = "+"
            elif choice =="2":
                result = subtract(num1,num2); op="-"
            elif choice =="3":
                result = multiply(num1,num2); op="*"
            elif choice == "4":
                result = divide(num1,num2); op="/"
            elif choice =="5":
                result = modulus(num1,num2); op="%"
            elif choice =="6":
                result = exponent(num1,num2); op="^"
            if result  is not None:
                print(f"Result: {result}")
                update_history(num1,op,num2,result)
        elif choice =='7':
            num = get_number_input("Enter a number:")
            result = square_root(num)
            if result is not None:
                print(f"Result:{result}")
                update_history(num,'√','',result)
        else:
            print("Invalid choice.please select from 1-11.")
def memory_menu():
    while True:
        print("\n---memory Functions---")
        print("1. M+ (Add to memory)")
        print("2. M- (Subtract from memory)")
        print("3. MR (Recall memory)")
        print("4. Mc Back to Main Menu")
        choice = input("choose an option (1-5):")
        if choice =="1":
            val = get_number_input("Enter number to add:")
            memory_add(val)
        elif choice =="2":
            val = get_number_input("Enter nuber to subtract:")
            memory_subtract(val)
        elif choice == "3":
            print(f"Memory Recall: {memory_recall}")
        elif choice =="4":
            memory_clear()
            print("memory cleared.")
        elif choice =="5":
            break
        else:
            print("Invalid choice.")

#--------------------------------------------------------------------------------------------------------------------------
            # PART SIX TKINTER GUL
#--------------------------------------------------------------------------------------------------------------------------          
class uniqueCalculatorGUI:
    def __init__(self,root):
        self.root = root
        self.root.title("python Calculator")
        self.expression =""

        self.display = tk.Entry(root, font=("Arial",20) , bd=8, relief="ridge" , justify="right")
        self.display.grid(row=0 ,column=0, columnspan=5, pady=10)

        buttons = [('7',1,0),('8',1,1),('9',1,2),('/',1,3),('√',1,4),('4',2,0),('5',2,1),('6',2,2),('*',2,3),('^',2,4),
                   ('1',3,0),('2',3,1),('3',3,2),('-',3,3),('Hist',3,4),('0',4,0),('.',4,1),('MC',4,2),('+',4,3),('ClrHist',4,4),('C',5,0),
                   ('M+',5,1),('M-',5,2),('MR',5,3),('Exit',5,4),('=',6,0),('%',6,1)]
        

        for (text,row,col) in buttons:
            btn = tk.Button(root, text=text, width=6, height=2, font=('Arial',14),
                            bg="#444444" , fg="white",
                            activebackground="#666666", relief="raised",
                            command=lambda t=text: self.on_button_click(t))
            btn.grid(row=row , column=col, padx=5,pady=5)
    def on_button_click(self,char):
        global memory
        if char == "C":
            self.expression =""
            self.display.delete(0,tk.END)
        elif char =="=":
            if not self.expression.strip():
                return
            try:
                result = eval(self.expression)
                self.display.delete(0,tk.END)
                self.display.insert(tk.END ,str(result))
                history.append(f"{self.expression} = {result}")
                self.expression = str(result)
            except ZeroDivisionError:
                messagebox.showerror("math Error","Division by zero not allowed.")
                self.expression=""
                self.display.delete(0,tk.END)
            except Exception:
                messagebox.showerror("Error","Invalid Expression")
                self.expression = ""
                self.display.delete(0,tk.END)
        elif char =="√":
            try:
                num = float(self.expression) if self.expression else 0
                result = square_root(num)
                if result is not None:
                    self.display.delete(0,tk.END)
                    self.display.insert(tk.END,str(result))
                    update_history(num,'√',"",result)
                    self.expression =str(result)
                else:
                    messagebox.showerror("maths Error","Cannot take square root of a negative number.")
                    self.expression =""
                    self.display.delete(0,tk.END)
            except:
                messagebox.showerror('Error' , "Invalid input for square root")
                self.expression =""
                self.display.delete(0,tk.END)
        elif char =="^":
            self.expression += "**"
            self.display.insert(tk.END,"^")
        elif char == 'Hist':
            messagebox.showinfo("History","\n".join(history) if history  else "No history yet.")
        elif char == "ClrHist":
            clear_history()
            messagebox.showinfo("History" , "History cleared.")
        elif char =="M+":
            try:
                val = float(self.display.get())
                memory_add(val)
                history.append(f"M+ {val} n` memory = {memory_recall()}")
            except:
                messagebox.showerror("Erro","Invalid number for M+")
        elif char =="M-":
            try:
                val = float(self.display.get())
                memory_subtract(val)
                history.append(f"M- {val} n` memory = {memory_recall()}")
            except:
                messagebox.showerror("Error", "Invalid number for M-")
        elif char =="MR":
            recalled = memory_recall()
            self.display.delete(0,tk.END)
            self.display.insert(tk.END, str(memory_recall()))
            self.expression = str(memory_recall())
            history.append(f"MR n` {recalled}")
        elif char == "MC":
            memory_clear()
            messagebox.showinfo('memory','memory cleared.')
        elif char =="Exit":
            self.root.destroy()
        else:
            self.expression += str(char)
            self.display.delete(0,tk.END)
            self.display.insert(tk.END, self.expression)
            self.root.configure(bg="#2b2b2b")

if __name__ == "__main__":
    root = tk.Tk()
    app = uniqueCalculatorGUI(root)
    root.mainloop()


    





            
         
        
        



