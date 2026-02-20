import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Student Management System")
window.geometry("1000x700")
window.config(bg="#d9d9d9")  




def addData():

    n = nameBox.get()
    a = ageBox.get()
    c = courseBox.get()
    g = genderValue.get()

    if n == "" or a == "" or c == "" or g == "":
        msgLabel.config(text="All fields are required")
    else:
        text = n + " | Age: " + a + " | Course: " + c + " | Gender: " + g
        listBox.insert(tk.END, text)

        nameBox.delete(0, tk.END)
        ageBox.delete(0, tk.END)
        courseBox.delete(0, tk.END)
        genderValue.set("")
        msgLabel.config(text="")


def deleteData():

    selectedItem = listBox.curselection()

    if selectedItem == ():
        messagebox.showwarning("Warning", "Select any data before deleting")
    else:
        listBox.delete(selectedItem)




title = tk.Label(window, text="Student Management System",
                 font=("Arial", 20,"bold"), bg="#d9d9d9")
title.pack(pady=30)



formFrame = tk.Frame(window, bg="#d9d9d9")
formFrame.pack()



nameLabel = tk.Label(formFrame, text="Name", bg="#d9d9d9")
nameLabel.grid(row=0, column=0, pady=8, sticky="e")

nameBox = tk.Entry(formFrame, width=30)
nameBox.grid(row=0, column=1, pady=8)



ageLabel = tk.Label(formFrame, text="Age", bg="#d9d9d9")
ageLabel.grid(row=1, column=0, pady=8, sticky="e")

ageBox = tk.Entry(formFrame, width=30)
ageBox.grid(row=1, column=1, pady=8)



courseLabel = tk.Label(formFrame, text="Course", bg="#d9d9d9")
courseLabel.grid(row=2, column=0, pady=8, sticky="e")

courseBox = tk.Entry(formFrame, width=30)
courseBox.grid(row=2, column=1, pady=8)




genderLabel = tk.Label(formFrame, text="Gender", bg="#d9d9d9")
genderLabel.grid(row=3, column=0, pady=8, sticky="e")

genderValue = tk.StringVar(value="")   

maleBtn = tk.Radiobutton(formFrame, text="Male",
                         variable=genderValue, value="Male",
                         bg="#d9d9d9")
maleBtn.grid(row=3, column=1, sticky="w")

femaleBtn = tk.Radiobutton(formFrame, text="Female",
                           variable=genderValue, value="Female",
                           bg="#d9d9d9")
femaleBtn.grid(row=3, column=2, sticky="w")



addBtn = tk.Button(formFrame, text="Add Student",
                   command=addData)
addBtn.grid(row=5, column=1, pady=5)



msgLabel = tk.Label(window, text="", fg="red", bg="#d9d9d9")
msgLabel.pack()



listBox = tk.Listbox(window, width=230, height=23)
listBox.pack(pady=40)




deleteBtn = tk.Button(window, text="Delete Selected",
                      command=deleteData)
deleteBtn.pack(pady=10)


window.mainloop()