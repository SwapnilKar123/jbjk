import tkinter as tk
def check_strength():
    password = entry_password.get()
    length = len(password)
    if length == 0:
        result_label.config(text="Please enter a password!", fg="black")
    elif length < 4:
        result_label.config(text="Weak Password 😟", fg="red")
    elif 4 <= length < 8:
        result_label.config(text="Moderate Password 😐", fg="orange")
    else:
        result_label.config(text="Strong Password 💪", fg="green")
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x250")
title_label = tk.Label(root, text="Password Strength Checker", font=("Arial", 16, "bold"))
title_label.pack(pady=15)
frame = tk.Frame(root)
frame.pack(pady=10)
tk.Label(frame, text="Enter Password:").grid(row=0, column=0, padx=5)
entry_password = tk.Entry(frame, width=25, show="*")
entry_password.grid(row=0, column=1, padx=5)
check_button = tk.Button(root, text="Check Strength", command=check_strength)
check_button.pack(pady=10)
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)
root.mainloop()
