from tkinter import *

window = Tk()
window.title("Interest calculator app")
window.geometry("400x400")
window.config(bg="lightblue")

def calculate_interest():
    principal = float(principal_entry.get())
    rate = float(rate_entry.get())
    time = float(time_entry.get())
    simple_interest = (principal * rate * time) / 100
    result_label.config(text=f"Simple Interest: {simple_interest}")
    compound_interest = principal * ((1 + rate / 100) ** time) - principal
    result_label2.config(text=f"Compound Interest: {compound_interest}")

label = Label(window, text="Interest Calculator", bg="lightblue", font=("Arial", 16))
label.pack(pady=10)
principal_label = Label(window, text="Enter Principal Amount:", bg="lightblue")
principal_label.pack()
principal_entry = Entry(window)
principal_entry.pack()

rate_label = Label(window, text="Enter Rate of Interest:", bg="lightblue")
rate_label.pack()
rate_entry = Entry(window)
rate_entry.pack()

time_label = Label(window, text="Enter Time (in years):", bg="lightblue")
time_label.pack()
time_entry = Entry(window)
time_entry.pack()

calculate_button = Button(window, text="Calculate", command=calculate_interest)
calculate_button.pack(pady=10)

result_label = Label(window, text="", bg="lightblue", font=("Arial", 12))
result_label.pack()
result_label2 = Label(window, text="", bg="lightblue", font=("Arial", 12))
result_label2.pack()
window.mainloop()