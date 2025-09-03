from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QHBoxLayout, QLineEdit, QVBoxLayout, QGridLayout, QSizePolicy, QFormLayout, QStackedLayout, QMessageBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QPixmap, Qt, QIcon
import os

from functools import partial

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("App Juego Tres en Raya")
        self.setup_stacked()
        self.current_player = 'X'  # Empieza el jugador X
        self.board = [['' for _ in range(3)] for _ in range(3)]  # Tablero de juego

    def setup_stacked(self):
        stack = QStackedLayout()

        ### Página 1
        page1_layout = QVBoxLayout()
        page1_layout_boton = QHBoxLayout()
        page1_layout_imagen = QHBoxLayout()
        page1_layout_titulo = QHBoxLayout()
        page1_layout_entradas = QGridLayout()
        
        # Foto
        self.bolita_palito = QLabel(self)
        imagen_b_p = os.path.join(os.path.dirname(__file__), 'imagenes_3', 'tic_tac_toe.png') 
        bolita_pal_f = QPixmap(imagen_b_p) 
        pixmap = QPixmap(bolita_pal_f)
        scaled_pixmap_bol_pal = pixmap.scaled(100, 150, Qt.KeepAspectRatio, Qt.SmoothTransformation) # Ajustar tamaño de la imagen
        self.bolita_palito.setPixmap(scaled_pixmap_bol_pal)

        # Botones y entradas 
        btn_jugar = QPushButton("Jugar")
        btn_jugar.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        btn_jugar.clicked.connect(lambda: stack.setCurrentIndex(1)) # Cambia a la página 2
        
        linea_1= QLabel("Jugador X:")
        linea_2 = QLabel("Jugador O:")
        linea_titul = QLabel("TRES EN RAYA")

        self.entrada_1 = QLineEdit()
        self.entrada_1.setPlaceholderText("Nombre del jugador X")
        self.entrada_1.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed) # expande o deja igual HORIZONTA, VERTICAL

        self.entrada_2 = QLineEdit()
        self.entrada_2.setPlaceholderText("Nombre del jugador O")
        self.entrada_2.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        #### añadir layouts
        #imagen layout
        page1_layout_imagen.addWidget(self.bolita_palito)
        page1_layout_imagen.setAlignment(Qt.AlignCenter)
        page1_layout.addLayout(page1_layout_imagen)
        #titulo layout
        page1_layout_titulo.addWidget(linea_titul)
        page1_layout_titulo.setAlignment(Qt.AlignCenter)
        page1_layout_titulo.setContentsMargins(0,50,0,40) # Margenes: izquierdo, superior, derecho, inferior
        page1_layout.addLayout(page1_layout_titulo)
        # entradas y titulos
        page1_layout_entradas.addWidget(linea_1, 7, 0)
        page1_layout_entradas.addWidget(linea_2,8,0)
        page1_layout_entradas.addWidget(self.entrada_1,7,1,1,23)
        page1_layout_entradas.addWidget(self.entrada_2,8,1,1,23)
        page1_layout.addLayout(page1_layout_entradas)
        #boton jugar
        page1_layout_boton.addWidget(btn_jugar) 
        page1_layout_boton.setContentsMargins(0, 150, 0, 0) # Margenes: izquierdo, superior, derecho, inferior
        page1_layout.addLayout(page1_layout_boton)
        #Crear layout pagina 1
        page1_widget = QWidget() # Aquí creo un widget grande 
        page1_widget.setLayout(page1_layout) # Lo agrego al widget grande para que funcione

        #### Página 2
        page2_layout =  QVBoxLayout()
        page2_layout_botones_juego = QGridLayout()
        page2_layout_boton_pasar = QHBoxLayout()
        page2_layout_titulo = QHBoxLayout()
        page2_layout_ganador = QHBoxLayout()
        # Titulo
        linea_titul_2 = QLabel("TRES EN RAYA")
        page2_layout_titulo.addWidget(linea_titul_2)
        page2_layout_titulo.setAlignment(Qt.AlignCenter)
        page2_layout_titulo.setContentsMargins(0, 20, 0, 0) # Margenes: izquierdo, superior, derecho, inferior
        page2_layout.addLayout(page2_layout_titulo)
        # Ganador
        self.linea_ganador = QLabel("--------")
        page2_layout_ganador.addWidget(self.linea_ganador)
        page2_layout_ganador.setAlignment(Qt.AlignCenter)
        page2_layout.addLayout(page2_layout_ganador)
        ######## BOTONES DEL JUEGO
        self.buttons = [[None for _ in range(3)] for _ in range(3)]  # Almacenar botones del tablero
        for i in range(3):
            for j in range(3):
                btn = QPushButton()
                btn.setFixedSize(110,110)
                btn.clicked.connect(partial(self.button_clicked, row=i, col=j)) #El partial nos ayuda a que los elementos ya esten preconfigurados, se acceda a sus elementos que ya se crearon
                self.buttons[i][j] = btn
                page2_layout_botones_juego.addWidget(btn, i, j)
        page2_layout.addLayout(page2_layout_botones_juego)
        # Boton pasar
        img_botn = QIcon(os.path.join(os.path.dirname(__file__), 'imagenes_3', 'about.png') )
        btn_pasar = QPushButton()
        btn_pasar.setIcon(img_botn)
        btn_pasar.setFixedSize(25, 25)
        btn_pasar.clicked.connect(lambda: stack.setCurrentIndex(2)) # Cambia a la página 1
        page2_layout_boton_pasar.addWidget(btn_pasar)
        page2_layout_boton_pasar.setAlignment(Qt.AlignRight)
        page2_layout.addLayout(page2_layout_boton_pasar)
        # Crear layout pagina 2
        page2_widget = QWidget()
        page2_widget.setLayout(page2_layout)
        
        ## Pagina 3
        page3_layout = QVBoxLayout()
        page3_layout_imagen = QHBoxLayout()
        page3_layout_titulo = QHBoxLayout()
        page3_layout_boton = QHBoxLayout()
        #Foto
        self.bolita_palito = QLabel(self)
        imagen_b_p = os.path.join(os.path.dirname(__file__), 'imagenes_3', 'tic_tac_toe.png') 
        bolita_pal_f = QPixmap(imagen_b_p) 
        pixmap = QPixmap(bolita_pal_f)
        scaled_pixmap_bol_pal = pixmap.scaled(100, 150, Qt.KeepAspectRatio, Qt.SmoothTransformation) # Ajustar tamaño de la imagen
        self.bolita_palito.setPixmap(scaled_pixmap_bol_pal)
        page3_layout_imagen.addWidget(self.bolita_palito)
        page3_layout_imagen.setAlignment(Qt.AlignCenter )
        page3_layout_imagen.setContentsMargins(0,120,0,0)
        page3_layout.addLayout(page3_layout_imagen)
        # Presentacion
        linea_titul_3 = QLabel("by\nSteven Villota")
        linea_titul_3.setAlignment(Qt.AlignCenter)
        page3_layout_titulo.addWidget(linea_titul_3)
        page3_layout_titulo.setAlignment(Qt.AlignCenter)
        page3_layout_titulo.setContentsMargins(0,0,0,150)
        page3_layout.addLayout(page3_layout_titulo)
        # Boton retroceder 
        img_botn_2 = QIcon(os.path.join(os.path.dirname(__file__), 'imagenes_3', 'back_game.png') )
        btn_retro = QPushButton()
        btn_retro.setIcon(img_botn_2)
        btn_retro.setFixedSize(25, 25)
        btn_retro.clicked.connect(lambda: stack.setCurrentIndex(1)) # Cambia a la página 
        page3_layout_boton.addWidget(btn_retro)
        page3_layout_boton.setAlignment(Qt.AlignRight)
        page3_layout.addLayout(page3_layout_boton)
        # Crear layout pagina 3
        page3_widget = QWidget()
        page3_widget.setLayout(page3_layout)

        ####### Agregar botón de reinicio a la pagina 2
        page2_layout_boton_reset = QHBoxLayout()
        btn_reset = QPushButton()
        img_botn_3 = QIcon(os.path.join(os.path.dirname(__file__), 'imagenes_3', 'reinicio.png') )
        btn_reset.setIcon(img_botn_3)
        btn_reset.setFixedSize(25,25)
        btn_reset.clicked.connect(self.reset_game)
        page2_layout_boton_reset.addWidget(btn_reset)
        page2_layout_boton_reset.setAlignment(Qt.AlignRight)
        page2_layout.addLayout(page2_layout_boton_reset)


        ##### Agregar los layouts para su ejecucion
        stack.addWidget(page1_widget)
        stack.addWidget(page2_widget)
        stack.addWidget(page3_widget)

        self.setLayout(stack)

    def is_board_full(self):
    # Verificar si todas las posiciones del tablero están ocupadas
    return all(self.board[i][j] != '' for i in range(3) for j in range(3))

def button_clicked(self, row, col):
    if self.board[row][col] == '':
        self.board[row][col] = self.current_player
        self.buttons[row][col].setText(self.current_player)
        if self.check_winner():
            winner = self.entrada_1.text() if self.current_player == 'X' else self.entrada_2.text()
            self.linea_ganador.setText(f"Ganador: {winner}")
            return
        # Verificar si todos los botones están ocupados y no hay ganador
        if self.is_board_full():
            if self.check_winner():
                return
            else:
                self.disable_buttons()
                self.linea_ganador.setText("No hay ganador")
                return
        # Cambiar jugador
        self.current_player = 'O' if self.current_player == 'X' else 'X'


    def check_winner(self):
        # Revisar filas
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != '':
                self.disable_buttons()
                return True
        # Revisar columnas
        for i in range(3):
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != '':
                self.disable_buttons()
                return True
        # Revisar diagonales
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != '':
            self.disable_buttons()
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != '':
            self.disable_buttons()
            return True
        # Verificar si todas las posiciones están ocupadas
        if all(self.board[i][j] != '' for i in range(3) for j in range(3)):
            self.disable_buttons()
            self.linea_ganador.setText("No hay ganador")
            return True
        return False

    def disable_buttons(self):
        # Deshabilitar todos los botones del tablero
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].setEnabled(False)

    # Función para reiniciar el juego
    def reset_game(self):
        # Reiniciar el tablero y habilitar todos los botones del tablero
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.linea_ganador.setText("--------")
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].setEnabled(True)
                self.buttons[i][j].setText("")

if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()
