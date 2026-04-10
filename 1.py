import tkinter as tk
import os
 
root = tk.Tk()
root.title("Калькулятор")
 
left = tk.Frame(root)
left.pack(side="left", padx=10, pady=10)
 
right = tk.Frame(root)
right.pack(side="right", padx=10, pady=10)
 
display = tk.Entry(left, font=("Arial", 18), justify="right")
display.grid(row=0, column=0, columnspan=4, sticky="we", padx=5, pady=5)
 
def press(v):
    display.insert(tk.END, v)
 
def calculate():
    try:
        result = str(eval(display.get()))
        display.delete(0, tk.END)
        display.insert(0, result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Ошибка")
 
def clear():
    display.delete(0, tk.END)
 
buttons = [
    ("7",1,0),("8",1,1),("9",1,2),("+",1,3),
    ("4",2,0),("5",2,1),("6",2,2),("-",2,3),
    ("1",3,0),("2",3,1),("3",3,2),("*",3,3),
    ("0",4,0),(".",4,1),("C",4,2),("/",4,3),
]
 
for txt, r, c in buttons:
    cmd = clear if txt == "C" else lambda v=txt: press(v)
    tk.Button(left, text=txt, width=5, height=2, command=cmd).grid(row=r, column=c, padx=2, pady=2)
 
tk.Button(left, text="=", width=23, height=2, command=calculate).grid(row=5, column=0, columnspan=4, padx=2, pady=2)
 
label = tk.Label(left, text="Введите код:")
label.grid(row=6, column=0, columnspan=4, pady=(10,0))
 
entry = tk.Entry(left)
entry.grid(row=7, column=0, columnspan=3, sticky="we", padx=5)
 
action = tk.StringVar(value="close")
 
tk.Radiobutton(left, text="Закрыть программу", variable=action, value="close").grid(row=8, column=0, columnspan=4, sticky="w", padx=5)
tk.Radiobutton(left, text="Выключить ПК", variable=action, value="shutdown").grid(row=9, column=0, columnspan=4, sticky="w", padx=5)
 
def check():
    if entry.get() == "yorenov":
        if action.get() == "shutdown":
            os.system("shutdown /s /t 0")
        else:
            root.destroy()
 
btn = tk.Button(left, text="OK", command=check)
btn.grid(row=7, column=3, padx=5, pady=5)
 
canvas = tk.Canvas(right, width=300, height=300, bg="white", cursor="crosshair")
canvas.pack()
 
tk.Button(right, text="Очистить", command=lambda: canvas.delete("all")).pack(pady=5)
 
last = [None, None]
 
def start(e):
    last[0], last[1] = e.x, e.y
 
def draw(e):
    if last[0] is not None:
        canvas.create_line(last[0], last[1], e.x, e.y, width=2)
        last[0], last[1] = e.x, e.y
 
def stop(e):
    last[0], last[1] = None, None
 
canvas.bind("<Button-1>", start)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", stop)
 
root.mainloop()