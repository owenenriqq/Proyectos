# Estado del Proyecto — Suite-M365-Saneamiento [LEGACY / SOLO REFERENCIA]

Suite modular portátil en PowerShell 5.1 integrada en `..\EzSetup\EzSetup_Python` (`assets\m365_sanitizer\` y `src\modules\m365_wrapper.py`). Se conserva únicamente como referencia histórica.

## Componentes de Referencia
- `Iniciar-M365Sanitizer.bat` / `Invoke-M365Sanitizer.ps1`: Lanzador con elevación UAC y menú interactivo (opciones 1–8), soporte `-WhatIf` y logging en `logs\`.
- `modules\Get-OfficeDiagnostics.ps1`: Diagnóstico solo lectura (C2R/MSI, `sppc.dll` VFS, redirecciones IFEO, `ospp.vbs /dstatus`, cachés WAM/OneAuth/TokenBroker y vNext).
- `modules\Clear-IdentityCache.ps1`: Limpieza de `OneAuth`, `IdentityCache`, `TokenBroker`, `Microsoft.AAD.BrokerPlugin`, `cmdkey` y claves en `HKCU`.
- `modules\Reset-OfficeLicenses.ps1`: Respaldo/eliminación de `sppc.dll`, `ospp.vbs /unpkey`, limpieza vNext y registro de licencias.
- `modules\Uninstall-OfficeProducts.ps1`: Opción 8 para inventario C2R/MSI y desinstalación selectiva o total con limpieza profunda (`ClickToRunSvc`, tareas, identidad y licencias).
