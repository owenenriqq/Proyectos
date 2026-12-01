# Estado del Proyecto — Gestor-Redes

## 1. Resumen y Arquitectura
**Gestor de Redes v1.0.5** es una aplicación de escritorio standalone para Windows 10/11 (**Python 3.12 + PyQt6**) orientada a la administración de adaptadores de red, configuración IPv4/DHCP y DNS, renovación de concesiones/caché y diagnóstico integral de conectividad, con interfaz oscura monocromática y elevación UAC integrada.

- **Stack**: Python 3.12, `PyQt6`, `PyInstaller` (`--onefile --windowed --uac-admin`), `Pillow` (generación de ícono). Capa de red vía `subprocess` (`shell=False`, `CREATE_NO_WINDOW`) sobre cmdlets nativos, `netsh`, `ipconfig`, `ping`, `tracert`, `nslookup`, `route`, `arp`, `klist`, `net` y `socket`, con fallback `.NET NetworkInterface`.
- **Comandos**:
  - Entorno: `python -m venv .venv` y `.venv\Scripts\pip.exe install -r requirements.txt`
  - Ejecución: `.venv\Scripts\python.exe main.py` (o `--no-elevate` sin UAC)
  - Compilación: `powershell -ExecutionPolicy Bypass -File build.ps1` (`dist\GestorRedes.exe`)

### Estructura de Archivos
```text
Gestor-Redes/
├── assets/
│   ├── icon.ico        # Ícono multiresolución embebido
│   └── icon.svg        # Ícono vectorial fuente
├── main.py             # Entrypoint, elevación UAC y MainWindow (3 vistas)
├── net_tasks.py        # Adaptadores, IPv4/DNS, purga SMB/Kerberos, reparación y diagnóstico
├── dialogs.py          # Modales de IP, DNS, detalle de adaptador y visor ampliado
├── workers.py          # QThreads asíncronos y traducción de errores UAC
├── styles.py           # Hoja de estilos QSS oscura monocromática
├── build.ps1           # Compilación standalone con PyInstaller
├── requirements.txt    # Dependencias (PyQt6, pyinstaller)
├── .gitignore
├── GEMINI.md
└── ESTADO.md
```

## 2. Estado Actual
- **Completado (v1.0.5)**:
  - Inventario de adaptadores, configuración IPv4 (DHCP/estática) y DNS con perfiles rápidos, habilitar/deshabilitar/reiniciar e interfaz `ncpa.cpl`.
  - Renovación IP/DNS, purga de sesiones SMB/Kerberos, secuencias automáticas (*Reparación Rápida* y *Limpieza Profunda*) y restablecimiento Winsock/TCP-IP con tolerancia a retorno parcial NSI y decodificación UTF-8/OEM (`cp850`/`cp1252`).
  - Suite de diagnóstico (`ping`, `tracert`, `nslookup`, puertos TCP, `ipconfig /all`, `route`, `arp`), generación de reporte completo y exportación `.txt`.
  - UI `PyQt6` (`1080x680`, mínimo `1040x620`) con tema oscuro, filtro (`Ctrl+F`), refresco (`F5`), panel de log colapsable, ícono embebido y ejecutable compilado (`dist\GestorRedes.exe`).
- **En Progreso**: Ninguno.

## 3. Pendientes Activos
- [ ] Ejecutar prueba interactiva con privilegios UAC sobre un adaptador real (cambio DHCP/IP estática, DNS, habilitar/deshabilitar, Reparación Rápida y Limpieza Profunda).
