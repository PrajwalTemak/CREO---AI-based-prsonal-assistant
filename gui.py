import os
import tkinter
import tkinter.messagebox
from time import sleep
# import Features.ardiuno
import customtkinter
from PIL import Image, ImageTk
from itertools import count, cycle

import threading

from Features.Fun1 import user_input, user_output
from Features.gesture import start_gesture_detection
from chat import main_exe

customtkinter.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
customtkinter.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

# label = None


def add_friend():
    import AddFriend

class ImageLabel(customtkinter.CTkLabel):
    """
    A Label that displays images, and plays them if they are gifs
    :im: A PIL Image instance or a string filename
    """

    def load(self, im):
        if isinstance(im, str):
            im = Image.open(im)
        frames = []

        try:
            for i in count(1):
                # this is for adjust it accordingly 250 250
                resized_im = im.copy().resize((350, 300), Image.ANTIALIAS)
                frames.append(ImageTk.PhotoImage(resized_im))
                im.seek(i)
        except EOFError:
            pass
        self.frames = cycle(frames)

        try:
            self.delay = im.info['duration']
        except:
            self.delay = 100

        if len(frames) == 1:
            self.config(image=next(self.frames))
        else:
            self.next_frame()

    def unload(self):
        self.configure(image=None)
        self.frames = None

    def next_frame(self):
        if self.frames:
            self.configure(image=next(self.frames))
            self.after(self.delay, self.next_frame)


class MyFrame(customtkinter.CTkFrame):

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.lbl = ImageLabel(self)
        self.lbl.pack()
        # to move adjust x and y

        self.lbl.place(relx=0.5, rely=0.5, anchor=tkinter.CENTER)
        self.lbl.load('voiceLogo/voiceLogo.gif')
        self.lbl.configure(text='')
        # text_var = tkinter.StringVar(value=" CREO ")

        self.label1 = customtkinter.CTkLabel(master=self,
                                             text='CREO',
                                             width=120,
                                             height=25,
                                             font=("", 20),
                                             corner_radius=8)
        self.label1.place(relx=0.5, rely=0.8, anchor=tkinter.CENTER)
        # label.setvar('0.0','mytext')
        # label .configure(text="text")

        # label.destroy()

    # def update_gif(self):
    #     print('**********')
    #     global lbl
    #     global label
    #     # to move adjust x and y
    #
    #     lbl.place(relx=0.5, rely=0.5, anchor=tkinter.CENTER)
    #     data = 0
    #     try:
    #         with open('x.txt', 'r') as r:
    #             data = r.read()
    #     except Exception:
    #         pass
    #     if '1' in data:
    #         x = "Listening..."
    #         print(x)
    #     elif '0' in data:
    #         x = "Recognizing..."
    #         print(x)
    #     label.configure(text=x)
    #
    #     self.after(2000, func=self.update_gif)


# class MyFrame2(customtkinter.CTkFrame):
#     def __init__(self, master, **kwargs):
#         super().__init__(master, **kwargs)
#
#         lbl = ImageLabel(self)
#         lbl.pack()
#         # to move adjust x and y
#
#         lbl.place(relx=0.5, rely=0.5, anchor=tkinter.CENTER)
#         lbl.load('voiceLogo/voiceLogo.gif')
#         lbl.configure(text='')
#
#         text_var = tkinter.StringVar(value="Recognising...")
#
#         label = customtkinter.CTkLabel(master=self,
#                                        textvariable=text_var,
#                                        width=120,
#                                        height=25,
#                                        font=("", 20),
#                                        corner_radius=8)
#         label.place(relx=0.5, rely=0.8, anchor=tkinter.CENTER)
def start_ges():
    import Features.gesture

class App(customtkinter.CTk):
    textbox1 = None





    def update_chat(self):
        # file_stat = os.stat('listen.txt')
        global flen
    # if file_stat.st_size != flen:
    #     flen = file_stat.st_size
        with open('x.txt', 'r') as r:
            data = r.read()
        if data != '':
            with open('x.txt', 'w') as r:
                r.write('')
            self.textbox1.insert('0.0', text=data)
        else:
            data2 = '\nYou : '+user_input+'\nCREO : '+user_output
            self.textbox1.configure()
            if user_input != '':
                self.textbox1.insert('0.0', text=data2)
            # print('<><><><><><><><><>')

            with open('listen.txt', 'r') as creo1:
                data = creo1.read()
                if '00' in data:
                    self.my_frame.label1.configure(text='Listening'+'\n'+user_input)
                    sleep(0.4)
                    self.my_frame.label1.configure(text='Listening.'+'\n'+user_input)
                    sleep(0.4)
                    self.my_frame.label1.configure(text='Listening...'+'\n'+user_input)
                    sleep(0.4)
                    self.my_frame.label1.configure(text='Listening.....'+'\n'+user_input)
                else:
                    self.my_frame.label1.configure(text='Processing.'+'\n'+user_input)
                    sleep(0.4)
                    self.my_frame.label1.configure(text='Processing..'+'\n'+user_input)
                    sleep(0.04)
                    self.my_frame.label1.configure(text='Processing...'+'\n'+user_input)
                    sleep(0.04)
                    self.my_frame.label1.configure(text='Processing....'+'\n'+user_input)


                # with open('y.txt', 'r') as creo1:
                #     data = creo1.read()
                #     self.my_frame.label1.configure(text=data)
                # with open('y.txt', 'w') as creo1:
                #     creo1.write('')


            # self.my_frame.label1.configure(text='KBC JVNBMN')
        sleep(0.2)
        self.update_chat()



    # def update_gif(self):
    #     pass

    def __init__(self):
        super().__init__()

        # configure window
        self.title("CREO.py")
        self.geometry(f"{1100}x{580}")

        # configure grid layout (4x4)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure((2, 3), weight=0)
        self.grid_rowconfigure((0, 1, 2), weight=1)

        # create sidebar frame with widgets
        self.sidebar_frame = customtkinter.CTkFrame(self, width=140, corner_radius=10)
        self.sidebar_frame.grid(row=0, column=0, rowspan=4, sticky="nsew", padx=(5, 0), pady=(5, 5))
        self.sidebar_frame.grid_rowconfigure(4, weight=1)
        self.logo_label = customtkinter.CTkLabel(self.sidebar_frame, text="Creo",
                                                 font=customtkinter.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        self.sidebar_button_1 = customtkinter.CTkButton(self.sidebar_frame, command=self.sidebar_button_event)
        self.sidebar_button_1.grid(row=1, column=0, padx=20, pady=10)
        self.sidebar_button_1.configure(text='Gesture Detection')
        self.sidebar_button_2 = customtkinter.CTkButton(self.sidebar_frame, command=self.sidebar_button_event2)
        self.sidebar_button_2.grid(row=2, column=0, padx=20, pady=10)
        self.sidebar_button_2.configure(text='Add a Friend')
        # self.sidebar_button_3 = customtkinter.CTkButton(self.sidebar_frame, command=self.sidebar_button_event)
        # self.sidebar_button_3.grid(row=3, column=0, padx=20, pady=10)
        self.appearance_mode_label = customtkinter.CTkLabel(self.sidebar_frame, text="Appearance Mode:", anchor="w")
        self.appearance_mode_label.grid(row=5, column=0, padx=20, pady=(10, 0))
        self.appearance_mode_optionemenu = customtkinter.CTkOptionMenu(self.sidebar_frame,
                                                                       values=["Light", "Dark", "System"],
                                                                       command=self.change_appearance_mode_event)
        self.appearance_mode_optionemenu.grid(row=6, column=0, padx=20, pady=(10, 10))
        self.scaling_label = customtkinter.CTkLabel(self.sidebar_frame, text="UI Scaling:", anchor="w")
        self.scaling_label.grid(row=7, column=0, padx=20, pady=(10, 0))
        self.scaling_optionemenu = customtkinter.CTkOptionMenu(self.sidebar_frame,
                                                               values=["80%", "90%", "100%", "110%", "120%"],
                                                               command=self.change_scaling_event)
        self.scaling_optionemenu.grid(row=8, column=0, padx=20, pady=(10, 20))

        # self.textbox = customtkinter.CTkTextbox(self, width=700,height=700)
        # self.textbox.grid(row=0, column=1, padx=(5, 0), pady=(5, 5))

        self.my_frame = MyFrame(master=self, width=700, height=700)
        # self.my_frame.after(5000, func=self.my_frame.update_gif)
        self.my_frame.grid(row=0, column=1, padx=(5, 0), pady=(5, 5), sticky="nsew")

        self.textbox1 = customtkinter.CTkTextbox(self, width=400, height=700)
        self.textbox1.grid(row=0, column=2, padx=(5, 5), pady=(5, 5))

        # set default values self.sidebar_button_3.configure(state="disabled", text="Disabled CTkButton")
        # self.checkbox_3.configure(state="disabled") self.checkbox_1.select() self.scrollable_frame_switches[
        # 0].select() self.scrollable_frame_switches[4].select() self.radio_button_3.configure(state="disabled")
        # self.appearance_mode_optionemenu.set("Dark") self.scaling_optionemenu.set("100%") self.optionmenu_1.set(
        # "CTkOptionmenu") self.combobox_1.set("CTkComboBox") self.slider_1.configure(command=self.progressbar_2.set)
        # self.slider_2.configure(command=self.progressbar_3.set) self.progressbar_1.configure(mode="indeterminnate")
        # self.progressbar_1.start() self.textbox.insert("0.0", "") self.textbox1.insert("0.0", "Chat Logs\n\n" +
        # "Lorem ipsum dolor sit amet, consetetur sadipscing elitr, sed diam nonumy eirmod tempor invidunt ut labore
        # et dolore magna aliquyam erat, sed diam voluptua.\n\n" * 20) self.seg_button_1.configure(values=[
        # "CTkSegmentedButton", "Value 2", "Value 3"]) self.seg_button_1.set("Value 2")
        # self.after(1000, func=self.update_chat)
        # self.after(1000, func=main_exe)

    def open_input_dialog_event(self):
        dialog = customtkinter.CTkInputDialog(text="Type in a number:", title="CTkInputDialog")
        print("CTkInputDialog:", dialog.get_input())

    def change_appearance_mode_event(self, new_appearance_mode: str):
        customtkinter.set_appearance_mode(new_appearance_mode)

    def change_scaling_event(self, new_scaling: str):
        new_scaling_float = int(new_scaling.replace("%", "")) / 100
        customtkinter.set_widget_scaling(new_scaling_float)

    def sidebar_button_event(self):
        # t3.start()
        start_gesture_detection()
        print("sidebar_button click")
        # label.value = 'new text'
        # label.configure(text='new_text')
        # label.update_idletasks()
        # self.my_frame.label1.configure(text='KBC JVNBMN')
        # self.my_frame.lbl.load('voiceLogo/processing.gif')
        # print(str(label))
    def sidebar_button_event2(self):
        add_friend()
        print("sidebar_button click")


app = App()
# flen = os.stat('listen.txt').st_size
# t3 = threading.Thread(target=app.mainloop)
# t3.start()
t2 = threading.Thread(target=app.update_chat)
t2.start()
t1 = threading.Thread(target=main_exe)
t1.start()

app.mainloop()

print('!!!!!')
