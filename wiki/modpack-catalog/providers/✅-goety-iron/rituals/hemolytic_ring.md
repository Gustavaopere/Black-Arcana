# Goety Iron 3.1 — `hemolytic_ring`

Estado: **✅ ESTRUTURA ESTÁTICA DOCUMENTADA (nível 2 delimitado) / `COUNTED_EXACT` / ⚠️ NÃO CERTIFICADO COMPLETE_PERK_READY**. Contrato de ritual comprovado no JAR hash-matched; efeitos runtime, settlement e QA permanecem **NÃO VERIFICADO**.

## 1. Identidade e proveniência

- **Mod/provider:** Goety Iron (`goetyiron`).
- **Objeto:** ritual não-Focus `hemolytic_ring` (`data/goetyiron/recipe/hemolytic_ring.json`).
- **Resource path literal:** `data/goetyiron/recipe/hemolytic_ring.json`
- **Resultado semântico do ritual:** `goetyiron:hemolytic_ring`
- **Ordinal não-Focus:** 10/12
- **+0 novas identidades semânticas** (dedupe fechado pelo inventário exato).
- **Tipo:** ritual Goety `goety:ritual`
- **Recipe type do pacote:** `goety:ritual`
- **Campo `ritual_type`:** `goety:craft` (`ritual_type=goety:craft`) — outcome `goetyiron:hemolytic_ring`.
- **Proveniência:** Artefato: `GoetyIron-1.21.1-NeoForge-3.1.jar` (SHA-1 `c8529867e798661ed01fb2948abda23735888fc6`, CurseForge project/file 1367643/8662179, modid `goetyiron` v3.1, NeoForge 1.21.1, licença publicada divergente MIT vs All Rights Reserved; postura clean-room mais restritiva).
- **Fonte de verdade (estática):** `data/goetyiron/recipe/hemolytic_ring.json` + `RITUAL-CARDS-3.1.md` / `RITUAL-INVENTORY-EXACT-3.1.md`.

## 2. Ativação, condições e causalidade

- **Ativação:** ritual Goety executado com `activation_item=irons_spellbooks:wicked_bone_ring`.
- **Craft type:** `necroturgy`. **Research:** `None`.
- **entity_to_convert:** `N/A`; **entity_to_convert_tag:** `N/A`.
- **Condições:** ingredientes/activation item presentes; requisitos de estrutura/altar do Goety: **NÃO VERIFICADO**.
- **Causalidade runtime (o que acontece ao converter/summon):** **NÃO VERIFICADO** além do outcome declarado.

## 3. Efeitos primários e secundários

- **Primário (declarado):** outcome de ritual `goetyiron:hemolytic_ring` (craft/convert conforme `ritual_type=goety:craft`).
- **Secundários/runtime:** **NÃO VERIFICADO**.

## 4. Parâmetros e fórmulas

Campos de runtime (dano, efeitos aplicados, targeting fino, settlement real) **NÃO VERIFICADOS individualmente** por esta ficha; apenas o contrato de ritual estático foi extraído.

| Parâmetro | Valor | Fonte |
|---|---:|---|
| ritual_type | `goety:craft` | `hemolytic_ring.json` |
| craftType | `necroturgy` | `hemolytic_ring.json` |
| activation_item | `irons_spellbooks:wicked_bone_ring` | `hemolytic_ring.json` |
| soulCost | `4` | `hemolytic_ring.json` |
| duration | `4` | `hemolytic_ring.json` |
| research | `None` | `hemolytic_ring.json` |
| ingredients | `irons_spellbooks:blood_vial, irons_spellbooks:blood_vial, irons_spellbooks:blood_vial, irons_spellbooks:blood_vial` | `hemolytic_ring.json` |
| entity_to_convert | `N/A` | `hemolytic_ring.json` |
| entity_to_convert_tag | `N/A` | `hemolytic_ring.json` |
| result | `goetyiron:hemolytic_ring` | `hemolytic_ring.json` |

## 5. Grafos técnicos e consumidores

- **IDs:** recipe `goetyiron:hemolytic_ring`; outcome `goetyiron:hemolytic_ring`.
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
