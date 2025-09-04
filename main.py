from tkinter import *  # for creating a powerful GUI
from tkinter import ttk
from PIL import Image, ImageTk
from student import Student


class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")


    #first img
        # Loading and resizing the image
        img = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\facial_recognition-1.png")
        img = img.resize((500, 130),Image.Resampling.LANCZOS)

        # Storing the image in an instance variable
        self.photoimg = ImageTk.PhotoImage(img)

        # Creating a label widget to display the image
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=450, height=130)


  #2nd img
        # Loading and resizing the image
        img1 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\facialrecognition.png")
        img1 = img1.resize((500, 130),Image.Resampling.LANCZOS)

        # Storing the image in an instance variable
        self.photoimg1 = ImageTk.PhotoImage(img1)

        # Creating a label widget to display the image
        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=450, y=0, width=500, height=130)


  #3rd img
        # Loading and resizing the image
        img2 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\6009571876a5781f8c28b097_facial-recognition.png")
        img2 = img2.resize((500, 130),Image.Resampling.LANCZOS)

        # Storing the image in an instance variable
        self.photoimg2 = ImageTk.PhotoImage(img2)

        # Creating a label widget to display the image
        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=900, y=0, width=500, height=130)


   #bg image
         # Loading and resizing the image
        img3 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\fantasy-girl-fantasy-art-planet-dream-wallpaper-preview.jpg")
        img3 = img3.resize((1380, 580),Image.Resampling.LANCZOS)

        # Storing the image in an instance variable
        self.photoimg3 = ImageTk.PhotoImage(img3)

        # Creating a label widget to display the image
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1380, height=580)

        title_lbl=Label(bg_img,text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",font=("times new roman",25,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1380,height=40)


 #student button
         # Loading and resizing the image
        img4 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\depositphotos_120313338-stock-photo-indian-students-studying.jpg")
        img4 = img4.resize((220, 150),Image.Resampling.LANCZOS)
         # Storing the image in an instance variable
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1=Button(bg_img,image=self.photoimg4,command=self.student_details,cursor="hand2")
        b1.place(x=150,y=100,width=220,height=150)

        b1_1=Button(bg_img,text="Students Details",command=self.student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="dark blue",fg="white")
        b1_1.place(x=150,y=240,width=220,height=40)



  # Detect face button
         # Loading and resizing the image
        img5 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\facial-recognition.jpg")
        img5 = img5.resize((220, 150),Image.Resampling.LANCZOS)
         # Storing the image in an instance variable
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b1=Button(bg_img,image=self.photoimg5,cursor="hand2")
        b1.place(x=420,y=100,width=220,height=150)

        b1_1=Button(bg_img,text="Face Detector",cursor="hand2",font=("times new roman",15,"bold"),bg="dark blue",fg="white")
        b1_1.place(x=420,y=240,width=220,height=40)




 # attendance face button
         # Loading and resizing the image
        img6 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\camattendance-suit-1.png")
        img6 = img6.resize((220, 150),Image.Resampling.LANCZOS)
         # Storing the image in an instance variable
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b1=Button(bg_img,image=self.photoimg6,cursor="hand2")
        b1.place(x=690,y=100,width=220,height=150)

        b1_1=Button(bg_img,text="Attendance",cursor="hand2",font=("times new roman",15,"bold"),bg="dark blue",fg="white")
        b1_1.place(x=690,y=240,width=220,height=40)



  # Help face button
         # Loading and resizing the image
        img7 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\help desk.png")
        img7 = img7.resize((220, 150),Image.Resampling.LANCZOS)
         # Storing the image in an instance variable
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b1=Button(bg_img,image=self.photoimg7,cursor="hand2")
        b1.place(x=960,y=100,width=220,height=150)

        b1_1=Button(bg_img,text="Help Desk",cursor="hand2",font=("times new roman",15,"bold"),bg="dark blue",fg="white")
        b1_1.place(x=960,y=240,width=220,height=40)


 # Train face button
         # Loading and resizing the image
        img8 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\Master-Data-Management.jpg")
        img8 = img8.resize((220, 150),Image.Resampling.LANCZOS)
         # Storing the image in an instance variable
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b1=Button(bg_img,image=self.photoimg8,cursor="hand2")
        b1.place(x=150,y=340,width=220,height=150)

        b1_1=Button(bg_img,text="Train Data",cursor="hand2",font=("times new roman",15,"bold"),bg="dark blue",fg="white")
        b1_1.place(x=150,y=480,width=220,height=40) 



 # photos face button
         # Loading and resizing the image
        img9 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\photos.jpg")
        img9 = img9.resize((220, 150),Image.Resampling.LANCZOS)
         # Storing the image in an instance variable
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b1=Button(bg_img,image=self.photoimg9,cursor="hand2")
        b1.place(x=420,y=340,width=220,height=150)

        b1_1=Button(bg_img,text="Photos",cursor="hand2",font=("times new roman",15,"bold"),bg="dark blue",fg="white")
        b1_1.place(x=420,y=480,width=220,height=40) 



 # developer face button
         # Loading and resizing the image
        img10 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\senior-developer-vs-lead-developer-1128x635.jpg")
        img10 = img10.resize((220, 150),Image.Resampling.LANCZOS)
         # Storing the image in an instance variable
        self.photoimg10 = ImageTk.PhotoImage(img10)

        b1=Button(bg_img,image=self.photoimg10,cursor="hand2")
        b1.place(x=700,y=340,width=220,height=150)

        b1_1=Button(bg_img,text="Developer",cursor="hand2",font=("times new roman",15,"bold"),bg="dark blue",fg="white")
        b1_1.place(x=700,y=480,width=220,height=40) 




 # exit face button
         # Loading and resizing the image
        img11 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\exit img.jpg")
        img11 = img11.resize((220, 150),Image.Resampling.LANCZOS)
         # Storing the image in an instance variable
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b1=Button(bg_img,image=self.photoimg11,cursor="hand2")
        b1.place(x=970,y=340,width=220,height=150)

        b1_1=Button(bg_img,text="Exit",cursor="hand2",font=("times new roman",15,"bold"),bg="dark blue",fg="white")
        b1_1.place(x=970,y=480,width=220,height=40) 


      #--------------functions buttons---------------
    def student_details(self):
         self.new_window=Toplevel(self.root)
         self.app=Student(self.new_window)
            




if __name__ == "__main__":
     root = Tk()
obj = Face_Recognition_System(root)
root.mainloop()
