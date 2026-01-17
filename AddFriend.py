import json
import os
import re
import tkinter
from tkinter import filedialog, END, messagebox
from PIL import Image
import customtkinter


class MyFrame(customtkinter.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        text_var1 = tkinter.StringVar(value="Add a friend")

        self.label = customtkinter.CTkLabel(master=self,
                                            textvariable=text_var1,
                                            width=800,
                                            height=25,
                                            corner_radius=10,
                                            font=("bold", 30))
        self.label.grid(row=0, column=0, columnspan=2, padx=(20), pady=(100, 30), sticky="ew")
        self.Fname = customtkinter.CTkEntry(master=self,
                                            placeholder_text="Nick Name",
                                            height=35,
                                            border_width=2,
                                            corner_radius=10)
        self.Fname.grid(row=1, column=0, padx=(150, 5), pady=2, sticky="ew")
        #
        self.Lname = customtkinter.CTkEntry(master=self,
                                            placeholder_text="Full Name (saved for whatsapp)",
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

        self.no = customtkinter.CTkEntry(master=self,
                                         placeholder_text="Enter Phone no",
                                         height=35,
                                         border_width=2,
                                         corner_radius=10)
        self.no.grid(row=3, column=0, columnspan=2, padx=150, pady=(10, 10), sticky="ew")

        # self.label2 = customtkinter.CTkLabel(master=self,
        #                                      text="...............",
        #                                      width=800,
        #                                      height=25,
        #                                      corner_radius=10,
        #                                      font=("bold", 30))
        # self.label2.grid(row=4, column=1, padx=(5, 150), pady=(0, 10), sticky="ew")

        # self.chose_file = customtkinter.CTkButton(master=self,
        #                                           height=35,
        #                                           border_width=0,
        #                                           corner_radius=8,
        #                                           text="Choose File",
        #                                           fg_color="#10a37f",
        #                                           command=self.select_image_file,
        #                                           text_color="#000000",
        #                                           font=("", 15)
        #                                           )
        # self.chose_file.grid(row=3, column=0, padx=(150, 5), pady=(0, 10), sticky="ew")

        # text_var = tkinter.StringVar(value="CTkLabel")

        # self.chosen_file = customtkinter.CTkEntry(master=self,
        #                                           placeholder_text="CTkEntry",
        #                                           width=120,
        #                                           height=25,
        #                                           border_width=2,
        #                                           corner_radius=10)
        # self.chosen_file.grid(row=3, column=1, padx=(5, 150), pady=(0, 10), sticky="ew")

        #
        # self.password = customtkinter.CTkEntry(master=self,
        #                                        placeholder_text="Password",
        #                                        height=35,
        #                                        border_width=2,
        #                                        corner_radius=10)
        # self.password.grid(row=4, column=0, padx=(150, 5), pady=(0, 10), sticky="ew")
        #
        # self.entry4 = customtkinter.CTkEntry(master=self,
        #                                      placeholder_text="Confirm",
        #                                      height=35,
        #                                      border_width=2,
        #                                      corner_radius=10)
        # self.entry4.grid(row=4, column=1, padx=(5, 150), pady=(0, 10), sticky="ew")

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
        nikname = self.Fname.get()
        name = self.Lname.get()
        email = self.mail.get()
        phone_no = self.no.get()

        if nikname == '' or name == '' or email == '' or phone_no == '':
            return
        # n = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '~', '!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
        # #      '_', ]
        # regex = re.compile('[@_!#$%^&*()<>?/\|}{~:]')
        #
        # # Pass the string in search
        # # method of regex object.
        # if regex.search(nikname) == None:
        #     print("String is accepted")
        # else:
        #     print("String is not accepted.")

        friend = dict(person=nikname, name=name, phone_no=phone_no, email=email)
        print(friend)
        # with open('sample.json', 'r') as openfile:
        #     # Reading from json file
        #     json_object = json.load(openfile)
        # with open('DataBase/contacts.json', 'r') as jd:
        #     x = json.loads(jd)
        #     cont = x['contacts']
        with open('DataBase/contacts.json', 'r') as jd:
            x = json.load(jd)
            x = x['contacts']
            x.append(friend)
            y = {'contacts': [x][0]}
            # print(y['contacts'])
            print(y, '\n\n%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%')
            # exit(0)

        # with open('DataBase/contacts.json', 'r') as f:
        #     x = json.load(f)
        #     print(type(x))
        #     x.update(friend)
        # with open('DataBase/contacts.json', 'w') as f2:
        #     f2.write(json.dumps(y, indent=True))
        json_object = json.dumps(y, indent=4)

        # Writing to sample.json
        with open('DataBase/contacts.json', "w") as outfile:
            outfile.write(json_object)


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
