
from tkinter import *
from tkinter.ttk import Combobox, Style
import requests

root = Tk()
root.title("Live Currency Converter")
root.geometry("900x650+300+30")
root.resizable(False, False)
root.configure(bg="#EAF3F8")

f = ("Arial", 20)
fh = ("Arial", 30, "bold")

# Combobox style
style = Style()
style.configure(
    "TCombobox",
    font=f,
    padding=8,
    fieldbackground="#F1F6FA"
)

root.option_add("*TCombobox*Listbox.font", f)


# Main frame
frame = Frame(root, bg="white", padx=40, pady=30)
frame.pack(expand=True)


# Header
lab_header = Label(
    frame,
    text="Live Currency Converter",
    font=fh,
    bg="white",
    fg="#163A5F"
)
lab_header.grid(row=0, column=0, columnspan=2, pady=25)


# Amount
lab_amt = Label(
    frame,
    text="Enter Amount",
    font=f,
    bg="white",
    fg="#34495E"
)
lab_amt.grid(row=1, column=0, padx=15, pady=15, sticky="w")

ent_amt = Entry(
    frame,
    font=f,
    width=18,
    bg="#F1F6FA",
    fg="#222222",
    relief="solid",
    bd=1
)
ent_amt.grid(row=1, column=1, padx=15, pady=15)


# Source Currency
lab_src = Label(
    frame,
    text="From Currency",
    font=f,
    bg="white",
    fg="#34495E"
)
lab_src.grid(row=2, column=0, padx=15, pady=15, sticky="w")

cb_src = Combobox(
    frame,
    font=f,
    width=16,
    state="readonly"
)
cb_src["values"] = ("USD", "INR", "GBP", "EUR", "SGD")
cb_src.set("USD")
cb_src.grid(row=2, column=1, padx=15, pady=15)


# Destination Currency
lab_dest = Label(
    frame,
    text="To Currency",
    font=f,
    bg="white",
    fg="#34495E"
)
lab_dest.grid(row=3, column=0, padx=15, pady=15, sticky="w")

cb_dest = Combobox(
    frame,
    font=f,
    width=16,
    state="readonly"
)
cb_dest["values"] = ("USD", "INR", "GBP", "EUR", "SGD")
cb_dest.set("INR")
cb_dest.grid(row=3, column=1, padx=15, pady=15)


# Find currency value
def find():
    try:
        amt = float(ent_amt.get())
    except ValueError:
        lab_msg.configure(
            text="Amount must be a number",
            fg="red"
        )
        return

    if amt <= 0:
        lab_msg.configure(
            text="Amount must be greater than zero",
            fg="red"
        )
        return

    try:
        src = cb_src.get()
        dest = cb_dest.get()

        url = "https://api.exchangerate-api.com/v4/latest/" + src

        res = requests.get(url, timeout=10)

        if res.status_code == 200:
            data = res.json()
            RATE = data["rates"][dest]

            famt = amt * RATE

            msg = (
                str(amt) + " " + src +
                " = " + str(round(famt, 2)) + " " + dest
            )

            lab_msg.configure(text=msg, fg="#16803C")

        else:
            msg = "Status code issue: " + str(res.status_code)
            lab_msg.configure(text=msg, fg="red")

    except Exception as e:
        msg = "Issue: " + str(e)
        lab_msg.configure(text=msg, fg="red")


# Swap currencies
def swap():
    src = cb_src.get()
    dest = cb_dest.get()

    cb_src.set(dest)
    cb_dest.set(src)


# Buttons
btn_find = Button(
    frame,
    text="Convert Currency",
    font=f,
    command=find,
    bg="#2878B5",
    fg="white",
    activebackground="#163A5F",
    activeforeground="white",
    relief="flat",
    padx=20,
    pady=8,
    cursor="hand2"
)
btn_find.grid(row=4, column=0, padx=15, pady=25)

btn_swap = Button(
    frame,
    text="Swap",
    font=f,
    command=swap,
    bg="#34495E",
    fg="white",
    activebackground="#163A5F",
    activeforeground="white",
    relief="flat",
    padx=30,
    pady=8,
    cursor="hand2"
)
btn_swap.grid(row=4, column=1, padx=15, pady=25)


# Result
lab_msg = Label(
    frame,
    text="",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="#16803C",
    wraplength=600
)
lab_msg.grid(row=5, column=0, columnspan=2, pady=20)


root.mainloop()
