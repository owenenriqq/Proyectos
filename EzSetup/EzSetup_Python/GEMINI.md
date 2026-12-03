# Reglas — EzSetup_Python
- Desarrollar y probar exclusivamente en `EzSetup_Python\`. Prohibido modificar `..\EzSetup_CMD_PS\`.
- **Arquitectura Dual v3.0.0:**
  - **Perfil Portable/Neutro (por defecto):** `config.json` debe mantenerse 100% libre de referencias corporativas (IPs internas, UNC, VPNs o menciones a Eidico), resolviendo dinámicamente `<Unidad>\Software\` (sin auto-creación de `Recursos\`).
  - **Perfil Corporativo (`--profile eidico`):** `config.eidico.json` (gitignored) concentra exclusivamente los servidores, VPNs, rutas UNC, impresoras y herramientas internas de Eidico. Toda mejora exclusiva de empresa debe escribirse solo en `config.eidico.json` o condicionarse en Python a su presencia.
- **Aislamiento de módulos:** Mantener `src\modules\utilities\` y `src\modules\network\` 100% libres de referencias a Eidico (`src.config`, `credentials.enc`).
- **Validación dual:** Al modificar UI (`src\ui\`), `src\config.py` o `src\system_tasks.py`, verificar que no se rompa ni el arranque neutro (`main.py`) ni el corporativo (`main.py --profile eidico`).
- Solicitar credenciales para `cmdkey` siempre en tiempo de ejecución desde `src/ui/dialogs.py`.
- **Prohibido en Git:** No incluir `config.eidico.json`, `Recursos\`, ni activadores no oficiales (`KMS.bat`, `Crack.zip`, `Patch.zip`, `.reg`).