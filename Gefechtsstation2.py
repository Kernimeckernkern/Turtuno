from spieler import *
from unokartenT import *
from turtle import *


class Gefechtsstation:
    '''Diese Klasse malt das Spielfeld und regelt das Spiel.'''
    def __init__(self,symbole):
        self.symbole= symbole
        # funktioniert nicht wegen tk scheiße
        bgpic("gif.gif")
        setup(width = 1.0, height = 1.0)
        title("Definitiv bestes Kartenspiel der Welt")
        self.gk = ""
        self.gespielt = False
        self.__breite = window_width()
        self.__farbi = {"v":"purple", "s":"black", "c":"cyan","b":"blue"}
        #für den pZstapel
        self.t = Turtle()
        self.t.speed(0)
        self.t1 = TKarten(self.t)
        #für die Oberste
        self.turt = Turtle()
        self.turt.speed(0)
        self.t2 = TKarten(self.turt)
        self.zahlen1 = self.t2.zahl()
        #für die Hand
        self.turti = Turtle()
        self.turti.speed(0)
        self.tH = TKarten(self.turti)
        self.zahlenH = self.tH.zahl()
        #Spielkarten und Spieler
        self.spiel = Spielkarten()
        self.s1 = Spieler(self.spiel, True)
        self.s2 = Spieler(self.spiel, False)
    def pZ(self):
        #Eff.: Der Ziehstapel ist gemalt.
        self.t1.sprung(85,40)
        self.t1.Karte(100,"blue", self.t1.zieh)
    def pO(self,o):
        #Vor.: Die Oberste ist als string im Kartenformat gegeben.
        #Eff.: Die Oberste ist gemalt und die vorherige wurde gelöscht.
        self.t2.clear()
        self.t2.sprung(-65,40)
        farbe = self.__farbi[o[1]]
        self.t2.Karte(100,farbe,self.zahlen1[int(o[0])])
    def pH(self,karte):
        '''self.tH.sprung(karte,-250)
        self.turti.color("white")
        self.turti.fillcolor("white")
        self.turti.begin_fill()
        self.turti.seth(0)
        for b in range(2):
            self.turti.fd(130)
            self.turti.lt(90)
            self.turti.fd(180)
            self.turti.lt(90)
        self.turti.end_fill()
        self.turti.color("black")'''
        self.tH.sprung(karte+40, -250)
        self.tH.clearK(100)
        self.turti.color("black")
    def pHand(self,hand):
        #Vor.: die Hand des Spielers ist als Liste gegeben
        #Eff.: Die Hand ist gemalt. Ist geklickt worden, so ist die Funktion Anzeige aufgerufen
        #Erg.: Ist die Hand leer, so ist None geliefert.
        self.tH.clear()
        liH = []
        l = len(hand)
        if l == 0:
            return None
        kordikarten = []
        self.tH.clearPositionen()
        a = 130
        borderl = -(a*(l/2))
        self.tH.sprung(borderl,-250)
        for i in range(l):
            k = hand[i]
            t = self.turti.position()
            liH.append(self.tH.Karte(100,self.__farbi[k[1]],self.zahlenH[int(k[0])]))
            '''if k[1]=="r":
                liH.append(self.tH.Karte(100,"red",self.zahlenH[int(k[0])]))
            elif k[1]=="s":
                liH.append(self.tH.Karte(100,"black",self.zahlenH[int(k[0])]))'''
            kordikarten = self.tH.getPositionen()
            self.turti.penup()
            self.turti.goto(t)
            self.turti.fd(150)
            self.turti.pendown()
        if self.spiel.getvorbei():
            return None
        self.gespielt = False

        def spielfortsetzung(d):
            self.s1.ablegen(self.gk)
            self.gespielt = True
            self.pH(d)
            self.pO(self.spiel.getSpielKarten(3))
            if self.gespielt ==True:
                self.Gegnerzug()
            self.pHand(self.s1.getSpieler(1))

        def auswahl(dx,dy):
            #Vor.: dx,dy sind Interger und beschreiben eine Koordinate
            #Eff.: Liegen die Koordinaten im Ziehstapel so ist gezogen worden. Liegen sie in der Hand,
            #       so ist die angeklickt Karte abgelegt.
            #       Danach jeweils ist die Funktion Gegnerzug() und pHand() aufgerufen.
            #       Liegen sie außerhalb passiert nichts.
            if self.gespielt == True:
                return None
            if dy > 40 and dy < 220:
                if dx >45 and dx<175:
                    self.s1.ziehen()
                    self.Gegnerzug()
                    self.pHand(self.s1.getSpieler(1))
            if dy>-250 and dy < -70:
                for ka in range(1,len(kordikarten)):
                    if dx > kordikarten[ka-1][0]-40 and dx < kordikarten[ka][0]-60:
                        print ("zeigt auf Karte"+ str(ka))
                        self.gk = hand[ka-1]
                        if self.gk[1] == self.spiel.getSpielKarten(3)[1] or self.gk[0] == self.spiel.getSpielKarten(3)[0]:
                            spielfortsetzung(kordikarten[ka-1][0]-40)
                if dx > kordikarten[-1][0]-40 and dx < kordikarten[-1][0]+90:
                    print("letzte")
                    self.gk = hand[-1]
                    if self.gk[1] == self.spiel.getSpielKarten(3)[1] or self.gk[0] == self.spiel.getSpielKarten(3)[0]:
                        spielfortsetzung(kordikarten[-1][0]-40)
        screen = self.turti.getscreen()
        screen.onclick(auswahl)
        screen.listen()
    def pG(self,a):
        #Vor.: a ist ein string
        #Eff.: a ist oben am Bildschirm geschrieben.
        ht()
        clear()
        penup()
        goto(0,300)
        pendown()
        write(a,move=False, align="center",font=("Arial",10,"normal"))
    def Gegnerzug(self):
        #Eff.: Hat ein Spieler keine Karten mehr, so ist die Funktion Ende aufgerufen.
        #       Der Gegner ist am Zug, also ist pG aufgerufen, eine gibt kurze Verzögerung von 3 sek,
        #       die Funktionen anzeige, pO und pG sind aufgerufen.
        if self.spiel.getvorbei()==True:
            self.Ende("Du hat gewonnen!!!")
        else:
            print(30*"*"+"\nSpieler 2 :")
            self.pG("ich arbeite daran dich fertig zu machen\n WARTE KURZ")
            #sleep(3)
            self.s2.entscheidung()
            self.pO(self.spiel.getSpielKarten(3))
            self.pG("Dein Gegner hat noch "+str(self.s2.getSpieler(0))+" Karten")
            if self.spiel.getvorbei()==True:
                self.Ende("Ich habe dich besiegt!!! MUHAHAH \n Du hattest noch:")
    def Ende(self, text):
        #Vor.: Als Parameter ist ein String gegeben
        #Eff.: Das Spiel ist vorbei, das Spielfeld ist aufgeräumt und es gibt eine Endanzeige(im Fenster und in der Konsole).
        print("das hat aber spaß gemacht!!!!")
        self.t.clear()
        self.turt.clear()
        self.turti.clear()
        reset()
        ht()
        write(text,move=False, align="center",font=("Arial",30,"normal"))
        #noch zu machen damit es nochmehr fun wird
        def button(x,y,text):
            pu()
            goto(x,y)
            pd()
            color("cyan")
            begin_fill()
            for i in range(2):
                fd(120)
                lt(90)
                fd(40)
                lt(90)
            end_fill()
            pu()
            goto(x+60,y+5)
            pd()
            color("blue")
            write(text,move=False, align="center",font=("Arial",16,"normal"))
        button(-150,135, "nochmal")
        button(30,135, "schluss")
        def click(x,y):
            if self.spiel.getvorbei() == True:
                if y > 135 and y < 175:
                    if x > -150 and x < - 30:
                        print("yas neue Runde")
                        self.turti.clear()
                        self.spiel.reset()
                        self.s1.resett()
                        self.s2.resett()
                        clear()
                        color("black")
                        self.Spielanfang()
                    elif x > 30 and x < 160:
                        bye()
        s = Screen()
        s.onclick(click)
        s.listen()
    def Spielanfang(self):
        #Eff.: Das Spiel beginnt, also ist die Oberste geschaffen und gezeichnet. Sowie der Ziehstapel
        #       und jedem Spieler ist eine Hand von 5 Karten beigefügt. Zudem ist pHand() aufgerufen. 
        self.spiel.Kartenstapel(self.symbole)
        self.spiel.Oberst()
        self.pZ()
        print(self.spiel.getSpielKarten(3))
        self.pO(self.spiel.getSpielKarten(3))
        for j in range(5):
            self.s1.ziehen()
            self.s2.ziehen()
        print(self.spiel.getSpielKarten(0))
        self.pHand(self.s1.getSpieler(1))

"""g = Gefechtsstation("s")
g.Spielanfang()"""
