from tkinter import *
from tkinter import messagebox

def clickleft_2(event):
    messagebox.showinfo("마우스", "마우스 왼쪽 버튼이 두번 클릭됨")


window = Tk()

window.bind("<Double-Button-1>", clickleft_2)

window.mainloop()
