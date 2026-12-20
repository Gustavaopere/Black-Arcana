# Goety Iron 3.1 — `convert_knight_to_fireboss`

Estado: **✅ ESTRUTURA ESTÁTICA DOCUMENTADA (nível 2 delimitado) / `COUNTED_EXACT` / ⚠️ NÃO CERTIFICADO COMPLETE_PERK_READY**. Contrato de ritual comprovado no JAR hash-matched; efeitos runtime, settlement e QA permanecem **NÃO VERIFICADO**.

## 1. Identidade e proveniência

- **Mod/provider:** Goety Iron (`goetyiron`).
- **Objeto:** ritual não-Focus `convert_knight_to_fireboss` (`data/goetyiron/recipe/convert_knight_to_fireboss.json`).
- **Resource path literal:** `data/goetyiron/recipe/convert_knight_to_fireboss.json`
- **Resultado semântico do ritual:** `goetyiron:fire_boss_servant`
- **Ordinal não-Focus:** 6/12
- **+0 novas identidades semânticas** (dedupe fechado pelo inventário exato).
- **Tipo:** ritual Goety `goety:ritual`
- **Recipe type do pacote:** `goety:ritual`
- **Campo `ritual_type`:** `goety:convert_complete_tamed` (`ritual_type=goety:convert_complete_tamed`) — outcome `goety:jei_dummy/none`.
- **Proveniência:** Artefato: `GoetyIron-1.21.1-NeoForge-3.1.jar` (SHA-1 `c8529867e798661ed01fb2948abda23735888fc6`, CurseForge project/file 1367643/8662179, modid `goetyiron` v3.1, NeoForge 1.21.1, licença publicada divergente MIT vs All Rights Reserved; postura clean-room mais restritiva).
- **Fonte de verdade (estática):** `data/goetyiron/recipe/convert_knight_to_fireboss.json` + `RITUAL-CARDS-3.1.md` / `RITUAL-INVENTORY-EXACT-3.1.md`.

## 2. Ativação, condições e causalidade

- **Ativação:** ritual Goety executado com `activation_item=irons_spellbooks:hellrazor`.
- **Craft type:** `expert_nether`. **Research:** `None`.
- **entity_to_convert:** `{'tag': 'goety:ancientknight', 'display_name': 'entity.irons_spellbooks.citadel_keeper'}`; **entity_to_convert_tag:** `N/A`.
- **Condições:** ingredientes/activation item presentes; requisitos de estrutura/altar do Goety: **NÃO VERIFICADO**.
- **Causalidade runtime (o que acontece ao converter/summon):** **NÃO VERIFICADO** além do outcome declarado.

## 3. Efeitos primários e secundários

- **Nota de evidência:** o campo `result` do recipe é `goety:jei_dummy/none` (marcador placeholder de JEI); o outcome semântico real auditado é `goetyiron:fire_boss_servant` conforme inventário exato.

- **Primário (declarado):** outcome de ritual `goety:jei_dummy/none` (craft/convert conforme `ritual_type=goety:convert_complete_tamed`).
- **Secundários/runtime:** **NÃO VERIFICADO**.

## 4. Parâmetros e fórmulas

Campos de runtime (dano, efeitos aplicados, targeting fino, settlement real) **NÃO VERIFICADOS individualmente** por esta ficha; apenas o contrato de ritual estático foi extraído.

| Parâmetro | Valor | Fonte |
|---|---:|---|
| ritual_type | `goety:convert_complete_tamed` | `convert_knight_to_fireboss.json` |
| craftType | `expert_nether` | `convert_knight_to_fireboss.json` |
| activation_item | `irons_spellbooks:hellrazor` | `convert_knight_to_fireboss.json` |
| soulCost | `500` | `convert_knight_to_fireboss.json` |
| duration | `30` | `convert_knight_to_fireboss.json` |
| research | `None` | `convert_knight_to_fireboss.json` |
| ingredients | `irons_spellbooks:legendary_ink, irons_spellbooks:legendary_ink, irons_spellbooks:cinderous_soulcaller, irons_spellbooks:betrayer_signet, irons_spellbooks:divine_soulshard, irons_spellbooks:fire_upgrade_orb, irons_spellbooks:decrepit_key, irons_spellbooks:pyrium_staff, goetyiron:fiery_focus, irons_spellbooks:legionnaire_flamberge` | `convert_knight_to_fireboss.json` |
| entity_to_convert | `{'tag': 'goety:ancientknight', 'display_name': 'entity.irons_spellbooks.citadel_keeper'}` | `convert_knight_to_fireboss.json` |
| entity_to_convert_tag | `N/A` | `convert_knight_to_fireboss.json` |
| result | `goety:jei_dummy/none` | `convert_knight_to_fireboss.json` |

## 5. Grafos técnicos e consumidores

- **IDs:** recipe `goetyiron:convert_knight_to_fireboss`; outcome `goety:jei_dummy/none`.
- **Consumidores:** framework de rituais Goety; outcome referencia entidade/item conforme result.
- **Hooks Black Arcana:** nenhum.

## 6. Autoria, estado e persistência

- **Autoria:** Goety Iron (k1saki), clean-room restritivo por divergência de licença.
- **Estado:** estático delimitado; não certificado.
- **Persistência:** **NÃO VERIFICADO**.

## 7. Interoperabilidade e design de perks

- **Superfície segura:** identidade/contrato de ritual estático. Sem mutação.
- **Riscos:** conversão/summon runtime não verificado; não assumir comportamento.

## 8. Validação e pendências

- Ver também: [RITUAL-INVENTORY-EXACT-3.1.md](../RITUAL-INVENTORY-EXACT-3.1.md), [EXACT-3.1-ARTIFACT-AUDIT.md](../EXACT-3.1-ARTIFACT-AUDIT.md).

- **Validado:** JSON extraído do JAR hash-matched (`c8529867e798661ed01fb2948abda23735888fc6`).
- **Não verificado:** comportamento runtime, settlement, compat, QA Survival.
- **Próximo passo seguro:** bytecode da classe ritual/spell relacionada se necessário para certificação.
