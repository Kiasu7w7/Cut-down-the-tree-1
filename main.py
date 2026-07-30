import pygame
import sys

# --- 1. Inicialización ---
pygame.init()

# Configuración de la ventana
ANCHO = 800
ALTO = 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pixel Clicker - v0.1")

# Control de tiempo (FPS)
reloj = pygame.time.Clock()
FPS = 60

# Colores RGB
COLOR_FONDO = (30, 30, 40)  # Un gris oscuro azulado

# --- Datos del Monstruo (Temporal) ---
COLOR_MONSTRUO = (200, 50, 50)  # Un color rojo oscuro
ANCHO_MONSTRUO = 150
ALTO_MONSTRUO = 150

# Lo posicionamos justo en el centro de la pantalla
# El origen (0,0) en Pygame es la esquina superior izquierda
x_monstruo = (ANCHO // 2) - (ANCHO_MONSTRUO // 2)
y_monstruo = (ALTO // 2) - (ALTO_MONSTRUO // 2)

# Pygame usa un objeto 'Rect' para manejar rectángulos, colisiones y posiciones
rect_monstruo = pygame.Rect(x_monstruo, y_monstruo, ANCHO_MONSTRUO, ALTO_MONSTRUO)

# --- 2. Bucle Principal (Game Loop) ---
corriendo = True
while corriendo:
    
    # === FASE A: Procesar Input ===
    # Detectar clics del ratón
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False  # Salir del bucle principal
        elif evento.type == pygame.MOUSEBUTTONDOWN:
            if rect_monstruo.collidepoint(evento.pos):
                print("¡Has hecho clic en el monstruo!")

    # === FASE B: Update (Lógica) ===
    # Por ahora vacío. Aquí actualizaremos el oro, la vida del monstruo, 
    # y el daño por segundo (DPS) cuando el juego crezca.

    # === FASE C: Render (Dibujado) ===
    pantalla.fill(COLOR_FONDO)  
    
    # Dibujar el monstruo (superficie, color, rectángulo_a_dibujar)
    pygame.draw.rect(pantalla, COLOR_MONSTRUO, rect_monstruo)
    
    pygame.display.flip()
    
    # --- Control de Velocidad ---
    reloj.tick(FPS)  # Fuerza al bucle a no superar los 60 frames por segundo

# --- 3. Salida Limpia ---
pygame.quit()
sys.exit()