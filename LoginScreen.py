from tkinter import *
from paths import resource_path

class Login_Screen:
    def __init__(self, parent):
        super().__init__()
        self.Login_Screen = Toplevel(parent)
        self.Login_Screen.title("Password Manager Login")

        logo_path = resource_path("Assets/vault.png")
        self.logo = PhotoImage(file=logo_path)
        self.logo_label = Label(self.Login_Screen, image=self.logo)
        self.logo_label.grid(row=0, column=0, columnspan=3)

        self.login_label = Label(self.Login_Screen, text="Password")
        self.login_entry = Entry(self.Login_Screen, show='*')
        self.login_button = Button(self.Login_Screen, text="Login", command=self.login)
        self.login_label.grid(row=1, column=0)
        self.login_entry.grid(row=1, column =1)
        self.login_button.grid(row=2, column=0, columnspan=2)
        self.show_password_button = Button(self.Login_Screen, text="👁")
        self.show_password_button.grid(row=1, column=2)
        self.show_password_button.bind("<ButtonPress-1>", self.show_password)
        self.show_password_button.bind("<ButtonRelease-1>", self.hide_password)
        self.password=None

# make modal

        self.Login_Screen.grab_set()
        

    def login(self):
        self.password = self.login_entry.get()
        self.Login_Screen.destroy()

    def show_password(self, event):
        self.login_entry.config(show="")
    
    def hide_password(self, event):
        self.login_entry.config(show="*")


