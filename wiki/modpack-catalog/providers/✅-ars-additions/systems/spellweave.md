# Spellweave — `ars_additions:spellweave`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classes: `...mixin.spellweave.EnchantmentMixin`, `...mixin.spellweave.AlterationTableMixin`, `...mixin.spellweave.PerkRegistryMixin`
- Suporte: `DataComponentRegistry.ARMOR_PERKS`, `AddonDataComponentRegistry.OVERRIDE_PERKS`, `PerkSlot.PERK_SLOTS`, `ArmorPerkHolder.setTier`, tag `spellweave_incompatible`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_additions:spellweave` é um enchantment de datapack que serve de ponte para o sistema de perks de armor do Ars Nouveau. Não é um item nem um perk autônomo. Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §7; dumps `javap-com.github.jarva.arsadditions.mixin.spellweave.EnchantmentMixin.txt`, `...AlterationTableMixin.txt`, `...PerkRegistryMixin.txt`; JSON `data/ars_additions/enchantment/spellweave.json` e `recipe/apparatus/spellweave_1/2/3.json`.

## 2. Ativação, causalidade e condições

- `EnchantmentMixin` acrescenta guarda `isSupportedItem`: rejeita armor que já carrega `ARMOR_PERKS` nativo e itens na tag `spellweave_incompatible`.
- `AlterationTableMixin.useItemOn`: verifica que o item é armor; recusa sobrescrever `ARMOR_PERKS` nativo a menos que `OVERRIDE_PERKS` já esteja marcado pelo addon (offsets 48-76); lê o nível de Spellweave e o limita ao range de `PerkSlot.PERK_SLOTS` (offsets 76-102).
- Se o item se torna incompatível no caminho da Alteration Table, o mixin **remove** Spellweave em vez de deixar um override inválido.
- `PerkRegistryMixin` fornece o layout de override a partir dos `PerkSlot` registrados, não da lista normal do item.

## 3. Efeitos primários e secundários

Efeito observável: armor sem perk data nativo passa a portar `ARMOR_PERKS` com tier derivado do nível de Spellweave, marcado por `OVERRIDE_PERKS=true`. Não há mana, Source, XP, dano, teleporte ou alteração de inventário própria. A aceitação em jogo da alteração e a aplicação efetiva dos perks pelo Ars Nouveau não são afirmadas além do bytecode lido.

## 4. Parâmetros e fórmulas exatas

- Enchantment JSON: `weight: 30`, `max_level: 3`, `anvil_cost: 2`, `slots: ["armor"]`, `supported_items: "#minecraft:enchantable/armor"`, `min_cost base 3 / per_level_above_first 1`, `max_cost base 4 / per_level_above_first 2`.
- `OVERRIDE_PERKS = true` gravado com `iconst_1` (offsets 203-213).
- Tier: `ArmorPerkHolder.setTier(level - 1)` — `Integer.intValue(); iconst_1; isub` (offsets 214-232): nível 1 → tier 0, nível 3 → tier 2.
- Nível de Spellweave limitado ao range de `PerkSlot.PERK_SLOTS` antes de instalar o override.
- Aquisição (`recipe/apparatus/spellweave_1.json`): **10.000 Source** — Blank Thread, Magebloom Fiber ×4, Source Gem Block, Diamond Block, Lapis Block ×2.
- Aquisição (`spellweave_2.json`): **20.000 Source** — item com tag Blaze Rod ×2, Diamond Block ×2, Lapis Block, Source Gem Block.
- Aquisição (`spellweave_3.json`): **30.000 Source** — item com tag Ender Pearl ×2, Chorus Fruit, Wilden Tribute, Diamond Block ×3, Lapis Block.
- N/A para AOE, duração e XP de spell.

## 5. Grafo técnico e consumidores

`EnchantmentMixin.isSupportedItem` → Alteration Table → `AlterationTableMixin useItemOn` (armor + guarda nativa + nível clampado + `OVERRIDE_PERKS=true` + `ARMOR_PERKS.setTier(level-1)`) → `PerkRegistryMixin` (layout via `PerkSlot`). A cadeia para no `ARMOR_PERKS`/`PerkSlot` do Ars Nouveau; a aplicação final dos perks pertence ao provedor e não foi perseguida. Aquisição via Enchanting Apparatus fica na fronteira do provedor.

## 6. Autoria, estado e persistência

Owner é o portador do armor; o estado vive em data components do próprio `ItemStack` (`OVERRIDE_PERKS`, `ARMOR_PERKS`) e no nível do enchantment. Não há ledger paralelo, cooldown, contador próprio nem SavedData. A marca de override é o sinal que autoriza o addon a sobrescrever `ARMOR_PERKS` sem violar a guarda de perk data nativo. Nenhum hook de terceiros é homologado.

## 7. Interoperabilidade e design de perks

Pontos observáveis: presença/nível do enchantment, `OVERRIDE_PERKS`, `ARMOR_PERKS` com tier `level-1`, a tag de incompatibilidade e os três custos de aquisição. Um perk não deve reinterpretar níveis de Spellweave como RPG perk points, nem duplicar Threads/modificadores, nem aplicar duas vezes o mesmo stat/efeito. Integração deve preservar a autoridade do `ARMOR_PERKS` do provedor. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: JSON do enchantment (30/3/2/armor/#minecraft:enchantable/armor); `EnchantmentMixin` com as duas guardas; `AlterationTableMixin` com a recusa de overwrite nativo, `PerkSlot` range, `OVERRIDE_PERKS=true` e `setTier(level-1)`; três recipes com 10k/20k/30k Source lidas do ZIP com SHA-1 `ce2440b6`. Não verificados: aplicação em jogo dos perks resultantes, config efetiva e QA físico. `provider_universe_closed=false`; o recorte observado `systems/` fecha em 11/11 neste lote, sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §7, `javap -p -s -c -constants` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only dos JSONs. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `spellweave` como enchantment e ponte de perks no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §7; dumps `spellweave/*` |
| Comportamento | Guarda de item; `OVERRIDE_PERKS=true`; `ARMOR_PERKS` com tier `level-1`. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §7 |
| Parâmetros e escala | weight 30, nível máx 3, anvil 2, slots armor; 10k/20k/30k Source. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §7 |
| Alvo, área, duração | Armor elegível; N/A para AOE e duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Custo de aquisição 10k/20k/30k; sem XP ou custo de uso. | Esta ficha, seção 4 |
| Integração e autoridade | `ARMOR_PERKS`/`PerkSlot` do provedor; sem hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; aplicação e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §1, §7 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
