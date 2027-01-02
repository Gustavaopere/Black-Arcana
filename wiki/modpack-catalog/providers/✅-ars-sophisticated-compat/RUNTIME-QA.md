# Sophisticated Backpacks: Ars Compat - runtime QA gate

Status: `NOT_TESTED / FAIL-CLOSED`

## O que foi comprovado

- Contrato estático por inspeção do JAR físico 0.3.0 (SHA-1/SHA-256 registrados), bytecode (`javap`) e recursos (recipes/models/lang/tag/mods.toml).
- Universo de 9 objetos provider-owned identificado e documentado.

## O que NÃO foi comprovado

- Nenhum teste in-game, dedicado/cliente integrado, multiplayer, ou reprodução de tick real foi executado.
- Nenhuma confirmação de interação runtime com versões específicas instaladas de Ars Nouveau/Sophisticated além das dependências declaradas.
- Nenhuma medição de performance/timing real.
- Nenhum hook mutador foi homologado.

## Gate

- `physical_qa = NOT_TESTED`
- `mutating_hook = NOT_VERIFIED`
- `NO_MUTATION`

Qualquer uso futuro em perks/integrações deve tratar este provider como **fail-closed** até QA físico controlado e boundary de mutação homologado.
