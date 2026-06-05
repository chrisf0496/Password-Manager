from tkinter import *
from tkinter import messagebox
from CharacterLibrary import *

class CreateLoginUI():
    def __init__(self, parent):
        self.Screen = Toplevel(parent)
        self.Screen.title("Create Login Password")
        self.label = Label(self.Screen, text="Create a password with the following requirements:\n 8 Characters Long \n Upper Case Alphabet \n Lower Case Alphabet \n Numeric \n Special character")
        self.entry = Entry(self.Screen)
        self.button = Button(self.Screen, text="Create Password", command=self.password_entry)
        self.label.grid(row=0, column=0, columnspan=2)
        self.entry.grid(row=1, column=0)
        self.button.grid(row=1, column=1)
        self.password = None



    def password_entry(self):
        password_string = self.entry.get()
        password_list = [char for char in password_string]
        upper = FALSE
        lower = FALSE
        numeric = FALSE
        special = FALSE
        plength = FALSE


#checks againt the character library to make sure all requirements are met
        for char in password_list:
            if char in upper_case:
                upper = TRUE
            elif char in lower_case:
                lower = TRUE
            elif char in numerical:
                numeric = TRUE
            elif char in special_char:
                special = TRUE
        if len(password_string) >= 8:
            plength = TRUE
        
        if upper == FALSE or lower == FALSE or numeric == FALSE or special == FALSE or plength == FALSE:
            messagebox.showinfo(title="Error", message="Your password is missing one or more of the requirments. Please adjust to fill all requirements")
        else:
            self.password = password_string
            self.Screen.destroy()






        