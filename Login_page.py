import json
import os
import tkinter
import re
from tkinter import messagebox
import customtkinter
import cv2
import face_recognition
import numpy as np


def get_gui():
    os.system('python gui.py')

def fun():
    def findEncoding(images):
        encodingList = []
        for img2 in images:
            img2 = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)
            encoding = face_recognition.face_encodings(img2)[0]
            encodingList.append(encoding)
        return encodingList

    path = 'image'
    images = []
    classNames = []
    imageList = os.listdir(path)
    print(imageList)
    for cl in imageList:
        curImg = cv2.imread(f'{path}/{cl}')
        images.append(curImg)
        classNames.append(os.path.splitext(cl)[0])
    # print(classNames)
    encodingsList = findEncoding(images)
    # print('Encoding done')

    cap = cv2.VideoCapture(0)
    i = 0
    j = 0
    result = 0
    while True:
        reading, img = cap.read()
        imgS = cv2.resize(img, (0, 0), None, 0.25, 0.25)
        imgS = cv2.cvtColor(imgS, cv2.COLOR_BGR2RGB)

        faceLocCurrFrame = face_recognition.face_locations(imgS)
        encodeCurrFrame = face_recognition.face_encodings(imgS)

        for encodeFace, faceLoc in zip(encodeCurrFrame, faceLocCurrFrame):
            mathces = face_recognition.compare_faces(encodingsList, encodeFace)
            faceDis = face_recognition.face_distance(encodingsList, encodeFace)

            mathceIndex = np.argmin(faceDis)

            if mathces[mathceIndex]:

                name = classNames[mathceIndex].upper()
                print(i)
                if i > 5:
                    result = result + 1
                    print('login')
                    cap.release()
                    cv2.destroyWindow("Webcam")
                    get_gui()
                    # cap.release()

                    # import mainPage
                    break
                i = i + 1
                y1, x2, y2, x1 = faceLoc

                y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4
                cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.rectangle(img, (x1, y2 - 35), (x2, y2), (0, 255, 0), cv2.FILLED)
                cv2.putText(img, name, (x1 + 6, y2 - 6), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)
            else:
                name = "Unkown"
                if j > 5:
                    result = result +2
                    print('Invlaid')
                    import Login_page_byCredentials
                    break
                y1, x2, y2, x1 = faceLoc
                y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4
                cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                j = j + 1
                cv2.rectangle(img, (x1, y2 - 35), (x2, y2), (0, 255, 0), cv2.FILLED)
                cv2.putText(img, name, (x1 + 6, y2 - 6), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)

        cv2.imshow('Webcam', img)
        if(result == 1):
            cap.release()
            cv2.destroyWindow('Webcam')
            break
        if (result == 2):
            cap.release()
            cv2.destroyWindow('Webcam')
            break
        cv2.waitKey(1)


class MyFrame(customtkinter.CTkFrame):
    def _init_(self, master, **kwargs):
        super()._init_(master, **kwargs)
        text_var1 = tkinter.StringVar(value="Welcome Back")

        self.label = customtkinter.CTkLabel(master=self,
                                       textvariable=text_var1,
                                       width=500,
                                       height=25,
                                       corner_radius=10,
                                       font=("bold", 30))
        self.label.grid(row=0, column=0, columnspan=2 ,padx=20, pady=(100,30), sticky="ew")



        self.entry_Email = customtkinter.CTkEntry(master=self,
                                                  placeholder_text="Enter Adress",
                                                  width=275,
                                                  height=35,
                                                  border_width=2,
                                                  corner_radius=10)
        self.entry_Email.grid(row=1, column=0, padx=120, columnspan=2, pady=2, sticky="ew")



        self.entry_Password = customtkinter.CTkEntry(master=self,
                                                     placeholder_text="Enter Password",
                                                     width=275,
                                                     height=35,
                                                     border_width=2,
                                                     corner_radius=10)
        self.entry_Password.grid(row=2, column=0, columnspan=2, padx=120, pady=10, sticky="ew")

        self.login_button = customtkinter.CTkButton(master=self,
                                                    width=275,
                                                    height=35,
                                                    border_width=0,
                                                    corner_radius=8,
                                                    text="Continue",
                                                    command=self.login,
                                                    fg_color="#10a37f",
                                                    text_color="#000000",
                                                    font=("", 20),
                                                    )
        self.login_button.grid(row=3, column=0, columnspan=2, padx=120, pady=(20, 100), sticky="ew")

    def login(self):
        email = self.entry_Email.get()
        password = self.entry_Password.get()
        creds = []

        with open("info.json", "r") as f:
            json_str = f.read()

        # Deserialize the JSON string to a Python dictionary
        credentials = json.loads(json_str)
        print(credentials["email"])

        if email == credentials["email"] and password == credentials["password"]:
            print('loginSucesss')
            self.destroy()
            get_gui()
        else:
            messagebox.showerror('error', 'Something went wrong!')

class App(customtkinter.CTk):
    def _init_(self):
        super()._init_()
        self.geometry("1200x700")
        self.grid_rowconfigure(0, weight=1)  # configure grid system
        self.grid_columnconfigure(0, weight=1)

        self.my_frame = MyFrame(master=self,width=800, height=750)
        self.my_frame.grid(row=0, column=0, padx=20, pady=20)
        # self.resizable(0,0)

fun()