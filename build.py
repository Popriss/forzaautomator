import subprocess
import sys

def main():
    print("Iniciando o build com Nuitka...")
    print("Isso pode demorar alguns minutos. Por favor, aguarde.\n")

    command = [
        sys.executable, "-m", "nuitka",
        "--standalone",
        "--plugin-enable=pyside6",
        "--windows-console-mode=disable",
        "--output-filename=ForzaAutomator",
        "--output-dir=nuitka_build",
        "--assume-yes-for-downloads",
        "forza_macro.py"
    ]

    try:
        # Executa o comando e redireciona a saída para o console
        process = subprocess.Popen(command, stdout=sys.stdout, stderr=sys.stderr, text=True)
        process.communicate()

        if process.returncode == 0:
            print("\n\n" + "="*50)
            print("✅ BUILD CONCLUÍDO COM SUCESSO! ✅")
            print("="*50)
            print("\nO seu executável portátil está localizado em:")
            print(" -> nuitka_build/forza_macro.dist/ForzaAutomator.exe\n")
            print("Lembre-se: Para compartilhar com outras pessoas, você deve")
            print("compactar (ZIP/RAR) a pasta 'forza_macro.dist' INTEIRA e não apenas o .exe!")
            print("="*50)
        else:
            print(f"\n❌ Ocorreu um erro durante o build (Código de saída: {process.returncode}).")
    except Exception as e:
        print(f"\n❌ Erro ao tentar executar o comando do Nuitka: {e}")
        print("Verifique se você instalou o Nuitka rodando: pip install nuitka")

if __name__ == "__main__":
    main()
