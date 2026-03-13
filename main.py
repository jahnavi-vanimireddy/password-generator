import customtkinter as ctk
import pyperclip

from password_generator import generate_password
from utils import check_strength

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Password Generator")
app.geometry("500x550")


def generate():

    length = int(length_slider.get())

    password = generate_password(
        length,
        upper_var.get(),
        digit_var.get(),
        symbol_var.get()
    )

    password_entry.delete(0, "end")
    password_entry.insert(0, password)

    strength = check_strength(password)

    if strength == "Weak":
        strength_label.configure(text=f"Strength: {strength}", text_color="red")
    elif strength == "Medium":
        strength_label.configure(text=f"Strength: {strength}", text_color="orange")
    else:
        strength_label.configure(text=f"Strength: {strength}", text_color="green")


def copy_password():

    password = password_entry.get()
    pyperclip.copy(password)


def toggle_password():

    if password_entry.cget("show") == "*":
        password_entry.configure(show="")
    else:
        password_entry.configure(show="*")


def save_password():

    password = password_entry.get()

    with open("saved_passwords.txt", "a") as file:
        file.write(password + "\n")


title = ctk.CTkLabel(app, text="Password Generator", font=("Arial", 28))
title.pack(pady=20)

length_label = ctk.CTkLabel(app, text="Password Length")
length_label.pack()

length_slider = ctk.CTkSlider(app, from_=6, to=32)
length_slider.set(12)
length_slider.pack(pady=10)


upper_var = ctk.BooleanVar()
digit_var = ctk.BooleanVar()
symbol_var = ctk.BooleanVar()

upper_check = ctk.CTkCheckBox(app, text="Include Uppercase", variable=upper_var)
upper_check.pack(pady=5)

digit_check = ctk.CTkCheckBox(app, text="Include Numbers", variable=digit_var)
digit_check.pack(pady=5)

symbol_check = ctk.CTkCheckBox(app, text="Include Symbols", variable=symbol_var)
symbol_check.pack(pady=5)


generate_button = ctk.CTkButton(app, text="Generate Password", command=generate)
generate_button.pack(pady=15)


password_entry = ctk.CTkEntry(app, width=300, show="*")
password_entry.pack(pady=10)


toggle_button = ctk.CTkButton(app, text="Show / Hide Password", command=toggle_password)
toggle_button.pack(pady=5)


copy_button = ctk.CTkButton(app, text="Copy Password", command=copy_password)
copy_button.pack(pady=5)


save_button = ctk.CTkButton(app, text="Save Password", command=save_password)
save_button.pack(pady=5)


strength_label = ctk.CTkLabel(app, text="Strength:")
strength_label.pack(pady=10)


app.mainloop()