from tkinter import *
from turtle import *
from Gefechtsstation2 import *
f = Tk()
f.title("wichtige Spielvorbereitungen")
f.geometry("600x700")
farben = ["violett","schwarz","cyan","blau"]
def auswahl():
    print("Der fun beginnt")
def begin():
    symbole = v.get()+s.get()+cyan.get()+blau.get()
    l = []
    for k in symbole:
        if k != " ":
            l.append(k)
    if len(l) < 2:
        def buttonOkClick():
            tkFensterFehler.destroy()
        # Neues Fenster öffnen
        tkFensterFehler = Toplevel()
        tkFensterFehler.title('So Nicht!')
        #tkFensterFehler.geometry('200x80')
        # Label mit der Fehlermeldung
        labelFehler = Label(master=tkFensterFehler,
                            text='Du Spast brauchst min 2 Farben')
        labelFehler.grid(column = 0, row=0, padx=10,pady=10)
        # Button zum Schließen des Fensters
        buttonOk = Button(master=tkFensterFehler, text='ok',
                          command=buttonOkClick , width=30 )
        buttonOk.grid(column = 0, row=1,pady=10)
    else:
        f.destroy()
        g = Gefechtsstation(l)
        g.Spielanfang()
label = Label(master=f, text="Fülle es aus für dein perfektes Battlle")
label.place(x=200, y=10)
r = Frame(master=f, bg = "white")
r.place(x=100, y= 40, width=400, height=400)
label = Label(master=r, text="Spielfarben:")
label.place(x= 10, y= 40)
v = StringVar()
s = StringVar()
cyan = StringVar()
blau = StringVar()
ff = Frame(master=r, bg = "white")
ff.place(x=120,y= 30)
farbenliste = []
for i in range(4):
    farbenliste.append(Label(master=ff,text=farben[i]))
    farbenliste[i].grid(column=i,row=1, padx=10, pady=1)
b1 = Checkbutton(master=ff, anchor='center',bg = "white",
                         offvalue="", onvalue="v", variable=v)
b1.select()
b1.grid(column= 0, row=2, padx=10, pady=1)
b2 = Checkbutton(master=ff, anchor='center',bg = "white",
                         offvalue="", onvalue="s", variable=s,
                           command=auswahl)
b2.select()
b2.grid(column= 1, row=2, padx=10, pady=1)
b3 = Checkbutton(master=ff, anchor='center',bg = "white",
                         offvalue="", onvalue="c", variable=cyan,
                           command=auswahl)
b3.grid(column= 2, row=2, padx=10, pady=1)
b4 = Checkbutton(master=ff, anchor='center',bg = "white",
                         offvalue="", onvalue="b", variable=blau,
                           command=auswahl)
b4.grid(column= 3, row=2, padx=10, pady=1)
begin = Button(master=f, text="Start", bg = "cyan", fg="blue", command = begin)
begin.place(x=200,y=500, width=200, height=100)
f.mainloop()
