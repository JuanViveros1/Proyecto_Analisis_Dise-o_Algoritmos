import sys
import os
import time
import math
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QSlider, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QCursor

# Configuración Estética (Estilo Arcade/Dark)
COLOR_FONDO = "#1e1e1e"
COLOR_PANEL = "#252526"
COLOR_ACENTO = "#00bfff"  # Cambiado a un azul neón más brillante
COLOR_TEXTO = "#d4d4d4"
COLOR_EXITO = "#4ec9b0"

def fibonacci_recursivo(n):
    if n <= 1: return n
    return fibonacci_recursivo(n-1) + fibonacci_recursivo(n-2)

def fibonacci_binet(n):
    raiz_5 = math.sqrt(5)
    phi = (1 + raiz_5) / 2
    psi = (1 - raiz_5) / 2
    return round((phi**n - psi**n) / raiz_5)

class FibonacciApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Algorithmic Analysis Studio - Arcade Edition")
        self.resize(1100, 650)
        self.setWindowOpacity(0.92) # 0.85 significa 85% opaco y 15% transparente.
        self.setStyleSheet(f"background-color: {COLOR_FONDO}; color: {COLOR_TEXTO};")

        # Asegúrate de tener la ruta base calculada al inicio del __init__
        self.ruta_base = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')

        # Widget Central (Fondo de la App)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        central_widget.setObjectName("FondoPrincipal")
        central_widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        
        # TIPOGRAFÍA GLOBAL Y FONDO: Forzamos a todo el programa a usar 'Segoe UI Semibold' (más moderna)
        # Cambiamos 'Card X1.png' por una imagen de la carpeta Background (ej. Background.png) 
        # Si prefieres dejar la Card, el 'background-color: #050b14' rellenará los bordes vacíos con un azul oscuro espacial.
        central_widget.setStyleSheet(f"""
            * {{
                font-family: 'Segoe UI Semibold', 'Trebuchet MS', sans-serif;
            }}
            QWidget#FondoPrincipal {{
                border-image: url('{self.ruta_base}/1. Free Hologram Interface Wenrexa/Card X3/Card X5.png') 0 0 0 0 stretch stretch;
                background-color: #050b14; /* Color de respaldo oscuro por si la imagen tiene transparencias */
            }}
        """)
        
        # FORZAR a PyQt a pintar el fondo (Truco vital para QWidgets)
        central_widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        
        # Aquí pones la ruta (CORREGIDA con el espacio en Card X1)
        #central_widget.setStyleSheet(f"""
            #QWidget#FondoPrincipal {{
             #   border-image: url('{self.ruta_base}/1. Free Hologram Interface Wenrexa/Card X1/Card X1.png');
            #}}
        #""")
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Header (Estilo Cyberpunk/Holográfico Ampliado)
        header = QLabel("FIBONACCI: RECURSION VS BINET OPTIMIZATION")
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header.setStyleSheet(f"""
            background-color: rgba(6, 12, 28, 1); /* Subimos la opacidad para tapar la línea de fondo */
            color: #00ffaa; 
            font: bold 18px 'Segoe UI Semibold'; /* Letra un poquito más grande */
            padding: 26px 16px; /* Aumentamos el primer número (26px) para expandirla hacia abajo */
            border-bottom: 2px solid #00ffaa;
        """)
        main_layout.addWidget(header)

        # Contenedor Inferior (Izquierda y Derecha)
        content_layout = QHBoxLayout()
        content_layout.setContentsMargins(20, 20, 20, 20)
        content_layout.setSpacing(20)
        main_layout.addLayout(content_layout)

        # --- PANEL IZQUIERDO (Controles) ---
        panel_ctrl = QWidget()
        panel_ctrl.setFixedWidth(350)
        panel_ctrl.setObjectName("PanelIzquierdo") # Le asignamos su ID
        
        # Forzamos a este recuadro a pintar el fondo PNG
        panel_ctrl.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        
        # Aplicamos la imagen con el espacio corregido ("Card X1/Card X1.png")
        panel_ctrl.setStyleSheet(f"""
            QWidget#PanelIzquierdo {{
                border-image: url('{self.ruta_base}/1. Free Hologram Interface Wenrexa/Card X1/Card X2.png');
                background-color: transparent;
            }}
            QLabel {{
                /* Evita que los textos intenten dibujar el recuadro gigante dentro de ellos */
                background: transparent;
                border: none;
            }}
        """)
        
        ctrl_layout = QVBoxLayout(panel_ctrl)
        # Ajustamos márgenes internos para que los textos no toquen el borde del marco holográfico
        ctrl_layout.setContentsMargins(30, 35, 30, 30) 
        content_layout.addWidget(panel_ctrl)
        # Contenedor para el Slider y su valor
        slider_layout = QHBoxLayout()
        lbl_n = QLabel("Valor de entrada (n):")
        lbl_n.setStyleSheet("border: none; font: 12px 'Segoe UI';")
        
        self.lbl_valor_n = QLabel("30")
        # Cambiamos COLOR_ACENTO por un verde neón brillante (#00ffaa) para el número
        self.lbl_valor_n.setStyleSheet("color: #00ffaa; font: bold 14px 'Segoe UI'; border: none;")
        
        slider_layout.addWidget(lbl_n)
        slider_layout.addStretch()
        slider_layout.addWidget(self.lbl_valor_n)
        ctrl_layout.addLayout(slider_layout)

        # Slider con tus imágenes holográficas personalizadas
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(5, 42)
        self.slider.setValue(30)
        self.slider.setStyleSheet("""
            QSlider {
                background: transparent;
            }
            QSlider::groove:horizontal { 
                border: 1px solid #333; 
                height: 8px; 
                background: #1e1e1e; 
                border-radius: 4px; 
            }
            QSlider::handle:horizontal { 
                background: #4ec9b0; /* Aquí está tu verde brillante */
                border: 1px solid #4ec9b0;
                width: 18px; 
                margin: -6px 0px; 
                border-radius: 9px; 
            }
        """)
        
        self.slider.valueChanged.connect(self.actualizar_label_n)
        ctrl_layout.addWidget(self.slider)

        
        ruta_base = os.path.dirname(os.path.abspath(__file__))
        ruta_base = ruta_base.replace('\\', '/') # Convertimos las barras para PyQt

        # Botón estilo "Neón/Arcade"
        self.btn_run = QPushButton("EJECUTAR ANÁLISIS")
        self.btn_run.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        
        # Inyectamos la ruta base en el CSS
        self.btn_run.setStyleSheet(f"""
            QPushButton {{
                /* Carga tu imagen normal */
                border-image: url('{ruta_base}/1. Free Hologram Interface Wenrexa/Button 1/Button Normal.png');
                background-color: transparent;
                color: #ffffff;
                font: bold 14px 'Segoe UI';
                padding: 12px;
            }}
            QPushButton:hover {{
                /* Cambia a la imagen brillante al pasar el ratón */
                border-image: url('{ruta_base}/1. Free Hologram Interface Wenrexa/Button 1/Button Hover.png');
            }}
            QPushButton:pressed {{
                /* Opcional: Imagen cuando haces clic */
                border-image: url('{ruta_base}/1. Free Hologram Interface Wenrexa/Button 1/Button Active.png');
            }}
        """)
        
        self.btn_run.clicked.connect(self.run_benchmark)
        ctrl_layout.addWidget(self.btn_run)

        # Tabla (Reemplazo de ttk.Treeview)
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["n", "Recursive", "Binet"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setStyleSheet("""
            QTableWidget { background-color: #1a1a1a; gridline-color: #333; border: 1px solid #333; }
            QHeaderView::section { background-color: #252526; color: #00bfff; font-weight: bold; border: 1px solid #333; }
            QTableWidget::item:selected { background-color: #00bfff; color: #0a1128; }
        """)
        ctrl_layout.addWidget(self.table)

        # --- PANEL DERECHO (Gráfico) ---
        self.panel_graph = QWidget()
        self.panel_graph.setObjectName("PanelDerecho") # Le asignamos su ID
        
        # TRUCO VITAL: Forzamos a este recuadro a pintar el fondo PNG
        self.panel_graph.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        
        # Aplicamos la imagen para el panel derecho ("Card X2/Card X2.png")
        self.panel_graph.setStyleSheet(f"""
            QWidget#PanelDerecho {{
                border-image: url('{self.ruta_base}/1. Free Hologram Interface Wenrexa/Card X2/Card X2.png');
                background-color: transparent;
            }}
            QLabel {{
                background: transparent;
                border: none;
            }}
        """)
        
        self.graph_layout = QVBoxLayout(self.panel_graph)
        self.graph_layout.setContentsMargins(45, 55, 45, 45)
        content_layout.addWidget(self.panel_graph)
        self.placeholder = QLabel("Esperando ejecución...")
        self.placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.placeholder.setStyleSheet("color: #555; font: italic 14px 'Segoe UI'; border: none;")
        self.graph_layout.addWidget(self.placeholder)
        
        self.canvas = None # Inicializamos el canvas vacío para que draw_plot no falle

    def actualizar_label_n(self, valor):
        self.lbl_valor_n.setText(str(valor))

    def run_benchmark(self):
        n_max = self.slider.value()
        self.table.setRowCount(0) # Limpiar tabla
        
        paso = max(1, n_max // 8)
        valores_n = list(range(5, n_max + 1, paso))
        if valores_n[-1] != n_max: valores_n.append(n_max)

        t_rec, t_bin = [], []
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor) # Cursor de carga
        self.btn_run.setEnabled(False)
        
        for n in valores_n:
            # Medir Binet
            start = time.perf_counter()
            fibonacci_binet(n)
            d_bin = time.perf_counter() - start
            t_bin.append(d_bin)

            # Medir Recursivo
            start = time.perf_counter()
            fibonacci_recursivo(n)
            d_rec = time.perf_counter() - start
            t_rec.append(d_rec)

            # Insertar en tabla
            row_idx = self.table.rowCount()
            self.table.insertRow(row_idx)
            
            # Formatear items centrados
            item_n = QTableWidgetItem(str(n))
            item_n.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            item_rec = QTableWidgetItem(f"{d_rec:.5f}s")
            item_rec.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            item_bin = QTableWidgetItem(f"{d_bin:.6f}s")
            item_bin.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

            self.table.setItem(row_idx, 0, item_n)
            self.table.setItem(row_idx, 1, item_rec)
            self.table.setItem(row_idx, 2, item_bin)
            
            # Forzar actualización de la UI (Equivalente a root.update() de Tkinter)
            QApplication.processEvents()

        QApplication.restoreOverrideCursor()
        self.btn_run.setEnabled(True)
        self.draw_plot(valores_n, t_rec, t_bin)

    def draw_plot(self, x, y_rec, y_bin):
        # 1. LIMPIEZA ABSOLUTA: Cierra memorias de matplotlib y vacía el panel por completo
        plt.close('all') 
        while self.graph_layout.count():
            item = self.graph_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

        # CREAR FIGURA 100% TRANSPARENTE (Usamos 'none' en vez de números)
        fig, ax = plt.subplots(figsize=(5, 3.5))
        fig.patch.set_facecolor('none')  # Fondo exterior invisible
        ax.set_facecolor('none')         # Fondo interior invisible
        
        # Ajustamos los ejes internos para que las etiquetas de tiempo no se corten
        fig.subplots_adjust(left=0.18, right=0.92, top=0.85, bottom=0.18)
        
        # DIBUJAR LÍNEAS CON ESTILO NEÓN
        ax.plot(x, y_rec, color="#f44336", marker='o', label="Recursive O(2^n)", linewidth=2)
        ax.plot(x, y_bin, color="#4ec9b0", marker='s', label="Binet O(1)", linewidth=2)
        
        # Textos adaptados al estilo tecnológico
        ax.set_title("Time Complexity Benchmarking", fontsize=11, color="#00bfff", pad=15)
        ax.set_xlabel("Input Size (n)", color="#888", fontsize=9)
        ax.set_ylabel("Execution Time (s)", color="#888", fontsize=9)
        
        # Leyenda flotante sin recuadros opacos
        ax.legend(frameon=False, loc="upper left", fontsize=9)
        
        # Cuadrícula de fondo muy sutil
        ax.grid(True, alpha=0.15, color="#00bfff", linestyle="--")
        
        # Pintamos los bordes de los ejes de un gris suave para que se vean sobre el fondo oscuro
        ax.spines['bottom'].set_color('#555555')
        ax.spines['left'].set_color('#555555')
        ax.spines['top'].set_color('none')
        ax.spines['right'].set_color('none')
        ax.tick_params(colors='#d4d4d4', labelsize=9)

        # 4. INTEGRAR EN PYQT6 FORZANDO TRANSPARENCIA DEL WIDGET
        self.canvas = FigureCanvas(fig)
        self.canvas.setStyleSheet("background: transparent;") # Evita que Qt le ponga fondo gris
        self.graph_layout.addWidget(self.canvas)
        self.canvas.draw()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FibonacciApp()
    window.show()
    sys.exit(app.exec())