from tkinter import *
from tkinter import messagebox
from MainUI import *
from LoginScreen import *
from CreateLogin import *
from Vault import *

#-------------Main UI---------------#
root = Tk()
root.title("Password Manager")
root.config(padx=20, pady=20)
root.withdraw()
vault = Vault()



#-----------Login Functions----------#

def login_password_creation(root):
    password_create = CreateLoginUI(root)
    root.wait_window(password_create.Screen)
    password = password_create.password
    vault.create_login(password)
    

def login(root):
    while True:
        login_window = Login_Screen(root)
        root.wait_window(login_window.Login_Screen)
        login_password = login_window.password

        if vault.login(login_password) == True:
            vault.load_vault()
            root.deiconify()
            app = MainUI(root, vault)
            break
        else:
            messagebox.showinfo(title="LOGIN FAILED", message="Login Failed. Password is wrong.")

##-------------Main Code------------#

if not vault.master_exist():
    login_password_creation(root)

login(root)
    














root.mainloop()