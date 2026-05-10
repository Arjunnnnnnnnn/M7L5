from tkinter import *
from tkinter import messagebox

a=Tk()
a.geometry('600x500')
a.configure(bg='white')
a.title('Denominations calculator')




def maintop():
    
    t=Toplevel()
    t.title('Calculator')
    t.geometry('400x300')
    t.configure(bg='cyan')
    
    e1=Entry(t)
    e1.place(x=150, y=150)
    l=Label(t, text='Enter the amount:')
    l.place(x=150, y=120)
    l2000=Label(t, text='2000 rupee notes : ', bg='light blue')
    l2000.place(x=90, y=230)
    l500=Label(t, text='500 rupee notes : ', bg='light blue')
    l500.place(x=90, y=250)
    l100=Label(t, text='100 rupee notes : ', bg='light blue')
    l100.place(x=90, y=280)
    t1=Entry(t)
    t1.place(x=190, y=230)
    t2=Entry(t)
    t2.place(x=190, y=250)
    t3=Entry(t)
    t3.place(x=190, y=280)
    def error():
        messagebox.showerror('Error', 'Please enter proper value.')
    def calc():
        try:
            x=int(e1.get())
            global message
            n2000=x//2000
            x%=2000

            n500=x//500
            x%=500

            n100=x//100

            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)

            t1.insert(END, str(n2000))
            t2.insert(END, str(n500))
            t3.insert(END, str(n100))





        except ValueError:
            error()
            
    b1=Button(t, text='Calculate Denominations', command=calc)
    b1.place(x=130, y=200)

    

    t.mainloop()

def sadtop():
    t=Toplevel()
    t.title(':(')
    t.geometry('200x100')
    Label(t, text='OK! BYE... :(').pack()
    t.mainloop()
def s1():
    x=messagebox.askquestion("Query", 'Do you want to proceed?')
    if x=='no':
        sadtop()
    else:
        maintop()




l1=Label(a, text='WELCOME TO THE DENOMINATIONS CALCULATOR!', width= 200, height=300, font=45).pack(side=TOP)
b1=Button(a, text='Begin', command=s1)
b1.place(x=285, y=450)
a.mainloop()