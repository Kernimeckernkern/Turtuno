from random import randint


class Spielkarten:
    '''
        Die Klasse Spielkarten beinhaltet den Kartenstapel
        und hat den Überblick wo sich welche Karte befindet.
    '''
    def __init__(self):
        '''Der Kartenstapel mit allen Karten als Liste'''
        self.__k = []
        '''Die Liste mit den Karten die an die Hand (des Spieler) verteilt wurden'''
        self.__verteiltH =[]
        '''Die Liste mit den Karten auf dem Abwurfstapel'''
        self.__raus = []
        '''Die Oberste Karte als String'''
        self.__oberste = ""
        '''Kontrollvariable ob das Spiel vorbei ist'''
        self.__vorbei = False

    def Kartenstapel(self, symbole):
        #Erg.: Eine Liste mit allen Karten ist geliefert.
        #       Dabei gibt es 7 schwarze("s") und 7 rote("r") Karten.
        karten = []
        #symbole = ["v","s","c","b"]
        for i in range(len(symbole)):
            for k in range(1,8):
                karten.append(str(k)+symbole[i])
        self.__k = karten

    def Oberst(self):
        #Eff.: Die Oberste Karte ist zufällig inszeniert
        #       und der Liste self.__raus beigefügt.       
        self.nk = self.__k[randint(0,len(self.__k)-1)]
        self.__oberste = self.nk
        self.__raus.append(self.nk)

    def setO(self, o):
        #Vor.: Als Parameter ist ein String im Format "{Zahl}{Symbol}" gegeben,
        #       wobei nur Zahlen von 1-7 und als Symbol nur v oder s (+ c,b) erlaubt sind.
        #Eff.: self.__oberste ist nun der beigefügte Parameter
        self.__oberste =o
        
    def getvorbei(self):
        #Erg.: self.__vorbei ist geliefert
        return self.__vorbei

    def setvorbei(self, a):
        self.__vorbei = a

    def reset(self):
        self.__k = []
        self.__verteiltH =[]
        self.__raus = []
        self.__oberste = ""
        self.__vorbei = False

    def getSpielKarten(self, w):
        #Vor.: w ist Zahl zwischen 0 und 3
        #Erg.: Bei w=0 ist self.__k geliefert, bei w=1 ist self.__verteiltH geliefert
        #       bei w=2 ist self.__raus geliefert, bei w=3 ist self.__oberste geliefert
        if w == 0:
            return self.__k
        elif w == 1:
            return self.__verteiltH
        elif w == 2:
            return self.__raus
        elif w == 3:
            return self.__oberste

    def mischen(self):
        #Eff.: Ein Satz ist angezeigt. self.__raus besteht nun nur aus der Obersten Karte
        print("oh nein der kartenstaprel ist schon aufgebracuht...\n lass mich das für dich mischern")
        self.__raus = []
        self.__raus.append(self.__oberste)
