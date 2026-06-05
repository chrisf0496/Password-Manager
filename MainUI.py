from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from AddAccount import AddAccount
from EditAccount import EditAccount
from Vault import Vault
import pyperclip
import time
import threading
from paths import resource_path

class MainUI:
    def __init__(self, root, vault):
        self.root = root
        for col in range(4):
            self.root.columnconfigure(col, weight=1)
        self.root.rowconfigure(4, weight=1)
        self.search_options = ["Website/Machine Name", "Username"]
        self.columns = ["Item", "Name", "Username", "Password", "Web Address", "Label", "Reveal"]
        self.label =[]

        logo_path_main = resource_path("Assets/vault2.png")
        self.logo = PhotoImage(file=logo_path_main)
        self.ui_build()
        self.vault = vault
        self.update_label_list()
        self.populate_table()
        self.labeloptions = ["Social", "Gaming", "Streaming", "Financial", "Shopping", "Computer/Machine", "Email", "Learning", "Jobs", "Medical"]
        
        


    def ui_build(self):

        #logo label
        self.logo_label = Label(self.root, image=self.logo)
        self.logo_label.grid(row=0, column=3, rowspan=3, sticky="NE")

        #Search function tools
        self.search_label = Label(self.root, text="Search")
        self.search_label.grid(row=0, column=0, sticky="W")
        self.search_selection = ttk.Combobox(self.root, value=self.search_options, state="readonly")
        self.search_selection.grid(row=1, column=0, sticky="W")
        self.search_entry = Entry(self.root)
        self.search_entry.grid(row=2, column=0, sticky="W")
        self.search_button = Button(self.root, text="Search", command=self.search)
        self.search_button.grid(row=3, column=0, sticky="W")
        

        #new account, edit buttons, remove
        self.create = Button(self.root, text="Add Account/Password", command=self.add_account)
        self.create.grid(row=1, column=2, sticky="W")
        self.edit = Button(self.root, text="Edit Account", command=self.edit_account)
        self.edit.grid(row=2, column=2, sticky="W")
        self.remove = Button(self.root, text="Remove Account", command=self.remove_account)
        self.remove.grid(row=3, column=3, sticky="E")
        
        #filter control functions
        self.filter_label = Label(self.root, text="Filter")
        self.filter_label.grid(row=0, column=1, sticky = "W")
        self.filter = ttk.Combobox(self.root, value=self.label)
        self.filter.grid(row=1, column=1, sticky = "W")
        self.clear_filter = Button(self.root, text="Clear Filters", command=self.clear_filters)
        self.clear_filter.grid(row=3, column=1, sticky = "W")
        self.filter_button = Button(self.root, text="Apply Filter", command=self.apply_filter)
        self.filter_button.grid(row=2, column=1, sticky="W")

        #displays the table of accounts
        table_frame = ttk.Frame(self.root)
        table_frame.grid(row=4, column=0, columnspan=4, sticky="NESW")

        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

        self.account_table = ttk.Treeview(table_frame, columns=self.columns, show="headings")
        self.account_table.bind("<Double-1>", self.on_row_double_click)

        self.account_table.grid(row=0, column=0, sticky ="NESW")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.account_table.yview)
        scrollbar.grid(row=0, column=1, sticky="NS")

        headings = ["Site or Machine", "Site Name or Machine Name", "Username", "Password", "Web Address", "Label", "Reveal"]

        for col, heading in zip(self.columns, headings):
            self.account_table.heading(col, text=heading)
            self.account_table.column(col, width=150)

        self.account_table.configure(yscrollcommand=scrollbar.set)

        self.account_table.bind("<Button-1>", self.reveal)


        #add account button functionality

    def add_account(self):
        account_window=AddAccount(self)
        

    def populate_table(self):
        self.account_table.delete(*self.account_table.get_children())

        for entry in self.vault.vault_data:
            real_password = entry["Password"]
            masked = "•" * len(real_password)
            
            self.account_table.insert(
                "",
                "end",
                values=(
                    entry["Type"],
                    entry["Site/Machine Name"],
                    entry["Username"],
                    masked,
                    entry["Web Address"],
                    entry["Label"],
                    "👁"
                ),
                tags=(entry["Password"],)
            )

    def edit_account(self):
        selected = self.account_table.selection()
        if not selected:
            return

        selected_item = selected[0]
        index = self.account_table.index(selected_item)
        entry = self.vault.vault_data[index]

        EditAccount(self, entry, index)
        

    def remove_account(self):
        selected = self.account_table.selection()
        if not selected:
            return
        selected_item = selected[0]
        index = self.account_table.index(selected_item)
        item_name = self.vault.vault_data[index]["Site/Machine Name"]
        confirm = messagebox.askyesno(title="Delete Confirm", message=f"Are you sure you want to delete {item_name} ?")

        if confirm == True:

            del self.vault.vault_data[index]
            self.vault.save_vault()
            self.populate_table()
            self.update_label_list()        
        
        return

    def search(self):
        search_column = self.search_selection.get()
        search_item = self.search_entry.get().lower()

        column_map = {
            "Website/Machine Name": "Site/Machine Name",
            "Username": "Username"
        }

        key = column_map.get(search_column)
        if not key:
            return
        
        results = [
            entry for entry in self.vault.vault_data if search_item in entry[key].lower()
        ]

        self.account_table.delete(*self.account_table.get_children())
        for entry in results:
            self.account_table.insert(
                "",
                "end",
                values=(
                    entry["Type"],
                    entry["Site/Machine Name"],
                    entry["Username"],
                    entry["Password"],
                    entry["Web Address"],
                    entry["Label"]
                )
            )

    def update_label_list(self):
        labels=sorted({entry["Label"] for entry in self.vault.vault_data})
        self.filter["values"] = labels

    def apply_filter(self):
        filter_by = self.filter.get()
        if not filter_by:
            return
        filtered = [
            entry for entry in self.vault.vault_data if entry["Label"] == filter_by
        ]

        self.account_table.delete(*self.account_table.get_children())
        for entry in filtered:
            self.account_table.insert(
                "",
                "end",
                values=(
                    entry["Type"],
                    entry["Site/Machine Name"],
                    entry["Username"],
                    entry["Password"],
                    entry["Web Address"],
                    entry["Label"]
                )
            )

    def clear_filters(self):
        self.filter.set("")
        self.populate_table()

    def copy_and_clear(self, password, delay=15):
        pyperclip.copy(password)

        def clear():
            time.sleep(delay)
            if pyperclip.paste() == password:
                pyperclip.copy("")

        threading.Thread(target=clear, daemon=True).start()



    def on_row_double_click(self, event):
        selection = self.account_table.selection()
        if not selection:
            return

        item_id = selection[0]
        values = self.account_table.item(item_id, "values")
        password = values[3]  # column index for Password

        self.copy_and_clear(password)


    def reveal(self, event):
        # Identify clicked region
        region = self.account_table.identify("region", event.x, event.y)
        if region != "cell":
            return

        row_id = self.account_table.identify_row(event.y)
        col_id = self.account_table.identify_column(event.x)

        # Reveal column is the LAST column (#7)
        if col_id != f"#{len(self.columns)}":
            return

        # Get real password from tag
        real_password = self.account_table.item(row_id, "tags")[0]
        current_values = list(self.account_table.item(row_id, "values"))
        current_display = current_values[3]  # password column

        if current_display.startswith("•"):
            # Currently hidden → reveal it
            current_values[3] = real_password
            current_values[-1] = "🙈"  # change icon
        else:
            # Currently shown → hide it
            current_values[3] = "•" * len(real_password)
            current_values[-1] = "👁"

        # Update row
        self.account_table.item(row_id, values=current_values)

    


