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
        self.label.grid(row=0, column=0, columnspan=2, padx=(20), pady=(100, 30),sticky = "ew")
        self.Fname = customtkinter.CTkEntry(master=self,
                                       placeholder_text="First Name",
                                       height=35,
                                       border_width=2,
                                       corner_radius=10)
        self.Fname.grid(row=1, column=0, padx=(150,5), pady=2, sticky="ew")
        #
        self.Lname = customtkinter.CTkEntry(master=self,
                                        placeholder_text="Last Name",
                                        height=35,
                                        border_width=2,
                                        corner_radius=10)
        self.Lname.grid(row=1, column=1, padx=(5,150), pady=2, sticky="ew")


        #
        self.mail = customtkinter.CTkEntry(master=self,
                                        placeholder_text="Enter Mail",
                                        height=35,
                                        border_width=2,
                                        corner_radius=10)
        self.mail.grid(row=2, column=0, columnspan=2, padx=150, pady=(10,10), sticky="ew")

        self.chose_file = customtkinter.CTkButton(master=self,
                                                height=35,
                                                border_width=0,
                                                corner_radius=8,
                                                text="Choose File",
                                                fg_color="#10a37f",
                                                command=self.select_image_file,
                                                text_color="#000000",
                                                font=("", 15)
                                                )
        self.chose_file.grid(row=3, column=0, padx=(150,5), pady=(0,10), sticky="ew")

        # text_var = tkinter.StringVar(value="CTkLabel")

        self.chosen_file = customtkinter.CTkEntry(master=self,
                                       placeholder_text="CTkEntry",
                                       width=120,
                                       height=25,
                                       border_width=2,
                                       corner_radius=10)
        self.chosen_file.grid(row=3, column=1, padx=(5,150), pady=(0,10), sticky="ew")




        #
        self.password = customtkinter.CTkEntry(master=self,
                                        placeholder_text="Password",
                                        height=35,
                                        border_width=2,
                                        corner_radius=10)
        self.password.grid(row=4, column=0, padx=(150,5), pady=(0,10), sticky="ew")

        self.entry4 = customtkinter.CTkEntry(master=self,
                                        placeholder_text="Confirm",
                                        height=35,
                                        border_width=2,
                                        corner_radius=10)
        self.entry4.grid(row=4, column=1, padx=(5,150), pady=(0,10), sticky="ew")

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
        self.continue_button.grid(row=5, column=0, columnspan=2, padx=150, pady=(20,100), sticky="ew")
    def submit_form(self):
        nikname = self.Fname.get()
        name = self.Lname.get()
        email = self.mail.get()
        image_path = self.chosen_file.get()
        password = self.password.get()
    

        dir = 'image'
        if not os.path.exists(dir):
            os.mkdir(dir)

        for f in os.listdir(dir):
            os.remove(os.path.join(dir, f))

        im1 = Image.open(image_path)
        im1 = im1.save('image/user.png','PNG')

        direct  = {
           "FNmae" : nikname,
            "LName":name,
            "email":email,
            "password":password,
            "imagepath":image_path
        }
    # list = [email,password,name,image_path]
        json_str = json.dumps(direct)

        list = email+" "+password+" "+name+" "+image_path
        with open('info.json', 'w') as f:
            f.write(json_str)
        messagebox.showinfo("Message", "Registration Sucessful")
        import FirstPage


    def select_image_file(self):
        filetypes = (("JPEG files", "*.jpg"), ("PNG files", "*.png"), ("All files", "*.*"))
        filename = filedialog.askopenfilename(title="Select Image File", filetypes=filetypes)
        self.chosen_file.configure(state="normal")
        self.chosen_file.delete(0, END)
        self.chosen_file.insert(0, filename)
        self.chosen_file.configure(filename)
class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("1200x700")
        self.grid_rowconfigure(0, weight=1)  # configure grid system
        self.grid_columnconfigure(0, weight=1)
        self.my_frame = MyFrame(master=self,width=800, height=750)
        self.my_frame.grid(row=0, column=0, padx=20, pady=20)
        self.resizable(0,0)


app = App()
app.mainloop()