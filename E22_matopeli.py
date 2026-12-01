import sys
import random
from PySide6.QtWidgets import QApplication, QGraphicsView, QGraphicsScene
from PySide6.QtGui import QPen, QBrush, QFont
from PySide6.QtCore import Qt, QTimer

#vakiot
OSAN_KOKO = 20 # madon osan koko
RUUDUKON_LEVEYS = 20
RUUDUKON_KORKEUS = 15

class Matopeli(QGraphicsView):
    def __init__(self):
        super().__init__()
        self.setScene(QGraphicsScene(self))
        self.setSceneRect(0,0,OSAN_KOKO*RUUDUKON_LEVEYS, OSAN_KOKO*RUUDUKON_KORKEUS)
        self.setWindowTitle("Matopeli")

        self.ajastin = QTimer(self)
        self.ajastin.timeout.connect(self.paivita_peli)
        self.viive = 500
        self.ajastin.start(self.viive)

        self.mato = [(5, 5), (4, 5), (3, 5)] # madon alkuosat
        self.suunta = (1,0) # madon alkusuunta
        self.ruoka = self.uusi_ruoka() # ruoka
        self.pisteet = 0

    def keyPressEvent(self, event):
        # tähän tulee näppäinten käsittely
        nappain = event.key()
        if nappain in (Qt.Key_Left, Qt.Key_Right, Qt.Key_Up, Qt.Key_Down):
            if nappain == Qt.Key_Left and self.suunta != (1,0):
                self.suunta = (-1,0)
            elif nappain == Qt.Key_Right and self.suunta != (-1,0):
                self.suunta = (1,0)
            elif nappain ==  Qt.Key_Up and self.suunta != (0,1):
                self.suunta = (0,-1)
            elif nappain == Qt.Key_Down and self.suunta != (0,-1):
                self.suunta = (0,1)

        return super().keyPressEvent(event)
        
    def paivita_peli(self):
        x, y = self.mato[0] # madon nykyinen pää. puretaan tuple muuttujiin
        dx, dy = self.suunta # puretaan suuntatuple - tässä vielä kiinteä suunta
        uusi_paa = (x + dx, y + dy)

        # törmäyksen tarkistus
        if uusi_paa in self.mato or uusi_paa[0] < 0 or uusi_paa[0] >= RUUDUKON_LEVEYS or \
            uusi_paa[1] < 0 or uusi_paa[1] >= RUUDUKON_KORKEUS:
            self.ajastin.stop()
            return

        self.mato.insert(0, uusi_paa)
        
        if uusi_paa == self.ruoka: #onko madon uusi pää samat koordinaatit kuin ruoka
            self.ruoka = self.uusi_ruoka()
            self.pisteet += 1
            self.viive = self.viive * 0.9 # pienennetään viivettä 10% 
            self.ajastin.setInterval(self.viive)
        else:
            self.mato.pop() # madon hännän poisto aina jos ei törmätä ruokaan

        self.piirra_peli()


    def piirra_peli(self):
        self.scene().clear()

        for osa in self.mato: # piirretään madon osat
            x, y = osa # puretaan osa-tuplesta x ja y
            self.scene().addRect(x*OSAN_KOKO, y*OSAN_KOKO, OSAN_KOKO, OSAN_KOKO, QPen(Qt.black), QBrush(Qt.green))

        rx, ry = self.ruoka
        self.scene().addRect(rx*OSAN_KOKO, ry*OSAN_KOKO, OSAN_KOKO, OSAN_KOKO, QPen(Qt.black), QBrush(Qt.red))

        self.scene().addText(f"Pisteet: {self.pisteet}", QFont("Ariar", 12))

    def uusi_ruoka(self):
        while True:
            x = random.randint(0, RUUDUKON_LEVEYS-1) # ruoka x-koordinaatti
            y = random.randint(0, RUUDUKON_KORKEUS-1) # ruoka y-koordinaatti
            if (x,y) not in self.mato: # jos uusi ruoka ei ole mikään madon koordinaateista -> return
                return (x,y)

def main():
    sovellus = QApplication(sys.argv) # tehdään olio luokasta QApplication
    ikkuna = Matopeli() # olio luokasta Matopeli
    ikkuna.show() # kutsutaan ikkunaoliolle metodia show()
    sys.exit(sovellus.exec()) # kutsutaan sovellusoliolle metodia exec() -> suorita. Paluuarvo järjestelmälle

if __name__=="__main__":
    main()