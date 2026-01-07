import tkinter as tk
from langdetect import detect, LangDetectException

# ---------------------------
# diccionario de idiomas
# ---------------------------
idiomas = {
    "es": "Español",
    "en": "Inglés",
    "fr": "Francés",
    "de": "Alemán",
    "it": "Italiano",
    "pt": "Portugués",
    "nl": "Neerlandés",
    "ru": "Ruso",
    "ja": "Japonés",
    "zh-cn": "Chino (simplificado)",
    "ar": "Árabe"
}

# ---------------------------
# función para detectar idioma
# ---------------------------
def detectar_idioma():
    texto = entrada_usuario.get("1.0", tk.END).strip()  # Obtener texto y limpiar espacios

    if not texto:  # Validar si el campo está vacío
        etiqueta_resultado.config(
            text = "Por favor, introduce un texto",
            fg = "red"
        )
        return

    try:
        idioma_codigo = detect(texto)  # Detectar idioma
        idioma_nombre = idiomas.get(idioma_codigo, idioma_codigo)  # Traducir a nombre completo
        etiqueta_resultado.config(
            text = f"Idioma detectado: {idioma_nombre} ({idioma_codigo})",
            fg = "green"
        )
    except LangDetectException:
        etiqueta_resultado.config(
            text = "No se pudo detectar el idioma",
            fg = "red"
        )

# ---------------------------
# ventana principal
# ---------------------------
ventana = tk.Tk()
ventana.title("Detector de idioma")
ventana.geometry("800x600")
ventana.resizable(False, False) # usuario no cambie el tamaño

# ---------------------------
# etiqueta de instrucciones usuario
# ---------------------------
etiqueta_usuario = tk.Label(
    ventana,
    text = "Introduce el texto a analizar",
    font = ("Arial", 14)
)
etiqueta_usuario.pack(pady=20)

# ---------------------------
# campo de texto multilínea
# ---------------------------
entrada_usuario = tk.Text(
    ventana,
    font = ("Arial", 14),
    width = 80,
    height = 10
)
entrada_usuario.pack(pady=10)

# ---------------------------
# botón de detección
# ---------------------------
boton_detectar = tk.Button(
    ventana,
    text = "Detectar idioma",
    font = ("Arial", 14),
    command = detectar_idioma
)
boton_detectar.pack(pady=20)

# Permitir pulsar Enter para detectar sin añadir salto de línea
entrada_usuario.bind("<Return>", lambda event: (detectar_idioma(), "break"))

# ---------------------------
# etiqueta para mostrar resultado
# ---------------------------
etiqueta_resultado = tk.Label(
    ventana,
    text = "",
    font = ("Arial", 14)
)
etiqueta_resultado.pack(pady=10)

# ---------------------------
# ejecutar ventana
# ---------------------------
ventana.mainloop()















