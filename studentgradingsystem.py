from tkinter import *
from tkinter import messagebox
root=Tk()
root.title("student grading system ")
root.geometry("800x1000")
root.configure(bg="pink")

def calculate():
    name=e1.get()
    maths=float(e3.get())
    science=float(e4.get())
    english=float(e5.get())
    total_marks=maths+science+english
    percentage=total_marks/300*100
    print("your calculated percentage is "+str(percentage))
    t1.insert("end-1c","name: "+str(name)) 
    t1.insert("end-1c","\n")
    t1.insert("end-1c",percentage)
    if percentage>80 and percentage<100:
        grade="A"
    elif percentage>70 and percentage<80:
        grade="B"
    elif percentage>60 and percentage<70:
        grade="C"
    elif percentage>50 and percentage<60:
        grade="D"
    elif percentage>0 and percentage<50:
        grade="F"
    t1.insert("end-1c","\n")
    t1.insert("end-1c","your grade is "+str(grade))
    t1.insert("end-1c","\n")
    t1.insert("end-1c","\n")

def save_student():
    file=open("studentgradingsystem.txt","a")
    file.write(t1.get("1.0","end-1c"))
    file.close()
    messagebox.showinfo("saved","your details have been succesfully saved ")



l1=Label(text="student grading system",width=30,height=2)
l1.place(x=200,y=100)

l2=Label(text="enter your name ",width=30,height=2)
l2.place(x=100,y=200)

l3=Label(text="enter your roll number ",width=30,height=2)
l3.place(x=100,y=300)

l4=Label(text="score in maths",width=30,height=2)
l4.place(x=100,y=400)

l5=Label(text="score in english",width=30,height=2)
l5.place(x=100,y=500)

l6=Label(text="score in science ",width=30,height=2)
l6.place(x=100,y=600)

b1=Button(text="calculate grade",width=20,height=2,command=calculate)
b1.place(x=150,y=700)

b2=Button(text="save student",width=20,height=2,command=save_student)
b2.place(x=400,y=700)

e1=Entry(width=30)
e1.place(x=500,y=200)


e2=Entry(width=30)
e2.place(x=500,y=300)


e3=Entry(width=30)
e3.place(x=500,y=400)


e4=Entry(width=30)
e4.place(x=500,y=500)


e5=Entry(width=30)
e5.place(x=500,y=600)

t1=Text(width=30,height=5)
t1.place(x=300,y=800)



root.mainloop()