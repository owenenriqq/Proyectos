# Estado del Proyecto — Inventario Eidico [LEGACY / SOLO REFERENCIA]

Funcionalidad integrada de forma nativa en `..\EzSetup\EzSetup_Python` (`src/modules/inventory/inventory_tasks.py`). Se conserva `Inventario3.py` únicamente como referencia histórica.

## Arquitectura de Referencia (`Inventario3.py`)
- **Elevación UAC**: `IsUserAnAdmin()` y relanzamiento con `ShellExecuteW(..., "runas", ...)`.
- **Captura en `QThread` (`WorkerInventario`)**: `socket.gethostname()`, `Win32_OperatingSystem` y `Win32_Processor` vía `wmi` (`pythoncom.CoInitialize`/`CoUninitialize`), RAM total y factor de forma (`Win32_PhysicalMemory`) y clasificación de discos (`HDD`, `SSD SATA`, `NVMe`) vía `Get-PhysicalDisk` en PowerShell oculto (`0x08000000`).
- **UI y salida**: Formulario compacto `PyQt6` (`350x300`) que anexa registros delimitados por `|` en `\\fileserver2025\IT\SOFT-INVENTARIO\Inventario.txt` (UTF-8).
