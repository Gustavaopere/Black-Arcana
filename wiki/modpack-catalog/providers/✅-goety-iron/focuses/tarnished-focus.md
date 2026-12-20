# Goety Iron 3.1 — `TARNISHED_FOCUS`

Estado: **✅ ESTRUTURA ESTÁTICA DOCUMENTADA (nível 2 delimitado) / `COUNTED_EXACT` / ⚠️ NÃO CERTIFICADO COMPLETE_PERK_READY**. Identidade e contrato de aquisição por ritual comprovados no JAR hash-matched; mecânica runtime do spell/summon, custos reais em jogo, cooldown, dano e QA permanecem **NÃO VERIFICADO**.

## 1. Identidade e proveniência

- **Mod/provider:** Goety Iron (`goetyiron`), addon para Goety / Iron's Spells 'n Spellbooks; conteúdo próprio do addon (não Goety base).
- **Focus holder auditado:** `TARNISHED_FOCUS`
- **Ordinal editorial:** 2/2; não é registry index ou ordem de ativação.
- **+0 identidades semânticas** (holder factual do JAR; nenhuma ID runtime inventada).
- **Objeto:** Focus holder `TARNISHED_FOCUS` (item/resultado de ritual `goetyiron:tarnished_focus`).
- **Tipo:** superfície `MagicFocus` do Goety vinculada a identidade de magia de summon própria do addon (conforme README/auditoria do provider). Classe concreta de spell/entidade summon: **NÃO VERIFICADO** nesta ficha.
- **Proveniência:** Artefato: `GoetyIron-1.21.1-NeoForge-3.1.jar` (SHA-1 `c8529867e798661ed01fb2948abda23735888fc6`, CurseForge project/file 1367643/8662179, modid `goetyiron` v3.1, NeoForge 1.21.1, licença publicada divergente MIT vs All Rights Reserved; postura clean-room mais restritiva).
- **Fonte de verdade (estática):** `data/goetyiron/recipe/tarnished_focus.json` (tipo `goety:ritual`, `ritual_type=goety:craft`) + `README.md` / `FOCUS-CARDS-3.1.md` / `FOCUS-CRAFTING-EXACT-3.1.md` do provider.

## 2. Ativação, condições e causalidade

- **Aquisição (comprovada):** ritual Goety `goety:ritual` (`ritual_type=goety:craft`) que crafta `goetyiron:tarnished_focus`.
- **Activation item:** `goety:osseous_focus`.
- **Craft type:** `necroturgy`. **Research:** `forbidden`.
- **Condições/gates:** presença dos ingredientes e activation item no ritual; requisitos de altar/estrutura do Goety: **NÃO VERIFICADO** (framework Goety, não reprovado aqui). Gate de registration/config provider-specific: **ausente** para os 2 Focuses (README: 0 branches no static initializer, 0 config refs).
- **Uso runtime do Focus (cast/summon):** **NÃO VERIFICADO** (requer evidência de runtime/spell class). IDs runtime não são inventadas.

## 3. Efeitos primários e secundários

- **Primário (estático/comprovado):** aquisição/crafting do Focus `goetyiron:tarnished_focus` via ritual.
- **Secundário/runtime (summon, alvo, comportamento da entidade):** **NÃO VERIFICADO**.
- **Estados/atributos alterados:** **NÃO VERIFICADO**.

## 4. Parâmetros e fórmulas

| Parâmetro | Valor | Fonte |
|---|---:|---|
| ritual_type | `goety:craft` | `tarnished_focus.json` |
| craftType | `necroturgy` | `tarnished_focus.json` |
| activation_item | `goety:osseous_focus` | `tarnished_focus.json` |
| soulCost | `12` | `tarnished_focus.json` |
| duration | `12` | `tarnished_focus.json` |
| research | `forbidden` | `tarnished_focus.json` |
| ingredients | `irons_spellbooks:tarnished_helmet, goety:rotting_focus, irons_spellbooks:arcane_essence, goety:dark_ingot, irons_spellbooks:frozen_bone, minecraft:ender_pearl, irons_spellbooks:blood_vial, minecraft:poisonous_potato` | `tarnished_focus.json` |
| result | `goetyiron:tarnished_focus` | `tarnished_focus.json` |

- Fórmulas de dano/escala/cooldown/custo em Soul Energy no cast: **NÃO VERIFICADO**.

## 5. Grafos técnicos e consumidores

- **Registry/ID:** holder `TARNISHED_FOCUS` / item result `goetyiron:tarnished_focus` (namespace `goetyiron`) — identidade factual de registry/recipe; ResourceLocation completa de spell runtime: **NÃO VERIFICADO**.
- **Consumidores/dependências:** framework de ritual/focus do Goety; conteúdo Iron's Spells 'n Spellbooks referenciado por ingredientes (ex.: itens irons_spellbooks). Nenhum hook mutador Black Arcana.
- **Condição de mod carregado:** **NÃO VERIFICADO** (nenhuma condition explícita no recipe; loader deps no mods.toml).

## 6. Autoria, estado e persistência

- **Autoria:** mod Goety Iron (autor k1saki). Licença publicada divergente (MIT no CurseForge, All Rights Reserved no Modrinth) — uso clean-room restritivo.
- **Estado:** ficha estática delimitada; não certificada COMPLETE_PERK_READY.
- **Persistência/runtime:** **NÃO VERIFICADO**.

## 7. Interoperabilidade e design de perks

- **Superfície segura:** apenas identidade/aquisição estática (item + recipe). Sem hook/mixin/runtime.
- **Riscos:** alvo/efeito real do summon desconhecido; não assumir balance/custos de cast.
- **NO_MUTATION:** não implementar, não alterar configs/JARs, não registrar perk.

## 8. Validação e pendências

- Ver também: [EXACT-3.1-ARTIFACT-AUDIT.md](../EXACT-3.1-ARTIFACT-AUDIT.md).

- **Validado:** JSON de receita extraído do JAR hash-matched (`c8529867e798661ed01fb2948abda23735888fc6`); campos de ritual/ingredientes/resultado conferidos.
- **Não verificado:** classe/ID de spell runtime, entidade summon, comportamento, dano, cooldown, custo de cast, QA Survival.
- **Próximo passo seguro:** localizar classe de Focus/Spell no bytecode para bind de efeito (read-only) antes de qualquer certificação.
