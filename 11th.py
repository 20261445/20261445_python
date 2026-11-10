'''
from tkinter import *
from PIL imoport Image, ImageTk, Imageops
window = Tk()

btnlist = [None] * 3

for i in range(0, 3):
    btnlist[i] = Button(window, text="버튼 " + str(i + 1))

for btn in btnlist:
    btn.pack(side=TOP, fill=X, padx=10, pady=10, ipadx=10, ipady=10)

window.mainloop()
'''

from tkinter import *

btnlist = [None] * 9
fnameList = ["랜덤1.gif", "랜덤2.gif", "랜덤3.gif", "랜덤4.gif", "랜덤5.gif", "랜덤6.gif", "랜덤7.gif", "랜덤8.gif", "랜덤9.gif"]
photoList = [None] * 9
i, k = 0, 0
xPos, yPos = 0, 0
num = 0

window = Tk()
window.geometry("210x210")

for i in range(0, 9):
    photoList[i] = PhotoImage(file="gif/" + fnameList[i])
    btnlist[i] = Button(window, image=photoList[i])

for i in range(0, 3):
    for k in range(0, 3):
        btnlist[num].place(x=xPos, y=yPos)
        xPos += 70
        num += 1
    xPos = 0
    yPos += 70

window.mainloop()

