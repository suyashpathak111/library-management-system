from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import sqlite3
con= sqlite3.connect('library.db')
cur= con.cursor()


class ReturnBook(Toplevel):
    def __init__(self):
     Toplevel.__init__(self)
     self.geometry("650x750+550+200")
     self.title("Return Book")
     self.resizable(False,False)
     
     query="SELECT book_name FROM borrows"
     books= cur.execute(query).fetchall()
     book_list=[]
     for book in books:
         book_list.append(book[0])
     
     
     query2="SELECT student_name FROM borrows"  
     students = cur.execute(query2).fetchall()
     student_list=[]
     for student in students:
         student_list.append(student[0])

     query3="SELECT bclass_id FROM borrows"
     students = cur.execute(query3).fetchall()
     class_list=[] 
     for student in students:
         class_list.append(student[0]) 

     query4="SELECT brollnumber_id FROM borrows"
     students = cur.execute(query4).fetchall()
     rollno_list=[]
     for student in students:
         rollno_list.append(student[0])

     





#########################################################################frames##########################################################################
     #TOP FRAME
     self.topFrame= Frame(self,height=150,bg='white')
     self.topFrame.pack(fill=X)
     #BOTTOM FRAME
     self.bottomFrame= Frame(self,height=600,bg='#fcc324')
     self.bottomFrame.pack(fill=X)
     #heading,image and date
     self.top_image= PhotoImage(file='logo/returnbookimage.png')
     top_image_lbl= Label(self.topFrame,image=self.top_image,bg='white')
     top_image_lbl.place(x=135,y=10)
     heading=Label(self.topFrame,text=' Return Book',font='Georgia 26 bold',fg='#003f8a',bg='white')
     heading.place(x=280,y=60)
     ####################entries and labels###################################################3
     # book name
     self.book_name=StringVar()
     self.lbl_name= Label(self.bottomFrame,text='BOOK NAME :',font='Georgia 15 bold',fg='white',bg='#fcc324')
     self.lbl_name.place(x=40,y=40)
     self.combo_name=ttk.Combobox(self.bottomFrame,textvariable=self.book_name)
     self.combo_name['values']=book_list
     self.combo_name.place(x=245,y=45)
     #student name
     self.student_name=StringVar()
     self.lbl_classs= Label(self.bottomFrame,text='STUDENT NAME :',font='Georgia 15 bold',fg='white',bg='#fcc324')
     self.lbl_classs.place(x=40,y=80)
     self.combo_student=ttk.Combobox(self.bottomFrame,textvariable=self.student_name)
     self.combo_student['values']=student_list
     self.combo_student.place(x=245,y=85)
     
     #student class
     self.student_class=StringVar()
     self.lbl_classses= Label(self.bottomFrame,text='CLASS :',font='Georgia 15 bold',fg='white',bg='#fcc324')
     self.lbl_classses.place(x=40,y=120)
     self.combo_class=ttk.Combobox(self.bottomFrame,textvariable=self.student_class)
     self.combo_class['values']=class_list
     self.combo_class.place(x=245,y=125)
     
     #rollnumber
     self.roll_number=StringVar()
     self.lbl_rollnumber= Label(self.bottomFrame,text='ROLL NO :',font='Georgia 15 bold',fg='white',bg='#fcc324')
     self.lbl_rollnumber.place(x=40,y=160)
     self.combo_rollnumber=ttk.Combobox(self.bottomFrame,textvariable=self.roll_number)
     self.combo_rollnumber['values']=rollno_list
     self.combo_rollnumber.place(x=245,y=165)
     
    
     #button
     button=Button(self.bottomFrame,text='Return Book',command=self.returnBook)
     button.place(x=270,y=200)

    def returnBook(self):
       book_name= self.book_name.get()
       student_name=self.student_name.get()
       student_class=self.student_class.get()
       student_roll_number=self.roll_number.get()
       book_id_query = "SELECT book_id FROM books WHERE book_name = ?"
       cur.execute(book_id_query, (book_name,))
       result = cur.fetchone()

       if result is None:
          messagebox.showerror("Error", "Book not found in database", icon='warning')
          return

       self.book_id = result[0]
       

       if(book_name and student_name and student_class and student_roll_number !=""):
        try:
            query="INSERT INTO 'returns' (book_name,student_name,rclass_id,rrollnumber_id,return_date) VALUES(?,?,?,?,date('now'))"
            cur.execute(query,(book_name,student_name,student_class,student_roll_number))


            update_query="UPDATE books SET book_status =? WHERE book_id =?"
            cur.execute(update_query, (0, self.book_id))

            delete_query = """DELETE FROM borrows 
                              WHERE book_name = ? AND student_name = ? AND bclass_id = ? AND brollnumber_id = ?"""
            cur.execute(delete_query, (book_name, student_name, student_class, student_roll_number))
            con.commit()
            messagebox.showinfo("Success", "Book returned successfully!", icon='info')
        except Exception as e:
            print("Error:", e)
            messagebox.showerror("Error","Can't add to Database",icon='warning')



       else:
           messagebox.showerror("Error","Fields can't be empty",icon='Warning')