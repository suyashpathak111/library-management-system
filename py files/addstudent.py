from tkinter import *
from tkinter import messagebox
import sqlite3
con= sqlite3.connect('library.db')
cur= con.cursor()


class AddStudent(Toplevel):
    def __init__(self):
        Toplevel.__init__(self)
        self.geometry("650x750+550+200")
        self.title("Add Student")
        self.resizable(False,False)
        self.iconbitmap('logo/add member.ico')


       ###################################frames########################################
        #TOP FRAME
        self.topFrame= Frame(self,height=150,bg='white')
        self.topFrame.pack(fill=X)
        #BOTTOM FRAME
        self.bottomFrame= Frame(self,height=600,bg='#fcc324')
        self.bottomFrame.pack(fill=X)

        #heading,image and date
        self.top_image= PhotoImage(file='logo/studenttab.png')
        top_image_lbl= Label(self.topFrame,image=self.top_image,bg='white')
        top_image_lbl.place(x=120,y=10)
        heading=Label(self.topFrame,text=' Add Student ',font='Georgia 26 bold',fg='#003f8a',bg='white')
        heading.place(x=290,y=60)


        #######################entries and labels###################################################3
        #name
        self.lbl_name= Label(self.bottomFrame,text='NAME :',font='Georgia 15 bold',fg='white',bg='#fcc324')
        self.lbl_name.place(x=40,y=40)
        self.ent_name= Entry(self.bottomFrame,width=30,bd=4)
        self.ent_name.insert(0,'Please enter the student name')
        self.ent_name.place(x=190,y=45)
        #class
        self.lbl_classs= Label(self.bottomFrame,text='CLASS :',font='Georgia 15 bold',fg='white',bg='#fcc324')
        self.lbl_classs.place(x=40,y=80)
        self.ent_classs= Entry(self.bottomFrame,width=30,bd=4)
        self.ent_classs.insert(0,'Please enter the class')
        self.ent_classs.place(x=190,y=85)
        #rollnumber
        self.lbl_rollnumber= Label(self.bottomFrame,text='ROLL NO. :',font='Georgia 15 bold',fg='white',bg='#fcc324')
        self.lbl_rollnumber.place(x=40,y=120)
        self.ent_rollnumber= Entry(self.bottomFrame,width=30,bd=4)
        self.ent_rollnumber.insert(0,'Please enter the roll number')
        self.ent_rollnumber.place(x=190,y=125)
    
        #button
        button=Button(self.bottomFrame,text='Add Student',command=self.addStudent)
        button.place(x=270,y=200)


    def addStudent(self):
        name= self.ent_name.get()
        classes= self.ent_classs.get()
        rollnumber= self.ent_rollnumber.get()
    

        if (name and classes and rollnumber !=""):
            try:
    
                query= "INSERT INTO 'students' (student_name,student_class,student_rollnumber) values(?,?,?)"
                cur.execute(query,(name,classes,rollnumber))
                con.commit()
                messagebox.showinfo("Success","Successfully added to database",icon='info')

            except:
                messagebox.showerror("Error","Can't add to database",icon='warning')

        else:
            messagebox.showerror("Error","Fields can't be empty",icon='warning')   