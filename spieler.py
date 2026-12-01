#Uno.py
from random import *
from spielstapel import *
from time import sleep


class Spieler():
    '''Diese Klasse beschreibt einen Spieler oder eine KI'''
    def __init__(self,spielkarten, echt):
        #Vor.: Eine Instanz der Klasse Spielkarten und ein boolean,
        #       ob der Spieler echt ist, ist gegeben.
        self.__spielkarten = spielkarten
        self.__hand = []
        self.__anz = 0
        self.__real = echt
        '''self.__kik ist die Karte, die die KI ablegen will'''
        self.__kik = ""

    def resett(self):
        self.__hand = []
        self.__anz = 0

    def KI(self, f):
        #Vor.: f ist eine Zahl
        #Erg.: für f=0 ist wenn die KI legen kann a geliefert sonst z
        #       für jedes andere f ist self.__kik geliefert
        if f == 0:
            for a in self.__hand:
                if a[1] == self.__spielkarten.getSpielKarten(3)[1] or a[0] == self.__spielkarten.getSpielKarten(3)[0]:
                    self.__kik = a
                    return "a"
            else:
                return "z"
        return self.__kik

    def getSpieler(self, a):
        #Vor.: a ist 0 oder 1
        #Erg.: Für a = 0 ist die Anzahl der Karten des Spielers retourniert.
        #       Für a = 1 ist die Liste der Hand des Spielers geliefert.
        if a == 0:
            return self.__anz
        elif a == 1:
            return self.__hand

    def entscheidung(self):
        #Eff.: Wenn der Spieler echt ist muss er einen Input geben, wenn nicht gibt die KI ihn.
        #       Bei input "a" ist die Funktion ablegen() aufgerufen.
        #       Bei "z" ist ziehen() aufgerufen und bei allem anderen entscheidung().
        '''print("deine Hande: "+str(self.__hand)+"\noch loszuwerden: "+str(self.__anz))'''
        print("Oberste: "+str(self.__spielkarten.getSpielKarten(3)))
        if self.__real== True:
            ent = input("also a oder z?: ") 
        else:
            ent = self.KI(0)
        if ent == "a":
            self.ablegen(self.KI(1))
        elif ent == "z":
            self.ziehen()
        else:
            print("Spiel ordentlich")
            self.entscheidung()

    def ablegen(self,karte):
        #Vor.: Als Parameter ist ein String im Kartenformat("{Zahl}{v oder s}") gegeben.
        #Eff.: Kann man die Karte ablegen, so ist sie abgelegt, also der Hand entfernt 
        #       und der Liste raus beigefügt. Zudem ist sie nun Oberste und die Anzahl der Karten
        #       der Hand ist um 1 reduziert.
        #       Kann man dies nicht aber die Karte ist in der Hand des Spielers,
        #       so ist eine Anzeige gegeben
        #       Passiert dies alles nicht, so ist eine Anzeige gegeben und die Funktion ablegen ist aufgerufen
        #       Ist die Hand des Spielers leer, so ist das Spiel vorbei und eine Anzeige ist gegeben.
        a = karte
        if a in self.__hand:
            if a[1] == self.__spielkarten.getSpielKarten(3)[1] or a[0] == self.__spielkarten.getSpielKarten(3)[0]:
                print("na klaro")
                self.__hand.remove(a)
                self.__anz = self.__anz - 1
                self.__spielkarten.getSpielKarten(2).append(a)
                self.__spielkarten.getSpielKarten(1).remove(a)
                self.__spielkarten.setO(a)
            else:
                print("geht nicht")
        else:
            print("haha bist du lustig")
            self.ablegen()
        if self.__anz == 0:
            self.__spielkarten.setvorbei(True)
            print("das Spiel ist vorbei du hast gewonnen")

    def ziehen(self):
        #Eff.: Eine Karte ist gezogen, also der Hand zufällig vom Kartenstapel hinzugefügt und
        #       der Liste über die Verteilung der Handkarten beigefügt. Zudem ist die Anzahl
        #       der Handkarten des Spielers um 1 erhöht.
        #       Ist nur noch eine Karte zum Ziehen da, so ist diese die neue Karte und der Stapel
        #       ist gemischt. Schließlich folgt eine Anzeige.
        a = self.__spielkarten.getSpielKarten(0)[:]
        for t in self.__spielkarten.getSpielKarten(1):
            if t in a:
                a.remove(t)
        for p in self.__spielkarten.getSpielKarten(2):
            if p in a:
                a.remove(p)
        if len(a) == 1:
            nk = a[0]
            self.__spielkarten.mischen()
        else:
            nk = a[randint(0, len(a)-1)]
        self.__hand.append(nk)
        self.__anz = self.__anz +1
        self.__spielkarten.getSpielKarten(1).append(nk)
        print("neue Karte: "+nk)
        print("erfolgreich gezogen")
