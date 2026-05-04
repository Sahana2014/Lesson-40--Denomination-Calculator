# Password Strength Checker App
# Write a Python program to create an application that accepts a password from the user and displays its strength based on the length of the password using the Python Tkinter library.
# 1. Window size - width = 400, height=400
# 2. Set title - Password Strength Checker App
# 3. If the password length is less than or equal to 5, the strength will be Weak. If the password length is between 6 to 8, strength will be Medium. If the length is greater than 8, then strength is Strong. If the length is greater than 12, strength will be Very Strong. Display all these strengths in the following colors respectively - (Red, Yellow, Light Green, Dark Green)

from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Password Strength Checker App")
root.configure(bg="light blue")
root.geometry("650x400")

# Load an image 
upload = Image.open("pass_img.jpg")
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)

label = Label(root, image=image, bg="light blue")
label.place(x=180, y=20)

label1 = Label(
    root,
    text="Hey User! Welcome to Password Strength Checker Application.",
    bg="light blue",
)
label1.place(relx=0.5, y=340, anchor=CENTER)


def msg():
    MsgBox = messagebox.showinfo(
        "Alert",
        "Do you want to check your password strength?"
    )
    if MsgBox == "ok":
        topwin()
        
button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg="brown",
    fg="white"
)
button1.place(x=260, y=360)


def topwin():
    top = Toplevel()
    top.title("Password Strength Checker")
    top.configure(bg="light grey")
    top.geometry("600x350+50+50")
    
    label = Label(top, text="Enter your password", bg="light grey")
    entry = Entry(top, show="*")
    
    lbl = Label(
        top,
        text="Password Strength:",
        bg="light grey"
    )
    
    result_label = Label(top, text="", font=("Arial", 14), bg="light grey")
    
    def check_strength():
        password = entry.get()
        length = len(password)
        
        if length <= 5:
            strength = "Weak"
            color = "red"
        elif 6 <= length <= 8:
            strength = "Medium"
            color = "yellow"
        elif 9 <= length <= 12:
            strength = "Strong"
            color = "light green"
        else:
            strength = "Very Strong"
            color = "dark green"
        
        result_label.config(text=strength, fg=color)
    
    btn = Button(
        top,
        text="Check Strength",
        command=check_strength,
        bg="brown",
        fg="white"
    )
    
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)
    
    lbl.place(x=230, y=170)
    result_label.place(x=230, y=200)
    
    top.mainloop()
    
root.mainloop()
