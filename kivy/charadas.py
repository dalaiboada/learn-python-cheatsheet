from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
import random

Window.size = (360, 640)

# categorias
PALABRAS = {
  "Videojuegos": ["Minecraft", "Fornite", "Geometry Dash", "Mario Bros", "Zelda", "Pacman"],
  "Peliculas": ["Spider-man", "Titanic", "Harry Potter", "Endgame", "Doomsday"],
  "Animales": ['Unicornio', "T-Rex", "Tortuga", "Tiburon", "Mono"],
  "Acciones": ['Correr', "Nadar", "Dormir", "Trotar", "Volar"]
}

class BotonPantalla(Button):
    def __init__(self, pantalla_actual, destino, direccion, **kwargs):
        super().__init__(**kwargs)
        self.pantalla_actual = pantalla_actual
        self.destino = destino
        self.direccion = direccion
    
    def on_press(self):
        self.pantalla_actual.manager.transition.direction = self.direccion
        self.pantalla_actual.manager.current = self.destino


class PantallaPrincipal(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout_principal = BoxLayout(orientation = "vertical", spacing = 10, padding = [24, 40, 24, 30])
        
        # fondo
        with layout_principal.canvas.before:
            Color(0.08, 0.08, 0.12, 1)
            self.rectangulo = Rectangle(size=Window.size, pos=self.pos)
            layout_principal.bind(size=self.actualizar_rectangulo, pos=self.actualizar_rectangulo)

        titulo = Label(
            text="CHARADAS", 
            font_size=24, 
            bold=True, 
            color=(1, 0.8, 0.2, 1),
            size_hint_y=0.15
        )
        
        subtitulo = Label(
            text="Elige una categoría:", 
            font_size=15, 
            color=(0.8, 0.8, 0.9, 1),
            size_hint_y=0.08
      	)
        
        # Categorias
        btn1 = BotonPantalla(
            pantalla_actual=self, 
            destino='juego', 
            direccion='left', 
            text='Videojuegos',
            font_size= 16,
            bold=True,
            background_normal='',
            background_color=(0.9, 0.2, 0.4, 1)
        )   
        
        btn2 = BotonPantalla(
            pantalla_actual=self, 
            destino='juego', 
            direccion='left', 
            text='Peliculas',
            font_size= 16,
            bold=True,
            background_normal='',
            background_color=(0.2, 0.6, 1, 1)
        )  
        
        btn3 = BotonPantalla(
            pantalla_actual=self, 
            destino='juego', 
            direccion='left', 
            text='Animales',
            font_size= 16,
            bold=True,
            background_normal='',
            background_color=(0.2, 0.8, 0.4, 1)
        )
        
        btn4 = BotonPantalla(
            pantalla_actual=self, 
            destino='juego', 
            direccion='left', 
            text='Acciones',
            font_size= 16,
            bold=True,
            background_normal='',
            background_color=(1, 0.6, 0.1, 1)
        )
        
        # layouts
        
        layout_botones = BoxLayout(orientation="vertical", spacing=10, size_hint_y = 0.45)
        
        layout_botones.add_widget(btn1)
        layout_botones.add_widget(btn2)
        layout_botones.add_widget(btn3)
        layout_botones.add_widget(btn4)
        
        layout_principal.add_widget(titulo)
        layout_principal.add_widget(subtitulo)
        layout_principal.add_widget(layout_botones)
        
        self.add_widget(layout_principal)

    def elegir_categoria(self, categoria):
        pantalla_juego = self.manager.get_screen('juego')
        pantalla_juego.cargar_categoria(categoria)

    def actualizar_rectangulo(self, instancia, valor):
        self.rectangulo.size = instancia.size
        self.rectangulo.pos = instancia.pos

class PantallaJuego(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs) 
        self.categoria_actual = ""
        self.palabras_disponibles = []
        self.puntos = 0 
        
        contenedor = BoxLayout(orientation="vertical", spacing=10, padding = [24, 40, 24, 30], size_hint_y = 0.45)
        contenedor_botones = BoxLayout(orientation="horizontal", spacing=12, size_hint_y = 0.12)

        # fondo
        with contenedor.canvas.before:
            Color(0.12, 0.12, 0.18, 1)
            self.rectangulo = Rectangle(size=contenedor.size, pos=contenedor.pos)
            contenedor.bind(size=self.actualizar_rectangulo, pos=self.actualizar_rectangulo)
        
        
        self.etiqueta_categoria = Label(
            text="Categoria", 
            font_size=15, 
            bold=True, 
            color=(0.7, 0.7, 0.9, 1),
            size_hint_y=0.1
        )
        
        self.etiqueta_palabra = Label(
            text="Palabra", 
            font_size=26, 
            bold=True, 
            color=(1, 1, 1, 1),
            size_hint_y=0.78, 
            halign= 'center',
            valign= 'middle'
        )
        self.etiqueta_palabra.bind(size=self.etiqueta_palabra.setter('text_size'))
        
        btn_pasar = Button(text="Pasar", font_size=15, background_normal='', background_color=(0.2, 0.7, 0.3, 1))
        btn_acierto = Button(text="Adivinado", font_size=15, background_normal='', background_color=(0.2, 0.7, 0.3, 1))
        
        btn_pasar.bind(on_press=self.siguiente_palabra)
        btn_acierto.bind(on_press=self.sumar_puntos)
        
        contenedor_botones.add_widget(btn_pasar)
        contenedor_botones.add_widget(btn_acierto)
        
        contenedor.add_widget(self.etiqueta_categoria)
        contenedor.add_widget(self.etiqueta_palabra)
        contenedor.add_widget(contenedor_botones)
        
        # funcionalidades a la vista de juego
        
        self.add_widget(contenedor)
    
    def actualizar_rectangulo(self, instancia, valor):
        self.rectangulo.size = instancia.size
        self.rectangulo.pos = instancia.pos
    
    def cargar_categoria(self, categoria):
        self.categoria_actual = categoria
        self.etiqueta_categoria.text = f"Categoría: {categoria}"
        self.palabras_disponibles = list(PALABRAS[categoria])
        random.shuffle(self.palabras_disponibles)
        self.puntos = 0
        self.siguiente_palabra()
        
    def siguiente_palabra(self, instancia= None):
        if self.palabras_disponibles:
            palabra = self.palabras_disponibles.pop()
            self.etiqueta_palabra.text = palabra
        else:
            pantalla_resultado = self.manager.get_screen('resultado')
            pantalla_resultado.mostrar_resultado(self.puntos)
            self.manager.transition.direction = 'left'
            self.manager.current = 'resultado'
    
    def sumar_puntos(self, instancia):
        self.puntos += 1
        self.siguiente_palabra()      
           
class SegundaPantalla(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs) 

        layout_principal = BoxLayout(orientation = "vertical", spacing = 10, padding = [24, 40, 24, 30])
        
        # elementos de pantalla
        titulo = Label(
            text="FIN DE LA RONDA", 
            font_size=24, 
            bold=True, 
            color=(1, 0.8, 0.2, 1),
            size_hint_y=0.2, 
            halign= 'center',
            valign= 'middle'
        )
        
        self.etiqueta_puntaje = Label(
            text="Palabra", 
            font_size=18, 
            bold=True, 
            color=(1, 1, 1, 1),
            size_hint_y=0.2, 
            halign= 'center',
            valign= 'middle'
        )
        
        self.etiqueta_mensaje = Label(
            text="Palabra", 
            font_size=15, 
            bold=True, 
            color=(0.4, 0.2, 0.8, 1),
            size_hint_y=0.35, 
            halign= 'center',
            valign= 'middle'
        )
        
        btn1 = BotonPantalla(
            pantalla_actual=self, 
            destino='menu', 
            direccion='left', 
            text='Volver al menú',
            font_size= 16,
            bold=True,
            background_normal='',
            background_color=(0.4, 0.2, 0.8, 1),
            size_hint_y=0.13
        )  
        
        # fondo
        with layout_principal.canvas.before:
            Color(0.12, 0.12, 0.18, 1)
            self.rectangulo = Rectangle(size=layout_principal.size, pos=layout_principal.pos)
            layout_principal.bind(size=self.actualizar_rectangulo, pos=self.actualizar_rectangulo)

        self.add_widget(layout_principal) 
        
    def actualizar_rectangulo(self, instancia, valor):
        self.rectangulo.size = instancia.size
        self.rectangulo.pos = instancia.pos
        
    def mostrar_resultado(self, puntaje):
        self.etiqueta_puntaje.text = f"Puntaje: {puntaje}"
        
        if puntaje >= 4:
            self.etiqueta_puntaje.text = 'Muy bueno! ¡Eres un maestro de las charadas!'
        elif puntaje >= 2:
            self.etiqueta_mensaje.text = '¡Buen trabajo! ¡Sigue practicando!'
        else: 
            self.etiqueta_mensaje.text = '¡No te desanimes! ¡La práctica hace al maestro!'
    
class MyApp(App):
    def build(self):
        admin_pantallas = ScreenManager()
        admin_pantallas.add_widget(PantallaPrincipal(name='menu'))
        admin_pantallas.add_widget(PantallaJuego(name='juego'))
        admin_pantallas.add_widget(SegundaPantalla(name='resultado'))
        
        return admin_pantallas
    
MyApp().run()