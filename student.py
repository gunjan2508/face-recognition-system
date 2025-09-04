from tkinter import *  # for creating a powerful GUI
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
 


class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")


        #----------------variables-------------------

        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar()
        self.var_semester=StringVar()
        self.var_std_id=StringVar()
        self.var_std_name=StringVar()
        self.var_div=StringVar()
        self.var_roll=StringVar()
        self.var_gender=StringVar()
        self.var_dob=StringVar()
        self.var_email=StringVar()
        self.var_phone=StringVar()
        


 #first img
        # Loading and resizing the image
        img = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\ima.jpeg")
        img = img.resize((500, 130),Image.Resampling.LANCZOS)

        # Storing the image in an instance variable
        self.photoimg = ImageTk.PhotoImage(img)

        # Creating a label widget to display the image
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=450, height=120)


  #2nd img
        # Loading and resizing the image
        img1 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\Untitled-design-10-1.jpg")
        img1 = img1.resize((500, 130),Image.Resampling.LANCZOS)

        # Storing the image in an instance variable
        self.photoimg1 = ImageTk.PhotoImage(img1)

        # Creating a label widget to display the image
        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=450, y=0, width=500, height=120)


  #3rd img
        # Loading and resizing the image
        img2 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\image3.jpeg")
        img2 = img2.resize((500, 130),Image.Resampling.LANCZOS)

        # Storing the image in an instance variable
        self.photoimg2 = ImageTk.PhotoImage(img2)

        # Creating a label widget to display the image
        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=900, y=0, width=500, height=120)



 #bg image
        # Loading and resizing the image
        img3 = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\fantasy-girl-fantasy-art-planet-dream-wallpaper-preview.jpg")
        img3 = img3.resize((1380, 580),Image.Resampling.LANCZOS)

        # Storing the image in an instance variable
        self.photoimg3 = ImageTk.PhotoImage(img3)

        # Creating a label widget to display the image
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=120, width=1380, height=580)

        title_lbl=Label(bg_img,text="STUDENT  MANAGEMENT  SYSTEM",font=("times new roman",25,"bold"),bg="white",fg="darkgreen")
        title_lbl.place(x=0,y=0,width=1380,height=30)

        main_frame=Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=5,y=40,width=1340,height=530)


  # left label frame

        Left_frame= LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
        Left_frame.place(x=5,y=5,width=660,height=515)

       # Loading and resizing the image
        img_left = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\imageshand.jpeg")
        img_left = img_left.resize((635, 120),Image.Resampling.LANCZOS)
       # Storing the image in an instance variable
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        # Creating a label widget to display the image
        f_lbl = Label(Left_frame, image=self.photoimg_left)
        f_lbl.place(x=3, y=0, width=650, height=120)


        #current course information
        current_course_frame= LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="Current Course Information",font=("times new roman",12,"bold"))
        current_course_frame.place(x=5,y=125,width=650,height=115)

       #Department
        dep_label=Label(current_course_frame,text="Department",font=("times new roman",12,"bold"),bg="white")
        dep_label.grid(row=0,column=0,padx=1)

        dep_combo=ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=("times new roman",12,"bold"),width=17,state="readonly")
        dep_combo["values"]=("Select Department","Computer","IT","Electronics","Civil","Mechanical")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=1,pady=1)

        #course
        course_label=Label(current_course_frame,text="Course",font=("times new roman",12,"bold"),bg="white")
        course_label.grid(row=0,column=2,padx=10,sticky=W)

        course_combo=ttk.Combobox(current_course_frame,textvariable=self.var_course,font=("times new roman",12,"bold"),width=17,state="readonly")
        course_combo["values"]=("Select Course","FE","SE","BE","TE")
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=2,pady=10,sticky=W)

        #year
        year_label=Label(current_course_frame,text="Year",font=("times new roman",12,"bold"),bg="white")
        year_label.grid(row=1,column=0,padx=10,sticky=W)

        year_combo=ttk.Combobox(current_course_frame, textvariable=self.var_year,font=("times new roman",12,"bold"),width=17,state="readonly")
        year_combo["values"]=("Select Year","2020-2021","2021-2022","2022-2023","2023-2024")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=10,sticky=W)

        #Semester
        semester_label=Label(current_course_frame,text="Semester",font=("times new roman",12,"bold"),bg="white")
        semester_label.grid(row=1,column=2,padx=10,sticky=W)

        semester_combo=ttk.Combobox(current_course_frame,textvariable=self.var_semester,font=("times new roman",12,"bold"),width=17,state="readonly")
        semester_combo["values"]=("Select Semester","Semester-1","Semester-2")
        semester_combo.current(0)
        semester_combo.grid(row=1,column=3,padx=2,pady=10,sticky=W)

        #class student information
        class_student_frame= LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="Class Student Information",font=("times new roman",12,"bold"))
        class_student_frame.place(x=5,y=240,width=650,height=250)

         #student id
        studentId_label=Label(class_student_frame,text="StudentID:",font=("times new roman",12,"bold"),bg="white")
        studentId_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        studentID_entry=ttk.Entry(class_student_frame,textvariable=self.var_std_id,width=20,font=("times new roman",12,"bold"))
        studentID_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        # student name
        studentName_label=Label(class_student_frame,text="Student Name:",font=("times new roman",12,"bold"),bg="white")
        studentName_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        studentName_entry=ttk.Entry(class_student_frame,textvariable=self.var_std_name,width=20,font=("times new roman",12,"bold"))
        studentName_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

        # class division
        class_div_label=Label(class_student_frame,text="Class Division:",font=("times new roman",12,"bold"),bg="white")
        class_div_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

       # class_div_entry=ttk.Entry(class_student_frame,textvariable=self.var_div,width=20,font=("times new roman",12,"bold"))
       # class_div_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        div_combo=ttk.Combobox(class_student_frame, textvariable=self.var_div,font=("times new roman",12,"bold"),width=16,state="readonly")
        div_combo["values"]=("A","B","C")
        div_combo.current(0)
        div_combo.grid(row=1,column=1,padx=10,sticky=W)


         # roll no
        roll_no_label=Label(class_student_frame,text="Roll No:",font=("times new roman",12,"bold"),bg="white")
        roll_no_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        roll_no_entry=ttk.Entry(class_student_frame,textvariable=self.var_roll,width=20,font=("times new roman",12,"bold"))
        roll_no_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

         # Gender
        gender_label=Label(class_student_frame,text="Gender:",font=("times new roman",12,"bold"),bg="white")
        gender_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

       # gender_entry=ttk.Entry(class_student_frame,textvariable=self.var_gender,width=20,font=("times new roman",12,"bold"))
       # gender_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        gender_combo=ttk.Combobox(class_student_frame, textvariable=self.var_gender,font=("times new roman",12,"bold"),width=16,state="readonly")
        gender_combo["values"]=("Male","Female","Other")
        gender_combo.current(0)
        gender_combo.grid(row=2,column=1,padx=10,sticky=W)


        # dob
        dob_label=Label(class_student_frame,text="DOB:",font=("times new roman",12,"bold"),bg="white")
        dob_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

        dob_entry=ttk.Entry(class_student_frame,textvariable=self.var_dob,width=20,font=("times new roman",12,"bold"))
        dob_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        # Email
        email_label=Label(class_student_frame,text="Email:",font=("times new roman",12,"bold"),bg="white")
        email_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

        email_entry=ttk.Entry(class_student_frame,textvariable=self.var_email,width=20,font=("times new roman",12,"bold"))
        email_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W)

         # phone no
        phone_label=Label(class_student_frame,text="Phone No:",font=("times new roman",12,"bold"),bg="white")
        phone_label.grid(row=3,column=2,padx=10,pady=5,sticky=W)

        phone_entry=ttk.Entry(class_student_frame,textvariable=self.var_phone,width=20,font=("times new roman",12,"bold"))
        phone_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)

         # Address
        # address_label=Label(class_student_frame,text="Address:",font=("times new roman",12,"bold"),bg="white")
        # address_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)

        # address_entry=ttk.Entry(class_student_frame,width=20,font=("times new roman",12,"bold"))
       # address_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W)

         # Teacher name
       # teacher_label=Label(class_student_frame,text="Teacher Name:",font=("times new roman",12,"bold"),bg="white")
         # teacher_label.grid(row=4,column=2,padx=10,pady=5,sticky=W)

        # teacher_entry=ttk.Entry(class_student_frame,width=20,font=("times new roman",12,"bold"))
         # teacher_entry.grid(row=4,column=3,padx=10,pady=5,sticky=W)

       # radio buttons
        self.var_radio1=StringVar()
        radionbtn1=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="Take Photo Sample",value="yes")
        radionbtn1.grid(row=5,column=0)

        radionbtn2=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="No Photo Sample",value="No")
        radionbtn2.grid(row=5,column=1)

        #bbuttons frame
        btn_frame=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=160,width=645,height=35)
        
        save_btn=Button(btn_frame,text="Save", command=self.add_data,width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0)

        update_btn=Button(btn_frame,text="Update",command=self.update_data, width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=1)

        delete_btn=Button(btn_frame,text="Delete",command=self.delete_data, width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
        delete_btn.grid(row=0,column=2)

        reset_btn=Button(btn_frame,text='Reset', width=17,font=("times new roman",12,"bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)

        #button frame
        btn_frame2=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame2.place(x=0,y=190,width=645,height=35)

        take_photo_btn=Button(btn_frame2,text="Take Photo Sample",width=35,font=("times new roman",12,"bold"),bg="blue",fg="white")
        take_photo_btn.grid(row=1,column=0)

        Update_photo_btn2=Button(btn_frame2,text="Update Photo Sample",width=35,font=("times new roman",12,"bold"),bg="blue",fg="white")
        Update_photo_btn2.grid(row=1,column=1)




        # Right label frame
        Right_frame= LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
        Right_frame.place(x=675,y=5,width=660,height=515)
        

        # Loading and resizing the image
        img_right = Image.open(r"C:\Users\Pixel Computers\Desktop\face recognition system\images for project\attdncee.jpg")
        img_right = img_right.resize((635, 120),Image.Resampling.LANCZOS)
       # Storing the image in an instance variable
        self.photoimg_right = ImageTk.PhotoImage(img_right)

        # Creating a label widget to display the image
        f_lbl = Label(Right_frame, image=self.photoimg_right)
        f_lbl.place(x=3, y=0, width=650, height=120)

        #------------search system-----------
        search_frame= LabelFrame(Right_frame,bd=2,bg="white",relief=RIDGE,text="Search System",font=("times new roman",12,"bold"))
        search_frame.place(x=5,y=125,width=645,height=70)

        search_label=Label(search_frame,text="Search By:",font=("times new roman",12,"bold"),bg="red" ,fg="white")
        search_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        search_combo=ttk.Combobox(search_frame,font=("times new roman",12,"bold"),width=15,state="readonly")
        search_combo["values"]=("Select","Roll No","Phone No")
        search_combo.current(0)
        search_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        search_entry=ttk.Entry(search_frame,width=20,font=("times new roman",12,"bold"))
        search_entry.grid(row=0,column=2,padx=8,pady=5,sticky=W)

        search_btn=Button(search_frame,text="Search",width=10,font=("times new roman",12,"bold"),bg="blue",fg="white")
        search_btn.grid(row=0,column=3 ,padx=4)

        showAll_btn=Button(search_frame,text="Show All",width=10,font=("times new roman",12,"bold"),bg="blue",fg="white")
        showAll_btn.grid(row=0,column=4)

        # -----------table frame-----------
        table_frame=Frame(Right_frame,bd=2,bg="white",relief=RIDGE)
        table_frame.place(x=5,y=200,width=645,height=290)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.student_table=ttk.Treeview(table_frame,columns=("dep","course","year","sem","id","name","div","dob","email","phone","photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
         
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command= self.student_table.xview)
        scroll_y.config(command= self.student_table.yview)

        self.student_table.heading("dep",text="Department")
        self.student_table.heading("course",text="Course")
        self.student_table.heading("year",text="Year")
        self.student_table.heading("sem",text="Semester")
        self.student_table.heading("id",text="StudentId")
        self.student_table.heading("name",text="Name")
        self.student_table.heading("div",text="Division")
        self.student_table.heading("dob",text="Dob")
        self.student_table.heading("email",text="Email")
        self.student_table.heading("phone",text="Phone")
        self.student_table.heading("photo",text="PhotoSampleStatus")
        self.student_table["show"]="headings"

        self.student_table.column("dep",width=100)
        self.student_table.column("course",width=100)
        self.student_table.column("year",width=100)
        self.student_table.column("sem",width=100)
        self.student_table.column("id",width=100)
        self.student_table.column("name",width=100)
        self.student_table.column("div",width=100)
        self.student_table.column("dob",width=100)
        self.student_table.column("email",width=00)
        self.student_table.column("phone",width=100)
        self.student_table.column("photo",width=100)
        
        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        self.fetch_data()


       #---------------function declaration------------

    def add_data(self): 
     if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
         messagebox.showerror("Error","All fields are required",parent=self.root)
     else:
            try:
                  conn=mysql.connector.connect(host="localhost",username="root",password="gunjan2003",database="face_recognizer")
                  my_cursor=conn.cursor()
                  my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                                self.var_dep.get(),
                                                                                                                self.var_course.get(),
                                                                                                                self.var_year.get(),
                                                                                                                self.var_semester.get(),
                                                                                                                self.var_std_id.get(),
                                                                                                                self.var_std_name.get(),
                                                                                                                self.var_div.get(),
                                                                                                                self.var_roll.get(),
                                                                                                                self.var_gender.get(),
                                                                                                                self.var_dob.get(),
                                                                                                                self.var_email.get(),
                                                                                                                self.var_phone.get(),
                                                                                                                self.var_radio1.get()
                                                                                                
                                                                                                       ))
                  conn.commit()
                  self.fetch_data()
                  conn.close()
                  messagebox.showinfo("Sucess","Student details has been added successfully",parent=self.root)
            except Exception as es:
                  messagebox.showerror("Error",f"Due to :{str(es)}",parent=self.root) 


   #---------------------fetch data--------------

    def fetch_data(self):  
            conn=mysql.connector.connect(host="localhost",username="root",password="gunjan2003",database="face_recognizer")
            my_cursor=conn.cursor()         
            my_cursor.execute("select *from student")
            data=my_cursor.fetchall()

            if len(data)!=0:
                  self.student_table.delete(*self.student_table.get_children())
                  for i in data:
                        self.student_table.insert("",END,values=i)
                  conn.commit()
            conn.close()   

#----------------get cursor-----------------
  

    def get_cursor(self,event=""):
         cursor_focus=self.student_table.focus()
         content=self.student_table.item(cursor_focus)
         data=content["values"]
       
         self.var_dep.set(data[0]),
         self.var_course.set(data[1]),
         self.var_year.set(data[2]),
         self.var_semester.set(data[3]),
         self.var_std_id.set(data[4]),
         self.var_std_name.set(data[5]),
         self.var_div.set(data[6]),
         self.var_roll.set(data[7]),
         self.var_gender.set(data[8]),
         self.var_dob.set(data[9]),
         self.var_email.set(data[10]),
         self.var_phone.set(data[11]),
         self.var_radio1.set(data[12])

      
      # update function
    def update_data(self):
            if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
                messagebox.showerror("Error","All fields are required",parent=self.root)
            else:
                  try:
                        Update=messagebox.askyesno("Update","Do you want to update this students details",parent=self.root)
                        if Update:
                              conn=mysql.connector.connect(host="localhost",username="root",password="gunjan2003",database="face_recognizer")
                              my_cursor=conn.cursor() 
                              my_cursor.execute("UPDATE student SET Dep=%s,course=%s,Year=%s,Semester=%s,Division=%s,Roll=%s,Gender=%s,Dob=%s,Email=%s,Phone=%s,PhotoSample=%s WHERE Student_id=%s",(

                                                                                                                self.var_dep.get(),
                                                                                                                self.var_course.get(),
                                                                                                                self.var_year.get(),
                                                                                                                self.var_semester.get(),
                                                                                                                self.var_div.get(),
                                                                                                                self.var_roll.get(),
                                                                                                                self.var_gender.get(),
                                                                                                                self.var_dob.get(),
                                                                                                                self.var_email.get(),
                                                                                                                self.var_phone.get(),
                                                                                                                self.var_radio1.get(),
                                                                                                                self.var_std_id.get()
                                                                                                            )) 
                        else:
                              if not Update: 
                                   return 
                        messagebox.showinfo("Success","Students details successfully update completed",parent=self.root)           
                        conn.commit()
                        self.fetch_data()
                        conn.close()
                  except Exception as es:
                       messagebox.showerror("Error",f"Due to:{str(es)}",parent=self.root)

       # delete function
    def delete_data(self):
            if self.var_std_id.get( )=="":
                  messagebox.showerror("Error","Student ID must be required", parent=self.root)
            else:
                  try:
                        delete=messagebox.askyesno("Student Delete Page","Do you want to delete this student",parent=self.root)
                        if delete: 
                              conn=mysql.connector.connect(host="localhost",username="root",password="gunjan2003",database="face_recognizer")
                              my_cursor=conn.cursor()    
                              sql= "DELETE FROM student WHERE student_id=%s"
                              val=(self.var_std_id.get(),)   
                              my_cursor.execute(sql,val)  
                        else:
                              if not delete:
                                    return

                        conn.commit()
                        self.fetch_data()
                        conn.close()         
                        messagebox.showinfo("Delete","Successfully deleted student details",parent=self.root)
                  except Exception as es:
                       messagebox.showerror("Error",f"Due to:{str(es)}",parent=self.root)                                                       
                                                                                                                                                            
                       

                                                                                                                               
 
if __name__=="__main__":
     root = Tk()
     obj = Student(root)
     root.mainloop()