# Índice do catálogo - Monsters Spellbooks

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga não constitui prova.

**Catálogo desta árvore:** 🟡 catálogo parcial/condicionado (identidades estáticas das spells registradas documentadas; universo integral do provider e homologação de comportamento permanecem não verificados).

**Fichas catalogadas (somente fichas detectadas): 98/98 (spells individuais detectadas nesta árvore).**

**Barra das fichas catalogadas:** `████████████████████ - 100.0%` (apenas fichas de spell individuais detectadas nesta subárvore; não encerra universo integral do provider).

**Limite da prova do catálogo:** as fichas cobrem identidades estáticas de registry/classes observadas para 98 spells no JAR SHA-exato 0.0.16.3; comportamento, parâmetros, targeting, custos, cooldown, dano, summons, perks e QA permanecem NÃO VERIFICADO salvo evidência adicional por objeto. O universo integral do provider (além das 98 spells registradas) continua não verificado.

**Homologadas para perks (somente fichas detectadas): 0/98.**

**Barra dos contratos técnicos estáticos:** `░░░░░░░░░░░░░░░░░░░░ - 0.0%`

**Limite da homologação:** identidade estática COUNTED_EXACT não promove contrato técnico estático completo, hooks mutadores nem QA físico.

**Homologação integral para perks:** ⛔ NÃO HOMOLOGADO como 100%; sem API/hook mutador real e sem QA físico.

## Subpastas

- [spells/](./spells/INDEX.md) — 98 fichas individuais de spell (identidade estática).

## Evidências / apoio

- [README.md](./README.md)
- [SPELL-CATALOG.md](./SPELL-CATALOG.md)
- [SPELL-CARDS-RELEASE-INTERVAL-0.0.16.3.md](./SPELL-CARDS-RELEASE-INTERVAL-0.0.16.3.md)
- [SCHOOLS-AND-AUTHORITY.md](./SCHOOLS-AND-AUTHORITY.md)
- [RUNTIME-AND-SAFETY.md](./RUNTIME-AND-SAFETY.md)
- [EVIDENCE-AND-PROVENANCE.md](./EVIDENCE-AND-PROVENANCE.md)

## Nota de correção (2026-12-22, auditoria OpenCode)

- Corrigido índice que reportava incorretamente `0/0` / "nenhuma ficha individual detectada" apesar da presença de 98 fichas em `spells/` e da evidência README/CI já mergeada (PR #1440, main `bedb6dc73`).
- Contagem baseada em arquivos `spells/*.md` excluindo `spells/INDEX.md` (98 arquivos).
- Nenhuma promoção de comportamento/QA/hook mutador; status permanece parcial/condicionado.
