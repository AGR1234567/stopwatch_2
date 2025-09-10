from tkinter import*
import time
from tkinter import messagebox

window = Tk()
window.title('Stopwatch')
window.geometry('300x250')

h = StringVar()
m = StringVar()
s = StringVar()
h.set('00')
m.set('00')
s.set('00')

def submit():
    try:
        temp = int(h.get())*3600 + int(m.get())*60 + int(s.get())
    except:
        print('Please input the right value')
    while temp > -1:
        mins, secs = divmod(temp, 60)
        hrs = 00
        if mins > 60:
            hrs, mins = divmod(mins, 60)
        h.set('{00:2d}'.format(hrs))
        m.set('{00:2d}'.format(mins))
        s.set('{00:2d}'.format(secs))
        window.update()
        time.sleep(1)
        b.config(state = DISABLED)
        if temp == 00:
            messagebox.showinfo('TimeCountdown', 'Time is up')
        temp -= 1

he = Entry(window, textvariable = h, width = 3, font = ('Arial', 18, ''))
me = Entry(window, textvariable = m, width = 3, font = ('Arial', 18, ''))
se = Entry(window, textvariable = s, width = 3, font = ('Arial', 18, ''))
b = Button(window, text = 'Set countdown time', bd = 5, command = submit)
he.place(x = 75, y = 50)
me.place(x = 125, y = 50)
se.place(x = 175, y = 50)
b.place(x = 83, y = 150)
window.mainloop()