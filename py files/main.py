from tkinter import *
from tkinter import ttk
import sqlite3
import addbook,addstudent,givebook,returnbook
from tkinter import messagebox


con=sqlite3.connect('library.db')
cur=con.cursor()


class Main(object):
    def __init__(self,master):
        self.master = master

        

        def displayStatistics(evt):
            con=sqlite3.connect('library.db')
            cur=con.cursor()
            count_books= cur.execute("SELECT count(book_id) FROM books").fetchall()
            count_students = cur.execute("SELECT count(student_id) FROM students").fetchall()
            taken_books = cur.execute("SELECT count(book_status) FROM books WHERE book_status=1").fetchall()
            print(count_books)
            self.lbl_book_count.config(text='Total Books in library  : '+str(count_books[0][0]))
            self.lbl_member_count.config(text='Total Students : '+str(count_students[0][0]))
            self.lbl_taken_count.config(text='Books borrowed : '+str(taken_books[0][0]))


            self.borrow_table = ttk.Treeview(self.tab2)
            self.borrow_table['columns'] = ('Book', 'Student', 'Class', 'Roll', 'Date')
            self.borrow_table.heading('#0', text='', anchor='w')
            self.borrow_table.column('#0', width=0, stretch=False)

            self.borrow_table.heading('Book', text='Book Name', anchor='w')
            self.borrow_table.heading('Student', text='Student Name', anchor='w')
            self.borrow_table.heading('Class', text='Class', anchor='w')
            self.borrow_table.heading('Roll', text='Roll Number', anchor='w')
            self.borrow_table.heading('Date', text='Borrow Date', anchor='w')

            self.borrow_table.column('Book', width=180)
            self.borrow_table.column('Student', width=150)
            self.borrow_table.column('Class', width=80)
            self.borrow_table.column('Roll', width=100)
            self.borrow_table.column('Date', width=120)

            self.borrow_table.place(x=140, y=210)

            query = """
                      SELECT books.book_name, students.student_name, students.student_class, students.student_rollnumber, borrows.borrow_date
                      FROM borrows
                      JOIN books ON books.book_name = borrows.book_name
                      JOIN students ON students.student_name = borrows.student_name
                    """
            rows = cur.execute(query).fetchall()
            for row in rows:
              self.borrow_table.insert('', 'end', values=row)
            con.close()    










            




        def displayBooks(self):
            books= cur.execute("SELECT * FROM books").fetchall()
            count=0
            self.list_books.delete(0,END)

            for book in books:
                print(book)
                self.list_books.insert(count,str(book[0])+ " - " +book[1])
                count +=1

            def bookInfo(evt):

                value=str(self.list_books.get(self.list_books.curselection()))
                id=value.split('-')[0]
                book = cur.execute("SELECT * FROM books WHERE book_id=?",(id,))
                book_info=book.fetchall()
                print(book_info)
                self.list_details.delete(0,'end')
                self.list_details.insert(0,"Book Name : "+book_info[0][1])
                self.list_details.insert(1,"Author : "+book_info[0][2])
                self.list_details.insert(2,"Page : "+book_info[0][3])
                self.list_details.insert(3,"Language : "+book_info[0][4])
                if book_info[0][5] ==0:
                    self.list_details.insert(4,"Status : Available")
                else:
                    self.list_details.insert(5,"Status : Not Available")   

            def doubleClick(evt):
                global given_id
                value=str(self.list_books.get(self.list_books.curselection()))
                given_id=value.split('-')[0]
                give_book=GiveBook()
            self.list_books.bind('<<ListboxSelect>>',bookInfo)
            self.tabs.bind('<<NotebookTabChanged>>',displayStatistics)
            self.list_books.bind('<Double-Button->',doubleClick)
            
        #frames
        mainFrame=Frame(self.master)
        mainFrame.pack()
        #top frames
        topFrame= Frame(mainFrame,width=1350,height=70,bg='#f8f8f8',padx=20,relief=SUNKEN,borderwidth=2)
        topFrame.pack(side=TOP,fill=X)
        #centre frame
        centerFrame= Frame(mainFrame,width=1350,relief=RIDGE,bg="#C1E0E0",height=680)
        centerFrame.pack(side=TOP)
        #center left frame
        centerLeftFrame= Frame(centerFrame,width=900,height=700,bg="#C1E0E0",borderwidth=2,relief=SUNKEN)
        centerLeftFrame.pack(side=LEFT)
        #center right frame
        centerRightFrame= Frame(centerFrame,width=450,height=750,bg='#C1E0E0',borderwidth=2,relief=SUNKEN)
        centerRightFrame.pack()

        #search_bar
        search_bar =LabelFrame(centerRightFrame,width=440,height=75,text='Search Box',bg='#9bc9ff')
        search_bar.pack(fill=BOTH)
        self.lbl_search=Label(search_bar,text='Search :',font='calibri 12 bold',bg="#5a626c",fg='white')
        self.lbl_search.grid(row=0,column=0,padx=20,pady=10)
        self.ent_search=Entry(search_bar,width=29,bd=10)
        self.ent_search.grid(row=0,column=1,columnspan=3,padx=10,pady=10)
        self.btn_search=Button(search_bar,text='Search',font='calibri 12',bg='#fcc324',fg='white',
                               command=self.searchBooks)
        self.btn_search.grid(row=0,column=4,padx=20,pady=10)

        #list_bar
        list_bar =LabelFrame(centerRightFrame,width=440,height=175,text='List Box',bg="#fcc324")
        list_bar.pack(fill=BOTH)
        lbl_list=Label(list_bar,text='Sort By',font='times 16 bold',fg='#2488ff',bg='#fcc324')
        lbl_list.grid(row=0,column=2)

        self.listChoice=IntVar()
        rb1=Radiobutton(list_bar,text='All Books',var=self.listChoice,value=1,bg='#fcc324')
        rb2=Radiobutton(list_bar,text='In Library',var=self.listChoice,value=2,bg='#fcc324')
        rb3=Radiobutton(list_bar,text='Borrowed Books',var=self.listChoice,value=3,bg='#fcc324')
        rb1.grid(row=1,column=0)
        rb2.grid(row=1,column=1)
        rb3.grid(row=1,column=2)
        btn_list=Button(list_bar,text='List Books',bg='#2488ff',fg='white',font='arial 12'
                        ,command=self.listBooks)
        btn_list.grid(row=1,column=3,padx=35,pady=10)


        #title and image
        image_bar=Frame(centerRightFrame,width=440,height=350)
        image_bar.pack(fill=BOTH)
        self.title_right=Label(image_bar,text='Welcome to Pi Jam Library',font='calibri 16 bold')
        self.title_right.grid(row=0)
        self.image_library=PhotoImage(file='logo/library image.png')
        self.lblImg=Label(image_bar,image=self.image_library)
        self.lblImg.grid(row=1)

    

        #add book
        self.iconbook=PhotoImage(file='logo/addBook_24x24.png')
        self.btnbook= Button(topFrame,text='Add Book',image=self.iconbook,compound=LEFT,font='calibri 12 bold'
                             ,command=self.addBook)
        self.btnbook.pack(side=LEFT,padx=10)
         #add student
        self.iconmember=PhotoImage(file='logo/add member.png')
        self.btnmember= Button(topFrame,text='Add Student',font='calibri 12 bold',command=self.addStudent)
        self.btnmember.configure(image=self.iconmember,compound=LEFT)
        self.btnmember.pack(side=LEFT,padx=5)
        #give book
        self.icongive=PhotoImage(file='logo/give book.png')
        self.btngive= Button(topFrame,text='Give Book',font='calibri 12 bold',image=self.icongive,compound=LEFT,command=self.giveBook)
        self.btngive.pack(side=LEFT,padx=7)
        #return book
        self.iconreturn=PhotoImage(file='logo/returnbook.png')
        self.btnreturn= Button(topFrame,text='Return Book',font='calibri 12 bold',image=self.iconreturn,compound=LEFT,command=self.returnBook)
        self.btnreturn.pack(side=LEFT,padx=7)


        ###########################################tabs################################################
        #####################################tab1##################################################
        self.tabs= ttk.Notebook(centerLeftFrame,width=900,height=660)
        self.tabs.pack()
        self.tab1_icon=PhotoImage(file='logo/library management.png')
        self.tab2_icon=PhotoImage(file='logo/statistics.png')
        self.tab1=ttk.Frame(self.tabs)
        self.tab2=ttk.Frame(self.tabs)
        self.tabs.add(self.tab1,text='Library Management',image=self.tab1_icon,compound=LEFT)
        self.tabs.add(self.tab2,text='Statistics',image=self.tab2_icon,compound=LEFT)

        #list books
        self.list_books=Listbox(self.tab1,width=40,height=30,bd=5,font='times 12 bold')
        self.sb=Scrollbar(self.tab1,orient=VERTICAL)
        self.list_books.grid(row=0,column=0,padx=(10,0),pady=10,sticky=N)
        self.sb.config(command=self.list_books.yview)
        self.list_books.config(yscrollcommand=self.sb.set)
        self.sb.grid(row=0,column=0,sticky=N+S+E)
        #list details
        self.list_details=Listbox(self.tab1,width=80,height=30,bd=5,font='times 12 bold')
        self.list_details.grid(row=0,column=1,padx=(10,0),pady=10,sticky=N)


        ######################################tab2####################################################
        #statistics
        self.lbl_book_count=Label(self.tab2,text="missing",pady=20,font='Georgia 14 bold')
        self.lbl_book_count.grid(row=0)
        self.lbl_member_count=Label(self.tab2,text="null",pady=20,font='Georgia 14 bold')
        self.lbl_member_count.grid(row=1,sticky=W)
        self.lbl_taken_count=Label(self.tab2,text="empty",pady=20,font='Georgia 14 bold')
        self.lbl_taken_count.grid(row=2,sticky=W)


        #functions
        displayBooks(self)
        displayStatistics(self)



    def addBook(self):
        add=addbook.AddBook()

    def addStudent(self):
        member=addstudent.AddStudent()


    def searchBooks(self):
        value= self.ent_search.get()
        search= cur.execute("SELECT * FROM books WHERE book_name LIKE ?",('%'+value+'%',)).fetchall()
        print(search)
        self.list_books.delete(0,END)
        count=0
        for book in search:
            self.list_books.insert(count,str(book[0])+ "-"+book[1])
            count +=1


    def listBooks(self):
        value = self.listChoice.get()
        if value ==1:
            allbooks= cur.execute("SELECT * FROM books").fetchall()
            self.list_books.delete(0,END)

            count=0
            for book in allbooks:
                self.list_books.insert(count,str(book[0]) +"-"+book[1])
                count +=1
        elif value ==2:
            books_in_library = cur.execute("SELECT * FROM books WHERE book_status =?",(0,)).fetchall()  
            self.list_books.delete(0,END)

            count=0
            for book in books_in_library:
                self.list_books.insert(count,str(book[0]) +"-"+book[1])
                count +=1    

        else:
            taken_books= cur.execute("SELECT * FROM books WHERE book_status =?",(1,)).fetchall()
            self.list_books.delete(0,END)

            count=0
            for book in taken_books:
                self.list_books.insert(count,str(book[0]) +"-"+book[1])
                count +=1 
    

    def giveBook(self):
        give_book = givebook.GiveBook()

    def returnBook(self):
        return_book = returnbook.ReturnBook()    

            
class GiveBook(Toplevel):
    def __init__(self):
     Toplevel.__init__(self)
     self.geometry("650x750+550+200")
     self.title("Lend Book")
     self.resizable(False,False)
     global given_id
     self.book_id=int(given_id)
     query="SELECT * FROM books"
     books= cur.execute(query).fetchall()
     book_list=[]
     for book in books:
         book_list.append(book[1])
     
     
     query2="SELECT * FROM students"  
     students = cur.execute(query2).fetchall()
     student_list=[]
     for student in students:
         student_list.append(student[1])

     query3="SELECT * FROM students"
     students = cur.execute(query3).fetchall()
     class_list=[] 
     for student in students:
         class_list.append(student[2]) 

     query4="SELECT * FROM students"
     students = cur.execute(query4).fetchall()
     rollno_list=[]
     for student in students:
         rollno_list.append(student[3])

     





#########################################################################frames##########################################################################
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
     heading=Label(self.topFrame,text=' Lend Book ',font='Georgia 26 bold',fg='#003f8a',bg='white')
     heading.place(x=290,y=60)
     ####################entries and labels###################################################3
     # book name
     self.book_name=StringVar()
     self.lbl_name= Label(self.bottomFrame,text='BOOK NAME :',font='Georgia 15 bold',fg='white',bg='#fcc324')
     self.lbl_name.place(x=40,y=40)
     self.combo_name=ttk.Combobox(self.bottomFrame,textvariable=self.book_name)
     self.combo_name['values']=book_list
     self.combo_name.current(self.book_id-1)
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
     button=Button(self.bottomFrame,text='Lend Book',command=self.LendBook)
     button.place(x=270,y=200)

    def LendBook(self):
       book_name= self.book_name.get()
       student_name=self.student_name.get()
       student_class=self.student_class.get()
       student_roll_number=self.roll_number.get()
       

       if(book_name and student_name and student_class and student_roll_number !=""):
        try:
            query="INSERT INTO 'borrows' (book_name,student_name,bclass_id,brollnumber_id,borrow_date) VALUES(?,?,?,?,date('now'))"
            cur.execute(query,(book_name,student_name,student_class,student_roll_number))
            con.commit()
            messagebox.showinfo("Success","Successfully updated to Database!",icon='info')
            cur.execute("UPDATE books SET book_status =? WHERE book_id =?",(1,self.book_id))
            con.commit()
        except:
            messagebox.showerror("Error","Can't add to Database",icon='warning')



       else:
           messagebox.showerror("Error","Fields can't be empty",icon='Warning')
                  
   







def main(): 
    root = Tk()
    app = Main(root)
    root.title("Library Manangement System")     
    root.geometry("1350x750+350+200")
    root.iconbitmap('logo/logo.ico')
    root.mainloop()


if __name__ == '__main__':
    main()
