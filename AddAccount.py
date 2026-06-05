from tkinter import *
from tkinter import ttk
from tkinter import messagebox, simpledialog
from PasswordGenerator import PasswordGenerator
from PasswordScorer import PasswordScore
from Vault import Vault
import pyperclip
import threading
import time



class AddAccount:
    def __init__(self, parent):
        self.account_window = Toplevel(parent.root)
        self.account_window.title("Add Account")
        self.account_window.config(padx=10, pady=10)
        self.parent = parent
        self.vault = parent.vault
        
        

        #labels to tell user what to enter
        self.type_label = Label(self.account_window, text="Type")
        self.type_label.grid(row=0, column=0)
        self.wmname_label = Label(self.account_window, text="Website/Machine Name")
        self.wmname_label.grid(row=0, column=1)
        self.username_label = Label(self.account_window, text="Username/Email")
        self.username_label.grid(row=0, column=2)
        self.password_label = Label(self.account_window, text = "Password")
        self.password_label.grid(row=0, column=3)
        self.address_label = Label(self.account_window, text="Web Address")
        self.address_label.grid(row=0, column=4)
        self.label_label = Label(self.account_window, text="Label")
        self.label_label.grid(row=0, column=5)
    
        #entry
        self.type = ttk.Combobox(self.account_window, values=["Website", "Machine"], state="readonly")
        self.type.grid(row=1, column=0)
        self.wmname_entry = Entry(self.account_window)
        self.wmname_entry.grid(row=1, column=1)
        self.username_entry = Entry(self.account_window)
        self.username_entry.grid(row=1, column=2)
        self.password_entry = Entry(self.account_window)
        self.password_entry.grid(row=1, column=3)
        self.password_entry.bind("<KeyRelease>", self.score_password)
        self.password_entry.bind("<FocusOut>", self.on_password_focus_out)
        self.address_entry = Entry(self.account_window)
        self.address_entry.grid(row=1, column=4)
        self.label_entry = ttk.Combobox(self.account_window, values=self.parent.labeloptions, state="normal")
        self.label_entry.grid(row=1, column=5)

        #buttons
        self.generate = Button(self.account_window, text="Generate Random Password", command=self.generator)
        self.generate.grid(row=2, column=3)
        self.add = Button(self.account_window, text="Add Account", command=self.add_button)
        self.add.grid(row=4, column=2, columnspan=2)

        self.strength_label = Label(self.account_window, text="Password Strength: ")
        self.strength_label.grid(row=3, column=4)
        self.strength_color_label = Label(self.account_window, width=12, height = 1, bg="lightgray")
        self.strength_color_label.grid(row = 4, column=4)


        self.account_window.grab_set()

    def generator(self):
        while True:
            u_input = simpledialog.askstring(title="Maximum Password Length", prompt="What is the maximum password length allowed?")
            
            if u_input is None:
                return

            try:
                length = int(u_input)
                break
            except ValueError:
                messagebox.showinfo(title="Ooops", message="You entered and invalid entry. Please enter the maximum number of characters")
            
        if length > 3:        
            password=PasswordGenerator.generate(length)
            self.password_entry.delete(0, "end")
            self.password_entry.insert(0, password)
        
            
    
    def add_button(self):
        type = self.type.get()
        name = self.wmname_entry.get()
        user = self.username_entry.get()
        password = self.password_entry.get()
        address = self.address_entry.get()
        label = self.label_entry.get().strip()

        if len(label) < 2:
            messagebox.showerror("Invalid Label", "Label must be at least 2 characters.")
            return
        
        if label not in self.parent.labeloptions:
            self.parent.labeloptions.append(label)

        confirm = messagebox.askyesno(title="Confirm Information", message=f"Are all fields filled out properly\n {type, name, user, password, address, label} ?")

        if confirm == True:
            self.vault.add_entry(type, name, user, password, address, label)
            self.parent.update_label_list()
            self.parent.populate_table()
            self.account_window.destroy()
            self.copy_and_clear(password)

        return
    
    def copy_and_clear(self, password, delay=15):
        pyperclip.copy(password)

        def clear():
            time.sleep(delay)

            if pyperclip.paste() == password:
                pyperclip.copy('')
        
        threading.Thread(target=clear, daemon=True).start()

    def score_password(self, event=None):
        password = self.password_entry.get()
        username = self.username_entry.get()

        if not password:
            self.strength_label.config(text="Password Strength: ")
            return

        score, label, suggestions = PasswordScore.evaluate(password, username)

        # Update the label text
        self.strength_label.config(text=f"Password Strength: {label}")

        if label == "Weak":
            self.strength_color_label.config(bg="red")
        elif label == "Okay":
            self.strength_color_label.config(bg="yellow")
        elif label == "Strong":
            self.strength_color_label.config(bg="green")

    def on_password_focus_out(self, event):
        password = self.password_entry.get()
        suggestions = self.get_password_suggestions(password)
        if suggestions:
            self.show_suggestion_window(suggestions)

    def get_password_suggestions(self, pwd):
        suggestions = []
        if len(pwd) < 12:
            suggestions.append("Increase password length to at least 12 characters.")
        if pwd.islower() or pwd.isupper():
            suggestions.append("Use a mix of uppercase and lowercase letters.")
        if not any(c.isdigit() for c in pwd):
            suggestions.append("Add at least one number.")
        if not any(c in "!@#$%^&*()-_=+[]{};:,.<>?/\\|" for c in pwd):
            suggestions.append("Include at least one special character.")
        return suggestions

    def show_suggestion_window(self, suggestions):
        win = Toplevel(self.account_window)
        win.title("Password Suggestions")
        win.geometry("350x250")
        win.resizable(False, False)

        ttk.Label(
            win,
            text="Suggestions to improve your password:",
            font=("Segoe UI", 11, "bold")
        ).pack(pady=10)

        frame = ttk.Frame(win)
        frame.pack(fill="both", expand=True, padx=10)

        for s in suggestions:
            ttk.Label(
                frame,
                text=f"• {s}",
                wraplength=320,
                justify="left"
            ).pack(anchor="w", pady=2)

        ttk.Button(win, text="Close", command=win.destroy).pack(pady=10)