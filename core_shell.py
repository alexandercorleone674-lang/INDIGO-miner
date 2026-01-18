import os
import sys
import time
import random

# Intentamos importar pandas. Si falla, el programa no se rompe, solo avisa.
try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False

# --- CONFIGURACIÓN DE COLORES Y ESTILO ---
class Style:
    PINK = '\033[95m'
    CYAN = '\033[96m'   # COLOR PRINCIPAL: CELESTE NEÓN
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    END = '\033[0m'

# --- FUNCIONES VISUALES ---
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner_indigo():
    # VOLVEMOS AL ESTILO DE BLOQUES (LEGIBLE) PERO EN CELESTE
    banner = f"""{Style.CYAN}
██╗███╗   ██╗██████╗ ██╗ ██████╗  ██████╗
██║████╗  ██║██╔══██╗██║██╔════╝ ██╔═══██╗
██║██╔██╗ ██║██║  ██║██║██║  ███╗██║   ██║
██║██║╚██╗██║██║  ██║██║██║   ██║██║   ██║
██║██║ ╚████║██████╔╝██║╚██████╔╝╚██████╔╝
╚═╝╚═╝  ╚═══╝╚═════╝ ╚═╝ ╚═════╝  ╚═════╝
{Style.END}"""
    print(banner)
    print(f"{Style.CYAN}       By Alexander Markovish{Style.END}")
    print(f"{Style.CYAN}       v.2.1 // SYSTEM: ONLINE // USER: ROOT\n{Style.END}")

def loading_bar(duration=2, message="Procesando"):
    print(f"{Style.CYAN}{message}...{Style.END}")
    animation = ["■□□□□□□□□□", "■■■□□□□□□□", "■■■■■□□□□□", "■■■■■■■□□□", "■■■■■■■■■■"]
    for i in range(len(animation)):
        time.sleep(duration / len(animation))
        sys.stdout.write(f"\r{Style.BOLD}[{animation[i]}] {Style.END}")
        sys.stdout.flush()
    print("\n")

# --- LÓGICA DE DATA MINING ---
def run_mining_sequence():
    if not PANDAS_AVAILABLE:
        print(f"{Style.RED}[ERROR] Pandas no está instalado correctamente.{Style.END}")
        print("Ejecuta: python -m pip install pandas")
        return

    target_file = 'dataset_dummy.csv'
    
    if not os.path.exists(target_file):
        print(f"{Style.RED}[ERROR] No se encuentra {target_file}. Crea el archivo CSV primero.{Style.END}")
        return

    print(f"{Style.YELLOW}[*] Cargando dataset de transacciones...{Style.END}")
    loading_bar(1.5, "Ingestando datos")
    
    try:
        df = pd.read_csv(target_file)
        
        print(f"{Style.GREEN}[+] Datos cargados: {len(df)} transacciones encontradas.{Style.END}")
        time.sleep(0.5)
        
        # Filtramos ballenas (> 100,000 USD)
        whales = df[df['amount_usd'] > 100000]
        
        if not whales.empty:
            # Alerta en Celeste
            print(f"\n{Style.CYAN}{Style.BOLD}!!! ALERTA INDIGO: MOVIMIENTOS DETECTADOS !!!{Style.END}")
            print("-" * 75)
            print(f"{'WALLET':<20} | {'TOKEN':<6} | {'USD VALUE':<12} | {'RIESGO'}")
            print("-" * 75)
            
            for index, row in whales.iterrows():
                print(f"{row['wallet_address']:<20} | {row['token']:<6} | ${str(row['amount_usd']):<11} | {Style.RED}{row['risk_score']}/100{Style.END}")
            
            print("-" * 75)
        else:
            print(f"{Style.GREEN}[OK] Mercado estable.{Style.END}")

    except Exception as e:
        print(f"{Style.RED}[ERROR DEL SISTEMA]: {e}{Style.END}")

# --- BUCLE PRINCIPAL ---
def main():
    clear_screen()
    print_banner_indigo()
    
    user = "taemi"
    host = "netrunner"

    while True:
        try:
            cwd = os.getcwd()
            # Prompt en Celeste
            prompt_str = f"{Style.CYAN}({user}@{host})-[{Style.BOLD}{cwd}{Style.CYAN}]{Style.END}\n{Style.BOLD}$ {Style.END}"
            
            cmd_input = input(prompt_str).strip().split()
            
            if not cmd_input:
                continue
                
            command = cmd_input[0].lower()
            args = cmd_input[1:]

            if command == "exit":
                print(f"{Style.CYAN}Desconectando INDIGO...{Style.END}")
                break
            
            elif command == "mining":
                run_mining_sequence()

            elif command == "clear":
                clear_screen()
                print_banner_indigo()

            elif command == "help":
                print(f"\n{Style.BOLD}COMANDOS DISPONIBLES:{Style.END}")
                print(" mining  -> Buscar transacciones grandes (Ballenas)")
                print(" clear   -> Limpiar pantalla")
                print(" exit    -> Salir")

            else:
                # Permite ejecutar comandos de Windows
                os.system(" ".join(cmd_input))

        except KeyboardInterrupt:
            print("\nEscribe 'exit' para salir.")

if __name__ == "__main__":
    main()