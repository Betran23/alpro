import tkinter as tk
from tkinter import messagebox, simpledialog
import math

history = []

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        messagebox.showerror("Error", "Tidak bisa membagi dengan nol!")
        return None

def sort_history():
    global history
    history.sort()
    update_history_box()

def search_history():
    keyword = simpledialog.askstring("Cari", "Masukkan kata kunci hasil:")
    if keyword:
        results = [item for item in history if keyword in item]
        if results:
            messagebox.showinfo("Hasil Pencarian", "\n".join(results))
        else:
            messagebox.showinfo("Hasil Pencarian", "Tidak ditemukan.")

def update_history_box():
    history_box.delete(0, tk.END)
    for item in history:
        history_box.insert(tk.END, item)

def calculate():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        op = operation.get()
        if op == "+":
            result = add(a, b)
        elif op == "-":
            result = subtract(a, b)
        elif op == "x":
            result = multiply(a, b)
        elif op == "/":
            result = divide(a, b)
        else:
            messagebox.showerror("Error", "Pilih operasi!")
            return
        if result is not None:
            result_label.config(text=f"Hasil: {result}")
            history.append(f"{a} {op} {b} = {result}")
            update_history_box()
    except ValueError:
        messagebox.showerror("Error", "Input harus berupa angka!")

def on_click(value):
    current = display_var.get()
    if value == 'C':
        display_var.set("")
    elif value == '⌫':
        display_var.set(current[:-1])
    elif value == '+/-':
        if current:
            if current[0] == '-':
                display_var.set(current[1:])
            else:
                display_var.set('-' + current)
    elif value == '%':
        try:
            result = float(current) / 100
            display_var.set(str(result))
        except:
            display_var.set('Error')
    elif value == '√':
        try:
            result = math.sqrt(float(current))
            display_var.set(str(result))
        except:
            display_var.set('Error')
    elif value == '^':
        display_var.set(current + '^')
    elif value == '=':
        try:
            # Validasi karakter yang diizinkan
            allowed = set('0123456789+-*/().% ')  # tanpa ^ karena sudah diganti
            expr = current.replace('^', '**').replace('x', '*')
            if not all(c in allowed or expr[expr.index(c):expr.index(c)+2] == '**' for c in expr):
                display_var.set('Error: karakter tidak valid')
                return
            result = eval(expr)
            display_var.set(str(result))
            history.append(f"{current} = {result}")
            update_history_box()
        except Exception as e:
            display_var.set('Error')
    else:
        display_var.set(current + value)

def main():
    global display_var, history_box
    root = tk.Tk()
    root.title("Kalkulator Matematika Kompleks")
    root.geometry("370x600")
    root.configure(bg="#222831")
    root.state('zoomed')  # Membuka aplikasi dalam mode fullscreen/maximized

    display_frame = tk.Frame(root, bg="#393e46")
    display_frame.pack(pady=15, fill='x')
    display_var = tk.StringVar()
    display = tk.Entry(display_frame, textvariable=display_var, font=("Consolas", 28), bd=0, bg="#393e46", fg="#eeeeee", justify='right')
    display.pack(ipady=20, fill='x')

    btns = [
        ['C', '⌫', '%', '/', '('],
        ['7', '8', '9', 'x', ')'],
        ['4', '5', '6', '-', ''],
        ['1', '2', '3', '+', ''],
        ['+/-', '0', '.', '=', ''],
        ['^', '√', '', '', '']
    ]
    btn_frame = tk.Frame(root, bg="#222831")
    btn_frame.pack()
    for r, row in enumerate(btns):
        for c, char in enumerate(row):
            if char:
                color = "#393e46"
                if char == '=':
                    color = "#00adb5"
                elif char == 'C':
                    color = "#f96d00"
                elif char in ['(', ')']:
                    color = "#6c63ff"
                fg = "#eeeeee" if char not in ['=', 'C', '(', ')'] else "white"
                tk.Button(btn_frame, text=char, width=5, height=2, font=("Arial", 20, "bold"),
                          bg=color, fg=fg, bd=0, relief='ridge',
                          command=lambda v=char: on_click(v)).grid(row=r, column=c, padx=6, pady=6)

    tk.Label(root, text="Riwayat", font=("Arial", 12, "bold"), bg="#222831", fg="#00adb5").pack(pady=5)
    history_box = tk.Listbox(root, width=30, height=6, font=("Consolas", 12), bg="#393e46", fg="#eeeeee", bd=0)
    history_box.pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()
