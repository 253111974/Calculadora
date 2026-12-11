import sys
from PyQt5 import QtWidgets, uic
from dataclasses import dataclass
from PyQt5.QtGui import QPixmap

@dataclass
class Pregunta:
    pregunta: str
    opciones: list[str]

class quiz (QtWidgets.QMainWindow):

    preguntaUno=Pregunta("1. ¿Qué empacas primero?",["Tenis cómodos.","Una cámara o un libro.","Lentes de sol."])
    preguntaDos=Pregunta("2.¿Cómo eliges destino?",["Donde haya aventura.","Donde haya historia y museos.","Donde se coma rico."])
    preguntaTres=Pregunta("3. ¿Tu transporte favorito?",["Camioneta o bicicleta.","Tren panorámico.","Avión directo."])
    preguntaCuatro=Pregunta("4. ¿Qué haces si llueve?",["Salgo con impermeable.","Entro a una cafetería local.","Me quedo descansando."])
    preguntaCinco=Pregunta("5. ¿Tu horario en vacaciones?",["Despierto al amanecer.","Ruta tranquila por la mañana.","Sin alarma ni reloj."])

    preguntas=[preguntaUno,preguntaDos,preguntaTres,preguntaCuatro,preguntaCinco]
    preguntaActual: Pregunta
    indicePregunta = 0
    personalidad = 0

    def __init__(self):
        super().__init__()
        uic.loadUi('quiz.ui', self) 

        self.aceptar.clicked.connect(self.Aceptar)
        self.preguntaActual = self.preguntas[self.indicePregunta]
        self.pregunta.setText(self.preguntaActual.pregunta)
        self.pregunta1.setText(self.preguntaActual.opciones[0])
        self.pregunta2.setText(self.preguntaActual.opciones[1])
        self.pregunta3.setText(self.preguntaActual.opciones[2])
        self.reinicio.clicked.connect(self.reiniciar)
        self.reinicio.hide()

    def Aceptar(self):
        self.reinicio.hide()
        if self.pregunta1.isChecked():
            self.personalidad += 1
        elif self.pregunta2.isChecked():
            self.personalidad += 2
        elif self.pregunta3.isChecked():
            self.personalidad += 3
        else:
            return

        self.indicePregunta += 1
        if self.indicePregunta < len(self.preguntas):
            self.pregunta.setText(self.preguntas[self.indicePregunta].pregunta)
            self.pregunta1.setText(self.preguntas[self.indicePregunta].opciones[0])
            self.pregunta2.setText(self.preguntas[self.indicePregunta].opciones[1])
            self.pregunta3.setText(self.preguntas[self.indicePregunta].opciones[2])
        else:
            self.pregunta.hide()   
            self.pregunta1.hide()  
            self.pregunta2.hide()  
            self.pregunta3.hide()  
            self.aceptar.hide()
            self.reinicio.show()
            if self.personalidad <=7:
                self.imagen.setPixmap(QPixmap("EstrategaAnalítico.jpg"))
            elif self.personalidad <= 12:
                self.imagen.setPixmap(QPixmap("ExploradorCreativo.jpg"))
            else:
                self.imagen.setPixmap(QPixmap("ConectorEmpático.jpg"))

    def reiniciar(self):
        self.imagen.clear()
        self.indicePregunta = 0
        self.personalidad = 0
        self.preguntaActual = self.preguntas[self.indicePregunta]
        self.pregunta.setText(self.preguntaActual.pregunta)
        self.pregunta1.setText(self.preguntaActual.opciones[0])
        self.pregunta2.setText(self.preguntaActual.opciones[1])
        self.pregunta3.setText(self.preguntaActual.opciones[2])
        self.pregunta.show()
        self.pregunta1.show()
        self.pregunta2.show()
        self.pregunta3.show()
        self.aceptar.show()
        self.reinicio.hide()

app = QtWidgets.QApplication(sys.argv)
ventana=quiz()
ventana.show()  
sys.exit(app.exec())