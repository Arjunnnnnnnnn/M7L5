from tkinter import *
from tkinter import messagebox
a=Tk()
a.geometry('400x500')
a.title('Root window')
def no():
    messagebox.showinfo('Khufiya Jaankari', 'Arjun Is ver smart.')


def yes():
    t=Toplevel()
    t.geometry('150x200')
    t.title('Pop up')
    b1=Button(t, text='Dont Click.', command=no)
    b1.pack()
    t.mainloop()
    
b=Button(a, text='Click!', command=yes)
b.pack()
a.mainloop()