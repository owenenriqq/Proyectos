# Estado del Proyecto — Utilidades

## 1. Resumen y Estructura
Aplicación de escritorio standalone para Windows (**Python 3.12 + PyQt6**) orientada a reparación del sistema (`DISM`/`SFC`), diagnóstico de hardware (S.M.A.R.T., particiones, batería, RAM/Uptime, BSOD), energía/cuentas y mantenimiento de shell, con elevación UAC integrada.

- **Base heredada (`legacy/`)**: 6 scripts de referencia (`Crear usuario local por consola.txt`, `Desactivar inicio rapido de Windows.txt`, `Iconos.txt`, `repararwindows.bat`, `repararwindows.ps1`, `Start.bat`) migrados a módulos Python nativos.

```text
Utilidades/
├── assets/             # Ícono monocromático (icon.svg, icon.ico, .gitkeep)
├── legacy/             # 6 scripts batch/PowerShell heredados de referencia
├── src/
│   ├── core/           # diagnostics.py, shell_repair.py, system_repair.py, system_tweaks.py
│   ├── ui/             # main_window.py (interfaz PyQt6 por pestañas)
│   ├── config.py       # Configuración y constantes
│   ├── main.py         # Entrypoint con elevación UAC y carga de recursos
│   └── workers.py      # Ejecución asíncrona silenciosa (CREATE_NO_WINDOW)
├── requirements.txt
├── .gitignore
├── GEMINI.md
└── ESTADO.md
```

## 2. Estado Actual
- **Completado**:
  - Entorno `.venv` (Python 3.12, `PyQt6`), verificación UAC y motor de ejecución silenciosa (`workers.py`).
  - Módulos `core/`: energía/cuentas (`hiberfil.sys`, `HiberbootEnabled`, usuarios locales y grupo Administradores), reparación `DISM`/`SFC` en vivo (UTF-16LE), diagnóstico (S.M.A.R.T. no-USB, particiones fijas, batería HTML, RAM/Uptime, BSOD) y shell (caché de iconos, AppX con `MpsSvc`, temporales/Windows Update, `Spooler`).
  - Interfaz `PyQt6` (`1080x820`, mínimo `1020x760`) con 4 pestañas, registro de actividad, confirmaciones en acciones críticas, protección de cierre y exportación `.txt`.
  - Empaquetado standalone (`dist\Utilidades.exe`) vía PyInstaller con `--uac-admin` e ícono embebido.
- **En Progreso**: Ninguno.

## 3. Pendientes Activos
- Ninguno registrado.
