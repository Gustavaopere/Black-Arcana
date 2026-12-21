# Iron's Spells 'n Spellbooks — drift note (installed 3.16.4 vs catalog 3.16.3)

Status: `VERSION DRIFT (installed 1.21.1-3.16.4 vs catalog 3.16.3 source-pin) / ROSTER STRUCTURAL CHECK: NO SPELL ADDED/REMOVED AT CLASS LEVEL / CURRENT PHYSICAL IDENTITY NOT RE-VERIFIED / NOT RE-CERTIFIED / FAIL-CLOSED`

## Installed physical authority (local modpack, this pass — 2026-12-19)

- Installed JAR: `irons_spellbooks-1.21.1-3.16.4.jar` (read-only authority for the current instance);
- physical SHA-1: `6a3758ab1861176cebe5fb0b3b536a0b3f678213`;
- physical size: `13.900.016` bytes;
- `jar tf` structural inventory: `4.478` entries, `1.413` JSON resources, **0 spell data JSONs** — Iron's Spells registers spells in code, not in data JSONs;
- spell implementation roster: **113 classes** at `io/redspace/ironsspellbooks/spells/<school>/<Name>Spell.class`, across the same 9 native schools (blood 10, eldritch 7, ender 16, evocation 17, fire 14, holy 13, ice 12, lightning 11, nature 13);
- roster evidence kept at `scratch/irons_spells_3164.txt` and `scratch/irons_spells_3164_roster.txt` (session scratch, not versioned).

## Drift from prior catalog (3.16.3 source-pin)

- Prior catalog pin: `iron431/irons-spells-n-spellbooks@e4056af90302d37eb1739f5ff05020b020e6e252` declaring `1.21.1-3.16.3` (see Provenance below);
- installed identity is now `3.16.4` — version/hash drift, so **no semantic re-certification** of the 110-skill catalog is performed against the installed artifact (fail-closed protocol, same as providers 102/104/105);
- structural check only (no decompilation): the 113-class roster of the installed 3.16.4 maps 1:1 onto the spell entries already cataloged on `main` (113 `CAUSAL-PERKS-*-3.16.3.md` spell files, including `soulfire-ray`, `thunder-step` and legacy `cloud-of-regeneration`), with the only naming variance being the class `DragonBreath` vs file stem `DRAGONS-BREATH`;
- `SoulfireRaySpell.java` was verified present in the pinned 3.16.3 source tree (`e4056af`, `src/main/java/io/redspace/ironsspellbooks/spells/fire/` lists 14 files including `SoulfireRaySpell.java`);
- **no spell class added or removed** between the pinned 3.16.3 roster and the installed 3.16.4 roster at the class-name level; behavioral differences inside classes, if any, are **not** assessed in this drift pass;
- the existing ✅/certifications remain valid **only for the pinned 3.16.3 source**; the current physical 3.16.4 identity is **NOT re-verified / NÃO revalidado**;
- the README table "110/110 COMPLETO" vs INDEX "0/111" counter divergence is a pre-existing `provider_index_consistency` gate item and is not touched by this drift note.

## Prior 3.16.3 catalog (kept below as historical; source-pin evidence valid, current physical identity not re-verified)

# Iron's Spells 'n Spellbooks — índice canônico do provider

- **Mod ID:** `irons_spellbooks`
- **JAR do pack:** `irons_spellbooks-1.21.1-3.16.3.jar`
- **Runtime:** `1.21.1-3.16.3`
- **Regra:** todo spell ativo recebe ficha canônica individual; implementações deprecated preservadas não inflam a contagem ativa.

## Progresso do catálogo individual

| Escola | Total ativo | Fichas ativas | Estado |
|---|---:|---:|---|
| Blood | 10 | 10 | `COMPLETO` |
| Eldritch | 7 | 7 | `COMPLETO` |
| Ender | 16 | 16 | `COMPLETO` |
| Evocation | 17 | 17 | `COMPLETO` |
| Fire | 13 | 13 | `COMPLETO` |
| Holy | 12 | 12 | `COMPLETO` |
| Ice | 12 | 12 | `COMPLETO` |
| Lightning | 10 | 10 | `COMPLETO` |
| Nature | 13 | 13 | `COMPLETO` |

# Cobertura do Iron's base: **110/110 — COMPLETO**

Todos os spells ativos das nove escolas nativas possuem ficha individual na hierarquia `providers/irons-spells/<escola>/<spell>.md`.

`COMPLETO` significa cobertura documental: cada ficha registra os campos obrigatórios com evidência verificável ou `NÃO VERIFICADO`. Não significa que todos os internals de entities/effects tenham sido decompilados, nem que QA visual/client-real esteja encerrado.

## Provenance

- catálogo player-facing atual: `https://iron.wiki/spells/`;
- source instalado auditado: `iron431/irons-spells-n-spellbooks@e4056af90302d37eb1739f5ff05020b020e6e252`;
- esse commit declara Minecraft `1.21.1` e mod version `1.21.1-3.16.3` no próprio `gradle.properties`;
- quando a documentação pública e o source divergem, ambas as evidências são preservadas e a divergência é explicitada;
- IDs históricos não são renomeados na Wiki: por exemplo Acid Spit=`acid_orb` e Poison Spray=`poison_breath`.

## Spells legados/deprecated fora da contagem ativa

- `holy/cloud-of-regeneration.md` — implementação ainda presente no source 3.16.3, `Deprecated=true`, ausente do catálogo ativo.

## Escolas nativas

Blood 10; Eldritch 7; Ender 16; Evocation 17; Fire 13; Holy 12; Ice 12; Lightning 10; Nature 13. **Total: 110.**

## Estrutura e ownership

`providers/irons-spells/<escola>/<spell>.md`

Spells de addons permanecem no provider que realmente os registra, mesmo quando usam uma escola do Iron's. A cobertura 110/110 **não** significa que o ecossistema Iron's do modpack esteja todo catalogado: addons/providers externos continuam no backlog próprio.

## Próximo gate

Depois do base 110/110, o trabalho migra para os providers/addons instalados e para suas classificações nativas. Fase 3/criação de spells novas continua dependente de deduplicação contra esse ecossistema ampliado; o base completo sozinho não prova uma lacuna.

## Campos obrigatórios

Status/provider/versão/ID/escola; descrição; níveis/raridade; cast/channel; recurso/custo/cooldown; dano/cura/tipo; alcance/área/duração; scaling/caps; targets/PvP/bosses/summons; requisitos/obtenção/aprendizado; itens/focus/rituais; VFX/animação/áudio; bridges; deduplicação; bugs/QA/fail-closed; fonte/evidência.
