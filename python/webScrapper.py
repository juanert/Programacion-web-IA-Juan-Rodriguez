# Importa el módulo webdriver de Selenium para controlar el navegador
from selenium import webdriver

# Importa la clase Options para configurar preferencias de Chrome antes de iniciarlo
from selenium.webdriver.chrome.options import Options

# Importa la clase By para indicar cómo buscar elementos en el HTML (ID, XPATH, CSS, etc.)
from selenium.webdriver.common.by import By

# Importa WebDriverWait para esperar de forma inteligente a que carguen elementos
from selenium.webdriver.support.ui import WebDriverWait

# Importa expected_conditions (con alias EC) para definir condiciones de espera
from selenium.webdriver.support import expected_conditions as EC

# Importa el módulo time para añadir una pausa fija y poder ver el resultado en pantalla
import time

import os

# Define la función principal que ejecuta la automatización
def abrir_articulo_aleatorio():
    # Crea un objeto de opciones para personalizar el inicio de Google Chrome
    opciones = Options()

    # Agrega el argumento para abrir la ventana del navegador maximizada
    opciones.add_argument("--start-maximized")

    # Inicia una instancia de Google Chrome aplicando las opciones configuradas
    driver = webdriver.Chrome(options=opciones)

    # Inicia un bloque try para asegurar que el navegador se cierre incluso si ocurre un error
    try:
        # Guarda la URL especial de Wikipedia en español que redirige a un artículo al azar
        url = "https://es.wikipedia.org/wiki/Especial:Aleatoria"

        # Abre la URL en el navegador y espera a que la página cargue
        driver.get(url)

        # Crea una espera explícita con un tiempo máximo de 10 segundos
        espera = WebDriverWait(driver, 10)

        # Espera hasta que el título principal del artículo (id 'firstHeading') sea visible
        titulo_elemento = espera.until(
            EC.visibility_of_element_located((By.ID, "firstHeading"))
        )

        # Extrae el texto visible del elemento del título
        titulo = titulo_elemento.text

        # Obtiene la URL final a la que redirigió Wikipedia
        url_final = driver.current_url

        contenido = driver.find_element(By.ID, "mw-content-text").text

        # Muestra el título del artículo en la consola
        print(f"Artículo abierto: {titulo}")

        # Muestra la URL del artículo en la consola
        print(f"URL: {url_final}")

        #Guardar toda la informacion en un archivo
        if not os.path.exists(f"{titulo}.txt"):
            with open(f"{titulo}.txt", "w", encoding="utf-8") as archivo:
                archivo.write(contenido)
        else:
            print("Este articulo ya esta guardado")

        # Pausa el script 5 segundos para que puedas ver el artículo antes de cerrar
        time.sleep(5)

    # El bloque finally se ejecuta siempre al terminar, haya errores o no
    finally:
        # Cierra todas las ventanas del navegador y finaliza el proceso de WebDriver
        driver.quit()


# Comprueba que el archivo se ejecute directamente y no como módulo importado
if __name__ == "__main__":
    # Ejecuta la función principal
    abrir_articulo_aleatorio()