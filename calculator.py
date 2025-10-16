import customtkinter as ctk
import math

class AdvancedCalculator:
    def __init__(self):
        # Set appearance mode and color theme
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        
        self.window = ctk.CTk()
        self.window.title("Advanced Calculator")
        self.window.geometry("450x650")
        self.window.resizable(False, False)
        self.window.configure(fg_color="#D6D6ED")
        
        self.expression = ""
        self.display_var = ctk.StringVar()
        
        self.create_display()
        self.create_buttons()
    
    def create_display(self):
        display_frame = ctk.CTkFrame(self.window, fg_color="#D6D6ED")
        display_frame.pack(pady=20, padx=20, fill="both")
        
        display = ctk.CTkEntry(
            display_frame,
            textvariable=self.display_var,
            font=("Arial", 24),
            justify="right",
            fg_color="#FFFEF0",
            text_color="#8B7355",
            border_width=3,
            border_color="#8B7355",
            corner_radius=15
        )
        display.pack(fill="both", ipady=20, ipadx=10)
    
    def create_buttons(self):
        button_frame = ctk.CTkFrame(self.window, fg_color="#D6D6ED")
        button_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Modified button layout with backspace symbol
        buttons = [
            ['(', ')', 'C', '/', '√'],
            ['7', '8', '9', 'X', '^'],
            ['4', '5', '6', '+', 'π'],
            ['1', '2', '3', '-', 'e'],
            ['0', '.', '⌫', '=', '']  # Changed ← to ⌫
        ]
        
        for row_idx, row in enumerate(buttons):
            for col_idx, btn_text in enumerate(row):
                if btn_text:  # Only create button if text is not empty
                    self.create_button(button_frame, btn_text, row_idx, col_idx)
    
    def create_button(self, parent, text, row, col):
        if text == '=':
            bg_color = "#D98FD9"
            hover_color = "#C77EC7"
        else:
            bg_color = "#FFFEF0"
            hover_color = "#F0EFE0"
        
        button = ctk.CTkButton(
            parent,
            text=text,
            font=("Arial", 16, "bold"),
            fg_color=bg_color,
            text_color="black",
            hover_color=hover_color,
            corner_radius=20,
            border_width=0,
            command=lambda: self.on_button_click(text)
        )
        button.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
        
        # Configure grid to expand buttons
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)
    
    def on_button_click(self, char):
        if char == 'C':
            self.clear()
        elif char == '=':
            self.calculate()
        elif char == '⌫':  # Changed from ← to ⌫
            self.backspace()
        elif char == '√':
            self.square_root()
        elif char == 'π':
            self.expression += str(math.pi)
            self.display_var.set(self.expression)
        elif char == 'e':
            self.expression += str(math.e)
            self.display_var.set(self.expression)
        elif char == 'X':
            self.expression += '*'
            self.display_var.set(self.expression)
        elif char == '^':
            self.expression += '**'
            self.display_var.set(self.expression)
        else:
            self.expression += str(char)
            self.display_var.set(self.expression)
    
    def clear(self):
        self.expression = ""
        self.display_var.set("")
    
    def backspace(self):
        self.expression = self.expression[:-1]
        self.display_var.set(self.expression)
    
    def square_root(self):
        try:
            result = math.sqrt(eval(self.expression))
            self.display_var.set(str(result))
            self.expression = str(result)
        except:
            self.display_var.set("Error")
            self.expression = ""
    
    def calculate(self):
        try:
            expr = self.expression.replace('X', '*').replace('^', '**')
            result = eval(expr)
            self.display_var.set(str(result))
            self.expression = str(result)
        except ZeroDivisionError:
            self.display_var.set("Error: Div by 0")
            self.expression = ""
        except:
            self.display_var.set("Error")
            self.expression = ""
    
    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    calc = AdvancedCalculator()
    calc.run()
