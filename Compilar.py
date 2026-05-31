import PyInstaller.__main__

# Esto hace exactamente lo mismo que la terminal, pero sin errores de sintaxis
PyInstaller.__main__.run([
    'P4.py',                                      # Tu archivo principal
    '--clean',                                    # Limpiar caché previa
    '--noconsole',                                # Ocultar la ventana negra de CMD
    '--onefile',                                  # Un solo archivo .exe
    '--add-data=1. Free Hologram Interface Wenrexa;1. Free Hologram Interface Wenrexa', # Tus imágenes
    '--hidden-import=matplotlib.backends.backend_qtagg' # Forzar la carga de la gráfica
])