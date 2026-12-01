from turtle import *


class TKarten:
    '''
    Diese Klasse beinhaltet das Werkzeug für die Turtle zum erstellen des Spielfeldes 
    '''

    def __init__(self, t):
        #Vor.: Als Parameter ist eine Instanz der Turtle gegeben
        self.t = t
        self.__zahlen = ["",self.eins,self.zwei,self.drei,self.vier,self.funf,self.sechs,self.sieben]
        self.__kartenPos = []

    def zahl(self):
        #Erg.: Die Liste self.__zahlen ist geliefert
        return self.__zahlen

    def getPositionen(self):
        #Erg.: Die Liste self.__kartenPos ist geliefert
        return self.__kartenPos

    def clearPositionen(self):
        #Eff.: Die Liste self.__kartenPos ist wieder leer. 
        #Erg.: Die Liste self.__kartenPos ist returniert.
        self.__kartenPos = []
        return self.__kartenPos

    def Karte(self,a,farbe,b):
        #Vor.: Als Parameter sind die Kantenlänge a(hochkant ohne Ecken),
        #       die Farbe und die Funktion der zugehörigen Zahl der Karte gegeben.
        #       Bei der Funktion sind nur die Werte von self.__zahlen[1:] erlaubt.
        #Eff.: Eine Karte mit der gewünschten Zahl in der gewünschten Farbe ist gemalt.
        #       self.__kartenPos sind die Startpositionen der Turtle bei jeder Karte angehängt.
        self.t.fillcolor("white")
        self.t.begin_fill()
        for i in range(2):
            self.t.fd(a/2)
            self.t.circle(0.4*a,90)
            self.t.fd(a)
            self.t.circle(0.4*a,90)
        self.t.end_fill()
        self.__kartenPos.append(self.t.position())
        self.t.penup()
        self.t.seth(90)
        self.t.fd(0.2*a)
        self.t.rt(90)
        self.t.fd(0.1*a)
        self.t.seth(0)
        self.t.pendown()
        self.t.pensize(10)
        self.t.color(farbe)
        b(a)
        self.t.hideturtle()
        self.t.color("black")
        self.t.pensize(1)
        self.t.seth(0)

    def clearK(self, a):
        #Vor.: a ist eine Zahl
        #Eff.:Eine weiß gefüllte Karte ist gemalt mit der Kantenlänge a(hochkant ohne Beachtung der Ränder)
        self.t.fillcolor("white")
        self.t.begin_fill()
        for i in range(2):
            self.t.fd(a/2)
            self.t.circle(0.4*a,90)
            self.t.fd(a)
            self.t.circle(0.4*a,90)
        self.t.end_fill()

    def eins(self,a):
        #Vor.: a ist eine Zahl
        #Eff.: Die Zahl 1 ist in Abhängigkeit von a gemalt.
        self.t.lt(90)
        self.t.fd(0.6*a)
        self.t.lt(135)
        self.t.fd(0.2*a)
        self.t.hideturtle()

    def zwei(self,a):
        #Vor.: a ist eine Zahl
        #Eff.: Die Zahl zwei ist in Abhängigkeit von a gemalt.
        self.t.fd(0.4*a)
        self.t.backward(40)
        self.t.lt(45)
        self.t.fd(0.25*a)
        self.t.circle(0.2*a,200)
        self.t.hideturtle()

    def drei(self,a):
        #Vor.: a ist eine Zahl
        #Eff.: Die Zahl 3 ist in Abhängigkeit von a gemalt.
        self.t.circle(0.2*a,180)
        self.t.seth(0)
        self.t.circle(0.2*a,180)

    def vier(self,a):
        #Vor.: a ist eine Zahl
        #Eff.: Die Zahl 4 ist in Abhängigkeit von a gemalt.
        self.t.seth(90)
        self.t.fd(0.6*a)
        self.t.lt(135)
        self.t.fd(0.45*a)
        self.t.lt(135)
        self.t.fd(0.4*a)

    def funf(self,a):
        #Vor.: a ist eine Zahl
        #Eff.: Die Zahl 5 ist in Abhängigkeit von a gemalt.
        self.t.pu()
        self.t.fd(0.2*a)
        self.t.pendown()
        self.t.seth(0)
        self.t.circle(0.2*a,200)
        self.t.seth(90)
        self.t.fd(0.2*a)
        self.t.rt(90)
        self.t.fd(0.4*a)

    def sechs(self,a):
        #Vor.: a ist eine Zahl
        #Eff.: Die Zahl 6 ist in Abhängigkeit von a gemalt.
        self.t.penup()
        self.t.lt(90)
        self.t.fd(0.7*a)
        self.t.pendown()
        self.t.lt(90)
        self.t.circle(0.4*a,180)
        self.t.circle(0.2*a,240)

    def sieben(self,a):
        #Vor.: a ist eine Zahl
        #Eff.: Die Zahl 7 ist in Abhängigkeit von a gemalt.
        self.t.seth(60)
        self.t.fd(0.6*a)
        self.t.seth(180)
        self.t.fd(0.3*a)

    def zieh(self,a):
        #Vor.: a ist eine Zahl
        #Eff.: Das Wort ziehen ist geschrieben.
        self.t.write("ziehen")

    def sprung(self,x,y):
        #Vor.: x,y sind Integer und beschreiben zusammen einen Punkt.
        #Eff.: Die Turtle ist nun an diesem Punkt ohne eine Spur gelassen zu haben.
        self.t.penup()
        self.t.goto(x,y)
        self.t.pendown()

    def clear(self):
        #Eff.: Das Gemalte der Turtle ist verschwunden.
        self.t.clear()
