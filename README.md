# 💠 INDIGO Miner v2.1

> **"Data Mining & Blockchain Intelligence Tool"**

## 📋 Descripción
INDIGO Miner es una herramienta de interfaz de línea de comandos (CLI) desarrollada en Python, diseñada para la **inteligencia financiera** y el **análisis forense de blockchain**. 

El sistema ingesta datasets de transacciones y utiliza librerías de análisis de datos (`pandas`) para filtrar ruido de mercado e identificar clusters de comportamiento institucional ("Whales" o Ballenas) y movimientos de capital de alto riesgo.

## ⚡ Características Principales
* **Whale Detection Engine:** Algoritmo optimizado para detectar y alertar sobre transacciones superiores a $100,000 USD.
* **Netrunner UI:** Interfaz de terminal personalizada con estética Cyberpunk/Hacker (Cyan Neon), banner ASCII dinámico y prompt reactivo.
* **Data Parsing:** Procesamiento eficiente de archivos CSV estructurados con cálculo de riesgo.
* **Portable Deployment:** Compilación binaria estática (.exe) para ejecución inmediata en entornos Windows sin dependencias externas.

## 🛠 Stack Tecnológico
* **Core:** Python 3.13
* **Data Science:** Pandas
* **Compilador:** PyInstaller
* **Shell:** Custom CLI loop

## 🚀 Instalación y Uso
1. Clonar el repositorio.
2. Asegurar que el archivo `dataset_dummy.csv` esté en el directorio raíz.
3. Ejecutar el script principal:
   ```bash
   python core_shell.py
