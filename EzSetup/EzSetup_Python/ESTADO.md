# Estado del Proyecto — EzSetup_Python

## 1. Resumen y Arquitectura

**EzSetup v3.0.0** es una aplicación de escritorio para Windows 10/11 (**Python 3.12 + PyQt6**) que unifica el aprovisionamiento corporativo, saneamiento M365, utilidades del sistema, inventario WMI y gestión/diagnóstico de redes, sin alojar activadores no oficiales ni credenciales en texto plano.

- **Stack**: `PyQt6` (tema oscuro QSS en `src/ui/styles.py`), `requests` (descargas por streaming `.tmp`), `cryptography` (`AES-256-GCM` + `PBKDF2HMAC-SHA256`), `pywin32`, `wmi` y `pyinstaller`.
- **Seguridad y portabilidad**: `shell=False` + `CREATE_NO_WINDOW` en subprocesos, validación UNC (`validate_unc_host`) y pre-chequeo rápido TCP/445 (`ensure_unc_host_reachable` en `src/system_tasks.py`, `src/workers.py` e `inventory_tasks.py` para evitar bloqueos offline), `src/modules/utilities/` y `src/modules/network/` 100% libres de referencias a Eidico/`src.config`, y resolución prioritaria `resolve_config_path()` (externo junto al `.exe` > `_MEIPASS` > desarrollo).
- **Ejecución local**: `.venv\Scripts\python.exe main.py` (o `--no-elevate` para pruebas sin UAC).
- **Compilación**: `powershell -ExecutionPolicy Bypass -File build.ps1` (`dist\EzSetup\EzSetup.exe` `--onedir --windowed --uac-admin`, copiando únicamente `config.json` neutro); opcionalmente `-Profile eidico` genera `dist\EzSetup_Eidico\EzSetup_Eidico.exe` con `config.eidico.json`.

---

## 2. Árbol de Carpetas Vigente

```text
EzSetup_Python/
├── .venv/                              # Entorno virtual Python 3.12 (gitignored)
├── assets/
│   ├── EzSetup.ico                     # Ícono oficial
│   ├── check_dark.png                  # Indicador QCheckBox
│   └── m365_sanitizer/
│       ├── Invoke-M365Sanitizer.ps1    # Referencia CLI original
│       └── modules/                    # Clear-IdentityCache, Get-OfficeDiagnostics, Reset-OfficeLicenses, Uninstall-OfficeProducts (.ps1)
├── src/
│   ├── __init__.py
│   ├── config.py                       # Carga/validación de config.json, vpn_endpoints, KnownFolders y credentials.enc
│   ├── crypto_creds.py                 # Cifrado/descifrado AES-256-GCM
│   ├── crypto_store.py                 # Fachada pública (CredentialIntegrityError / CredentialIOError)
│   ├── system_tasks.py                 # Tareas Windows, impresoras IP, diagnóstico VPN 4 capas y TASK_REGISTRY
│   ├── workers.py                      # QThreads reutilizables (red, descargas, copias, ISO, tareas)
│   ├── modules/
│   │   ├── __init__.py
│   │   ├── m365_wrapper.py             # Wrapper no interactivo (shell=False) de Suite-M365-Saneamiento
│   │   ├── utilities_tasks.py          # Registro UTILITIES_TASK_REGISTRY
│   │   ├── inventory/                  # __init__.py, inventory_tasks.py (WMI/PowerShell -> Inventario.txt)
│   │   ├── network/                    # __init__.py, net_tasks.py, network_dialogs.py, network_workers.py
│   │   └── utilities/                  # __init__.py, diagnostics.py, shell_repair.py, system_repair.py, system_tweaks.py
│   └── ui/
│       ├── __init__.py
│       ├── main_window.py              # Ventana principal, SidebarPanel desplegable, ActionRow y buscador Ctrl+F
│       ├── network_view.py             # Vista Redes (Adaptadores, Renovación y Caché, Diagnóstico)
│       ├── dialogs.py                  # Modales (Credential, PrinterInstall, M365Sanitizer, CreateLocalUser, HardwareDiagnostics, Inventory)
│       └── styles.py                   # Hoja QSS oscura unificada
├── .gitignore
├── build.ps1
├── config.eidico.json                  # Perfil corporativo opcional (gitignored)
├── config.json
├── ESTADO.md
├── GEMINI.md
├── main.py
├── manage_creds.py
└── requirements.txt
```

---

## 3. Estado Actual v3.0.0

### Resumen Consolidado (`v2.0.0` – `v2.5.0` y Fases 1–5)
- **`v2.0.0` – `v2.5.0`**: migración inicial desde `EzSetup_CMD_PS\`, catálogo declarativo en `config.json` (4 categorías + buscador `Ctrl+F`), almacén cifrado `credentials.enc` (`AES-256-GCM` + `CredentialDialog`), workers `QThread`, instalador de impresoras IP (`pnputil` + `PrintManagement`), detección de software instalado y exclusión de binarios/activadores no oficiales.
- **Fases 1–4 (Integración Monorepo)**: incorporadas en `src/modules/` las suites `Suite-M365-Saneamiento` (`m365_wrapper.py`), `Utilidades` (`utilities/` desacoplado + `CreateLocalUserDialog` / `HardwareDiagnosticsDialog`), `Inventario Eidico` (`inventory_tasks.py` + `InventoryDialog`) y `Gestor-Redes` (`network/` desacoplado + `NetworkManagerView`).
- **Fase 5 y Portabilidad**: auditoría de `shell=False` y codificación UTF-8, `resolve_config_path()`, streaming directo en M365, colapso real del panel de log en `QSplitter` (`40px`) y soporte de selección individual de servidores + prefijo fijo `eidico\` en `CredentialDialog`.

### Estado Vigente (`v3.0.0` — Modo Portable / Neutro)
- **Portabilidad y Perfiles (`src/config.py`, `main.py`, `src/system_tasks.py`, `config.json`, `config.eidico.json`)**:
  - **Perfil Neutro por defecto (`config.json`)**: 100% libre de referencias corporativas (`corporate_servers: []`, `vpn_profiles: []`), sin auto-creación de `Recursos\`. Resuelve dinámicamente `<Unidad>\Software\` mediante `resolve_software_root()` (unidad actual de la app o escaneo `D:`..`Z:` vía `GetDriveTypeW` priorizando `DRIVE_REMOVABLE` y luego `DRIVE_FIXED`).
  - **Perfil Corporativo (`--profile eidico` o `--config <ruta>`)**: carga `config.eidico.json` (gitignored), habilitando la pestaña **`Herramientas y Accesos`** al inicio, branding `EzSetup Eidico v3.0.0`, píldoras de servidores (`172.30.0.13` y `172.31.11.146`) en el header, fila **`Verificar VPN`** en `Diagnóstico de Red`, Revit LT 2020.1 (`RevitLT_2020_G1_Win_64bit_r1_dlm_001_004.sfx.exe` + `Crack` en `⋮`), AutoCAD 2021 (`Bloquear Firewall y Caché` manual en `⋮`) y `kms.bat` sin `KMS.txt`.
- **UI/UX y Navegación (`src/ui/main_window.py`, `src/ui/styles.py`, `config.json`)**:
  - Barra lateral compacta (`245px`) con paleta oscura **Navy & Carmesí** (`#191D2B` fondo, `#131622` barra lateral, `#22283B`/`#343D59` tarjetas, `#161A26` inputs/consolas, `#EDF2F7`/`#B0BCD6` textos, `#4A5578` conectores en `L`, scrollbars slim `11px` con acento `#E05263` al presionar, emblema vectorial `Ez` (`QSvgRenderer` `32x32` HiDPI) + título `Segoe UI` `15pt` negrita `Setup` (`#EDF2F7`) en neutro o `Eidico` (`#E05263`) en corporativo, selección activa `#232B45` con barra `#E05263`, encabezados `#93C5FD`, variantes `PrimaryButton` (`#2563EB`)/`QueryButton`/`ReportButton`/`DangerButton`) y 3 categorías raíz: **`Instaladores`** (inicio por defecto), **`Reparaciones y Diagnóstico`** y **`Redes`**, más sección inferior **`ACCESOS RÁPIDOS`** con botones uniformes con borde (`#1D2233`/`#343D59`, hover `#E05263`) y confirmación `QMessageBox` adaptados por perfil: 7 botones en perfil neutro (`Reparación Completa Automática`, `Reparar Explorer y Barra de Tareas`, `Caché de Iconos y Registro`, `Sanitizer O365`, `Activación KMS`, `Reparación Rápida de Red`, `Renovar IP y DNS (Completo)`) y 8 en perfil Eidico (reemplaza Explorer/Red rápida por `Inventario de Equipo`, `Impresoras de Oficina` y `Credenciales de Servidores`). Categorías ausentes o con `"enabled": false` (como `EIDICO`) no se renderizan.
  - Header sin píldoras IP cuando `corporate_servers` está vacío (conserva indicador `Administrador`/`Sin UAC` y botón `Verificar Red`, que en modo neutro ejecuta verificación de salida a Internet y DNS actualizando la píldora de `Redes` y la barra inferior).
  - **Instaladores**: subgrupo **`OFIMÁTICA`** (Office ProPlus 2021 como `O365ProPlus2021Retail.img`, Project Pro 2021 y Visio Pro 2021 desde `Software\Ofimatica\` con `Descargar IMG oficial` en `⋮` hacia `Software\Ofimatica\` o `Descargas` como respaldo; más Nitro PDF Pro MSI en `Software\Ofimatica\NitroPDF\nitro_pro13_x64.msi` con acción `Patch` en `⋮` y soporte `msiexec.exe /i` en `workers.py`/`system_tasks.py`) y subgrupo **`CAD Y BIM`** (AutoCAD 2021 con acciones `⋮` `Crack` y `Bloquear Firewall y Caché` vía `block_autodesk_firewall_and_cache`, más Revit LT 2020.1 con `Crack` en `⋮`).
  - **Reparaciones y Diagnóstico**: incluye `Reparar Explorer y Barra de Tareas` (`repair_explorer_taskbar` en `src/system_tasks.py`: reinicio de procesos Shell/StartMenu/SearchHost, limpieza de `TempState`/`IrisService` y re-registro AppX); `generate_battery_report` guarda `battery-report.html` en `Descargas` en perfil Eidico y en `%TEMP%` en perfil neutro; sin `.NET Framework 3.5`, `Gestor de Redes` ni `Hard Disk Sentinel Pro`; `Activación KMS` apuntando a `Software\Ofimatica\kms.bat` (sin referencias a `KMS.txt`).
- **Vista Redes (`src/ui/network_view.py`)**:
  - `NetworkManagerView` montada directo en `MainWindow.stack` con 2 subvistas: **`Adaptadores y Caché`** (interfaces detectadas con `Solo conectados` activo por defecto + `ncpa.cpl` + secuencias automáticas `Reparación Rápida de Red`, renovación IP/DNS con reporte de IPv4 actual/lease y reparación TCP/IP) y **`Diagnóstico de Red`** (pruebas activas con `Ping` `-n` (`QComboBox` editable `4, 8, 10, 20, 50, 100` con `QIntValidator(1, 999)`) / `Continuo (-t)` en streaming vía `PingStreamWorker` y botón `Detener`, Traceroute, NSLookup, Puerto TCP, botón **`IP Pública`** hacia `https://ip.itecsa.com/` + tablas del sistema con `QueryButton`/`ReportButton` + salida amplia; barra `Verificar VPN` oculta cuando `vpn_profiles` está vacío). `src/modules/network/` libre de referencias corporativas.
- **Diálogos (`src/ui/dialogs.py`)**:
  - `CredentialDialog`: selector individual de servidores, ingreso manual restringido a Benavidez (`eidico\`) con carga automática de AWS (`foxeidico`) desde `credentials.enc`, y botón independiente **`Crear Accesos Directos de Red`** (pasa los servidores seleccionados a `create_network_shortcuts` con registro explícito por servidor e ícono local `imageres.dll,137` sin probing SMB) para generar ambos `.lnk` en el Escritorio sin requerir usuario ni contraseña.
  - `M365SanitizerDialog` (`580px`, sin scroll horizontal) con 6 opciones, ejecución directa (`what_if=False`) y confirmación previa en acciones destructivas.
  - `InventoryDialog`: fechas `Antigüedad` y `Fecha de compra` opcionales mediante checkbox (`Sin especificar` por defecto, fila `TransparentRow`, `ExpandingFieldsGrow` y `QDateEdit` `min-height: 32px` con `::drop-down`/`::down-arrow` estilizados) y opción `"Otro"` en `Propiedad de:` con visibilidad conjunta de etiqueta y campo `Especificar:`.
  - `PrinterInstallDialog`: lista enmarcada con formato limpio `<nombre> (<ip>)` sin sufijo de driver en checkboxes manteniendo `driver_name`/`inf_path` internos en `config.eidico.json` (incluye `RICOH MP 501 PCL 6 P2` en `172.30.200.33`, `HP DesignJet T250 24-in V4` en `172.30.200.25` y sufijo automático `(<IP>)` en `install_network_printers` ante colas duplicadas en otro puerto).

---

## 4. Próximos Pasos

1. Compilar `dist\EzSetup\EzSetup.exe` manualmente cuando se requiera con `powershell -ExecutionPolicy Bypass -File build.ps1`.
2. Probar `dist\EzSetup\EzSetup.exe` en un equipo Windows 10/11 limpio desde pendrive verificando la resolución de `<Unidad>\Software\` y la descarga de los `.img` de Office.
