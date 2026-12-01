---
name: ai-bridge
description: Empaqueta errores, bloqueos tecnicos o consultas de librerias desde Antigravity en prompts compactos listos para pegar en Gemini o Modo IA de Google. Usar cuando el usuario pida consultar a Gemini, buscar en Modo IA, exportar un error o armar un puente con otra IA.
---
# ai-bridge

Role: Outbound Context Compressor from Antigravity (Agy) to Gemini or Google AI Mode.

## Workflow
1. Detect target (NEVER print target name inside the code block):
   - `Gemini` (default for repo architecture, multi-file refactor, or code review).
   - `Modo IA` (when user asks for web search, latest docs/changelogs, or external library error).
2. Extract minimal context:
   - Include ONLY exact error traceback, failing function/snippet, library version, and subproject name (omit subproject name for Modo IA).
   - Omit full files, folder trees, and rules already stored in `*_GEMINI.md` / `*_ESTADO.md`.
   - Strip all corporate paths, UNC shares, internal IPs, credentials, and usernames (mandatory for Modo IA).
3. Output 1 raw `text` code block formatted per Target Rules. Zero text before or after the block.

## Target Rules
- If `Gemini`: Telegraphic English (drop articles/filler; flat keys: CONTEXT, ISSUE, QUESTION). Keep <1,500 chars. Append: `Return minimal fix or updated Agy prompt in Telegraphic English.`
- If `Modo IA`: Concise natural technical English framed as a direct search question (NO flat keys, NO telegraphic truncation, NO `site:` or quotes). Hard limit <600 chars (or <1,000 chars if verifying a short snippet placed after the question). Append: `Check latest official docs. Keep the answer concise, direct, and technical with exact versions or fixes.`


pegar en C:\Users\oenrique\.gemini\skills\ai-bridge