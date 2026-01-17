import tkinter

import customtkinter


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("1200x700")
        self.grid_rowconfigure(0, weight=1)  # configure grid system
        self.grid_columnconfigure(0, weight=1)

        # text_var = tkinter.StringVar(value="  Sign In")

        self.label = customtkinter.CTkLabel(master=self,
                                            text="  Sign In",
                                            width=500,
                                            height=25,
                                            corner_radius=8,
                                            font=("", 16))
        self.label.place(relx=0.5, rely=0.41, anchor=tkinter.CENTER)

        self.label = customtkinter.CTkLabel(master=self,
                                            text="Log in with your Creo account to continue",
                                            width=500,

                                            height=25,
                                            corner_radius=8,
                                            font=("bold", 16))
        self.label.place(relx=0.5, rely=0.45, anchor=tkinter.CENTER)

        # Create the "log in" button
        # login_button = tk.Button(button_frame, text="Log In", font=("Arial", 13), bg="#10a37f", fg="#FFFFFF", activebackground="#696969", width=7, relief="groove")
        # login_button.pack(side="left", padx=10)

        self.login_button = customtkinter.CTkButton(master=self,
                                                    width=60,
                                                    height=32,
                                                    border_width=0,
                                                    corner_radius=8,
                                                    command=self.gotoLogin,
                                                    text="Log In",
                                                    fg_color="#10a37f"
                                                    )
        self.login_button.place(relx=0.455, rely=0.49)

        # Create the "sign up" button
        # signup_button = tk.Button(button_frame, text="Sign Up", font=("Arial", 13), bg="#10a37f", fg="#FFFFFF", activebackground="#696969", width=7,relief="groove")
        # signup_button.pack(side="left", padx=10)
        self.signup_button = customtkinter.CTkButton(master=self,
                                                     width=60,
                                                     height=32,
                                                     border_width=0,
                                                     corner_radius=8,
                                                     text="Sign Up",
                                                     command=self.gotoRegistration,
                                                     fg_color="#10a37f"
                                                     )
        self.signup_button.place(relx=0.51, rely=0.49)
        # self.resizable(0,0)

    def gotoLogin(self):
        self.destroy()
        import Login_page

    def gotoRegistration(self):
        self.destroy()
        import Registration


app = App()
app.mainloop()
