# Goety Iron 3.1 — `convert_piglin_to_alchemist_servant`

Estado: **✅ ESTRUTURA ESTÁTICA DOCUMENTADA (nível 2 delimitado) / `COUNTED_EXACT` / ⚠️ NÃO CERTIFICADO COMPLETE_PERK_READY**. Contrato de ritual comprovado no JAR hash-matched; efeitos runtime, settlement e QA permanecem **NÃO VERIFICADO**.

## 1. Identidade e proveniência

- **Mod/provider:** Goety Iron (`goetyiron`).
- **Objeto:** ritual não-Focus `convert_piglin_to_alchemist_servant` (`data/goetyiron/recipe/convert_piglin_to_alchemist_servant.json`).
- **Resource path literal:** `data/goetyiron/recipe/convert_piglin_to_alchemist_servant.json`
- **Resultado semântico do ritual:** `goetyiron:alchemist_servant`
- **Ordinal não-Focus:** 7/12
- **+0 novas identidades semânticas** (dedupe fechado pelo inventário exato).
- **Tipo:** ritual Goety `goety:ritual`
- **Recipe type do pacote:** `goety:ritual`
- **Campo `ritual_type`:** `goety:convert_complete_tamed` (`ritual_type=goety:convert_complete_tamed`) — outcome `goety:jei_dummy/none`.
- **Proveniência:** Artefato: `GoetyIron-1.21.1-NeoForge-3.1.jar` (SHA-1 `c8529867e798661ed01fb2948abda23735888fc6`, CurseForge project/file 1367643/8662179, modid `goetyiron` v3.1, NeoForge 1.21.1, licença publicada divergente MIT vs All Rights Reserved; postura clean-room mais restritiva).
- **Fonte de verdade (estática):** `data/goetyiron/recipe/convert_piglin_to_alchemist_servant.json` + `RITUAL-CARDS-3.1.md` / `RITUAL-INVENTORY-EXACT-3.1.md`.

## 2. Ativação, condições e causalidade

- **Ativação:** ritual Goety executado com `activation_item=irons_spellbooks:nature_rune`.
- **Craft type:** `magic`. **Research:** `None`.
- **entity_to_convert:** `{'tag': 'goety:piglins', 'display_name': 'entity.minecraft.piglin'}`; **entity_to_convert_tag:** `N/A`.
- **Condições:** ingredientes/activation item presentes; requisitos de estrutura/altar do Goety: **NÃO VERIFICADO**.
- **Causalidade runtime (o que acontece ao converter/summon):** **NÃO VERIFICADO** além do outcome declarado.

## 3. Efeitos primários e secundários

- **Nota de evidência:** o campo `result` do recipe é `goety:jei_dummy/none` (marcador placeholder de JEI); o outcome semântico real auditado é `goetyiron:alchemist_servant` conforme inventário exato.

- **Primário (declarado):** outcome de ritual `goety:jei_dummy/none` (craft/convert conforme `ritual_type=goety:convert_complete_tamed`).
- **Secundários/runtime:** **NÃO VERIFICADO**.

## 4. Parâmetros e fórmulas

Campos de runtime (dano, efeitos aplicados, targeting fino, settlement real) **NÃO VERIFICADOS individualmente** por esta ficha; apenas o contrato de ritual estático foi extraído.

| Parâmetro | Valor | Fonte |
|---|---:|---|
| ritual_type | `goety:convert_complete_tamed` | `convert_piglin_to_alchemist_servant.json` |
| craftType | `magic` | `convert_piglin_to_alchemist_servant.json` |
| activation_item | `irons_spellbooks:nature_rune` | `convert_piglin_to_alchemist_servant.json` |
| soulCost | `5` | `convert_piglin_to_alchemist_servant.json` |
| duration | `30` | `convert_piglin_to_alchemist_servant.json` |
| research | `None` | `convert_piglin_to_alchemist_servant.json` |
| ingredients | `irons_spellbooks:plagued_chestplate, irons_spellbooks:legendary_ink, irons_spellbooks:druidic_spell_book, irons_spellbooks:arcane_essence, minecraft:poisonous_potato, goety:refuse_bottle, irons_spellbooks:alchemist_cauldron, goety:witch_robe` | `convert_piglin_to_alchemist_servant.json` |
| entity_to_convert | `{'tag': 'goety:piglins', 'display_name': 'entity.minecraft.piglin'}` | `convert_piglin_to_alchemist_servant.json` |
| entity_to_convert_tag | `N/A` | `convert_piglin_to_alchemist_servant.json` |
| result | `goety:jei_dummy/none` | `convert_piglin_to_alchemist_servant.json` |

## 5. Grafos técnicos e consumidores

- **IDs:** recipe `goetyiron:convert_piglin_to_alchemist_servant`; outcome `goety:jei_dummy/none`.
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
