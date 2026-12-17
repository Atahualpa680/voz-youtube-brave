# Asistente de Voz para YouTube en Brave

Script en Python para Windows que escucha comandos de voz desde el micrófono, busca el primer resultado correspondiente en YouTube y lo reproduce automáticamente en **Brave** (para aprovechar *Brave Shields* contra la publicidad), enviando el audio a un altavoz Bluetooth emparejado.

Pensado para facilitar el uso diario mediante un acceso directo en el escritorio, sin necesidad de abrir la terminal ni escribir comandos.

## Requisitos

- Windows 10/11
- Python 3.x
- Navegador **Brave** instalado
- Micrófono y altavoz Bluetooth configurados como dispositivos predeterminados en Windows

## Instalación

1. Clona el repositorio o descarga los archivos.
2. Crea y activa un entorno virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
