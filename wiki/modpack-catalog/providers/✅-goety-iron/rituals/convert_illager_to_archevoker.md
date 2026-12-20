# Goety Iron 3.1 - `convert_illager_to_archevoker`

Estado: **✅ ESTRUTURA ESTÁTICA DOCUMENTADA (nível 2 delimitado) / ⚠️ NÃO CERTIFICADO COMPLETE_PERK_READY**. Contrato de ritual comprovado no JAR hash-matched; efeitos runtime, settlement e QA permanecem **NÃO VERIFICADO**.

## 1. Identidade e proveniência

- **Mod/provider:** Goety Iron (`goetyiron`).
- **Objeto:** ritual não-Focus `convert_illager_to_archevoker` (`data/goetyiron/recipe/convert_illager_to_archevoker.json`).
- **Tipo:** ritual Goety `goety:ritual` (`ritual_type=goety:convert_complete_tamed`) — outcome `goety:jei_dummy/none`.
- **Proveniência:** Artefato: `GoetyIron-1.21.1-NeoForge-3.1.jar` (SHA-1 `c8529867e798661ed01fb2948abda23735888fc6`, CurseForge project/file 1367643/8662179, modid `goetyiron` v3.1, NeoForge 1.21.1, licença publicada divergente MIT vs All Rights Reserved; postura clean-room mais restritiva).
- **Fonte de verdade (estática):** `data/goetyiron/recipe/convert_illager_to_archevoker.json` + `RITUAL-CARDS-3.1.md` / `RITUAL-INVENTORY-EXACT-3.1.md`.

## 2. Ativação, condições e causalidade

- **Ativação:** ritual Goety executado com `activation_item=irons_spellbooks:evocation_rune`.
- **Craft type:** `magic`. **Research:** `None`.
- **entity_to_convert:** `{'tag': 'goety:evoker', 'display_name': 'entity.minecraft.evoker'}`; **entity_to_convert_tag:** `N/A`.
- **Condições:** ingredientes/activation item presentes; requisitos de estrutura/altar do Goety: **NÃO VERIFICADO**.
- **Causalidade runtime (o que acontece ao converter/summon):** **NÃO VERIFICADO** além do outcome declarado.

## 3. Efeitos primários e secundários

- **Primário (declarado):** outcome de ritual `goety:jei_dummy/none` (craft/convert conforme `ritual_type=goety:convert_complete_tamed`).
- **Secundários/runtime:** **NÃO VERIFICADO**.

## 4. Parâmetros e fórmulas

| Parâmetro | Valor | Fonte |
|---|---:|---|
| ritual_type | `goety:convert_complete_tamed` | `convert_illager_to_archevoker.json` |
| craftType | `magic` | `convert_illager_to_archevoker.json` |
| activation_item | `irons_spellbooks:evocation_rune` | `convert_illager_to_archevoker.json` |
| soulCost | `5` | `convert_illager_to_archevoker.json` |
| duration | `30` | `convert_illager_to_archevoker.json` |
| research | `None` | `convert_illager_to_archevoker.json` |
| ingredients | `irons_spellbooks:arcane_essence, irons_spellbooks:arcane_essence, irons_spellbooks:arcane_essence, irons_spellbooks:archevoker_helmet, irons_spellbooks:archevoker_chestplate, irons_spellbooks:evoker_spell_book, goety:magic_emerald, irons_spellbooks:legendary_ink` | `convert_illager_to_archevoker.json` |
| entity_to_convert | `{'tag': 'goety:evoker', 'display_name': 'entity.minecraft.evoker'}` | `convert_illager_to_archevoker.json` |
| entity_to_convert_tag | `N/A` | `convert_illager_to_archevoker.json` |
| result | `goety:jei_dummy/none` | `convert_illager_to_archevoker.json` |

## 5. Grafos técnicos e consumidores

- **IDs:** recipe `goetyiron:convert_illager_to_archevoker`; outcome `goety:jei_dummy/none`.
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

- **Validado:** JSON extraído do JAR hash-matched (`c8529867e798661ed01fb2948abda23735888fc6`).
- **Não verificado:** comportamento runtime, settlement, compat, QA Survival.
- **Próximo passo seguro:** bytecode da classe ritual/spell relacionada se necessário para certificação.
