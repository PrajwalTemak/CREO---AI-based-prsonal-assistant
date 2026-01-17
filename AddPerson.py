import json
import os
import tkinter
from tkinter import filedialog, END, messagebox

from PIL import Image
import customtkinter


class MyFrame(customtkinter.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        text_var1 = tkinter.StringVar(value="Create your Account")

        self.label = customtkinter.CTkLabel(master=self,
                                            textvariable=text_var1,
                                            width=800,
                                            height=25,
                                            corner_radius=10,
                                            font=("bold", 30))
        self.label.grid(row=0, column=0, columnspan=2, padx=(20), pady=(100, 30), sticky="ew")
        self.Fname = customtkinter.CTkEntry(master=self,
                                            placeholder_text="First Name",
                                            height=35,
                                            border_width=2,
                                            corner_radius=10)
        self.Fname.grid(row=1, column=0, padx=(150, 5), pady=2, sticky="ew")
        #
        self.Lname = customtkinter.CTkEntry(master=self,
                                            placeholder_text="Last Name",
                                            height=35,
                                            border_width=2,
                                            corner_radius=10)
        self.Lname.grid(row=1, column=1, padx=(5, 150), pady=2, sticky="ew")

        #
        self.mail = customtkinter.CTkEntry(master=self,
                                           placeholder_text="Enter Mail",
                                           height=35,
                                           border_width=2,
                                           corner_radius=10)
        self.mail.grid(row=2, column=0, columnspan=2, padx=150, pady=(10, 10), sticky="ew")

        self.number = customtkinter.CTkEntry(master=self,
                                               placeholder_text="Mobile Number",
                                               height=35,
                                               border_width=2,
                                               corner_radius=10)
        self.number.grid(row=3, column=0, padx=(150, 5), pady=(0, 10), sticky="ew")

        self.nick_name = customtkinter.CTkEntry(master=self,
                                             placeholder_text="Nick Name",
                                             height=35,
                                             border_width=2,
                                             corner_radius=10)
        self.nick_name.grid(row=3, column=1, padx=(5, 150), pady=(0, 10), sticky="ew")

        self.continue_button = customtkinter.CTkButton(master=self,
                                                       height=35,
                                                       border_width=0,
                                                       corner_radius=8,
                                                       text="Continue",
                                                       fg_color="#10a37f",
                                                       command=self.submit_form,
                                                       text_color="#000000",
                                                       font=("", 20)
                                                       )
        self.continue_button.grid(row=5, column=0, columnspan=2, padx=150, pady=(20, 100), sticky="ew")

    def submit_form(self):
        FNmae = self.Fname.get()
        LName = self.Lname.get()
        email = self.mail.get()
        mo_no = self.number.get()
        nick_name = self.nick_name.get()



        direct = {
            "FNmae": FNmae,
            "LName": LName,
            "Email": email,
            "Mo-NO": mo_no,
            "Nick_Nmae": nick_name
        }

        json_str = json.dumps(direct)


        with open('contacts.json', 'a') as f:
            f.write(json_str)
        messagebox.showinfo("Message", "Person added sucessfully")


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("1200x700")
        self.grid_rowconfigure(0, weight=1)  # configure grid system
        self.grid_columnconfigure(0, weight=1)
        self.my_frame = MyFrame(master=self, width=800, height=750)
        self.my_frame.grid(row=0, column=0, padx=20, pady=20)
        self.resizable(0, 0)


app = App()
app.mainloop()
