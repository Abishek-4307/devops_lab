import tkinter as tk


class Calculator:

    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("320x460")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        self.expression = ""

        # Display screen
        self.display_var = tk.StringVar()
        display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Segoe UI", 28, "bold"),
            bg="#1e1e1e",
            fg="#ffffff",
            bd=0,
            justify="right",
            insertbackground="#1e1e1e",
        )
        display.pack(fill="both", padx=20, pady=(30, 20), ipady=10)

        # Button layout
        buttons = [
            ["C", "⌫", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "="],
        ]

        button_frame = tk.Frame(root, bg="#1e1e1e")
        button_frame.pack(expand=True, fill="both", padx=12, pady=(0, 15))

        for r, row in enumerate(buttons):
            button_frame.rowconfigure(r, weight=1)
            for c, char in enumerate(row):
                button_frame.columnconfigure(c, weight=1)

                # Color styling based on button type
                if char in {"/", "*", "-", "+", "="}:
                    bg_color = "#ff9f0a"
                    fg_color = "#ffffff"
                elif char in {"C", "⌫", "%"}:
                    bg_color = "#a5a5a5"
                    fg_color = "#000000"
                else:
                    bg_color = "#333333"
                    fg_color = "#ffffff"

                btn = tk.Button(
                    button_frame,
                    text=char,
                    font=("Segoe UI", 16, "bold"),
                    bg=bg_color,
                    fg=fg_color,
                    activebackground="#666666",
                    activeforeground="#ffffff",
                    bd=0,
                    cursor="hand2",
                    command=lambda ch=char: self.on_button_click(ch),
                )

                # Make '0' span two columns
                if char == "0":
                    btn.grid(
                        row=r,
                        column=c,
                        columnspan=2,
                        sticky="nsew",
                        padx=4,
                        pady=4,
                    )
                elif char in {".", "="}:
                    btn.grid(
                        row=r, column=c + 1, sticky="nsew", padx=4, pady=4
                    )
                else:
                    btn.grid(row=r, column=c, sticky="nsew", padx=4, pady=4)

    def on_button_click(self, char):
        if char == "C":
            self.expression = ""
        elif char == "⌫":
            self.expression = self.expression[:-1]
        elif char == "=":
            try:
                # Replace percentage symbol for evaluation
                formatted_expr = self.expression.replace("%", "/100")
                result = str(eval(formatted_expr))
                # Remove trailing .0 for whole numbers
                if result.endswith(".0"):
                    result = result[:-2]
                self.expression = result
            except Exception:
                self.expression = "Error"
        else:
            if self.expression == "Error":
                self.expression = ""
            self.expression += char

        self.display_var.set(self.expression)


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
