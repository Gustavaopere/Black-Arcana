# Locate Structure recipe system — `ars_additions:locate_structure`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / 15/15 RECEITAS GENERATED / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO E PERFORMANCE NÃO TESTADOS`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classes: `...common.recipe.LocateStructureRecipe` (+ `Serializer`), `...common.ritual.RitualLocateStructure`, `...server.util.LocateUtil`/`AsyncLocator`, `...setup.config.ServerConfig`, `...common.util.codec.ResourceOrTag`
- Suporte: `ResourceOrTag.STRUCTURE_CODEC`, `Wayfinder` (`wayfinder_data`, `LODESTONE_TRACKER`), `MinecraftServer.submit`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_additions:locate_structure` é um tipo de recipe que define quais augmentos podem acionar o ritual de localização do provedor. Não é crafting comum: `Recipe.matches/assemble` do vanilla retornam deliberadamente `false`/vazio, e `RitualLocateStructure` consulta o registry do provedor e chama o matcher dedicado de itens da recipe. Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §8; dumps `javap-com.github.jarva.arsadditions.common.recipe.LocateStructureRecipe.txt`, `...$Serializer.txt`, `javap-com.github.jarva.arsadditions.common.ritual.RitualLocateStructure.txt`, `javap-com.github.jarva.arsadditions.server.util.AsyncLocator.txt`, `javap-com.github.jarva.arsadditions.setup.config.ServerConfig.txt`.

## 2. Ativação, causalidade e condições

- `RitualLocateStructure` recusa iniciar sem exatamente uma recipe correspondente aos augmentos consumidos.
- No start, chama `LocateUtil.locateCenter` com o holder/raio/skip-known da recipe resolvida; a busca é assíncrona via `AsyncLocator.locate(...).then(...)`, com conclusão posta de volta na thread do servidor por `MinecraftServer.submit`.
- Em sucesso, emite um Wayfinder; em falha, devolve augmentos e tablet como item entities e encerra o ritual.
- O executor é configurável (`ServerConfig.locating_threads`), com default 1.

## 3. Efeitos primários e secundários

Efeito observável: criação de um Wayfinder contendo o `GlobalPos` do centro da estrutura encontrada e, quando disponível, a chave da estrutura. Não há teleporte, force-load, dano, mana/XP próprios nem alteração de mundo além dos itens do ritual. A resolução real de estruturas em mundo representativo permanece superfície de QA de performance, não reivindicada aqui.

## 4. Parâmetros e fórmulas exatas

- Inventário: **15/15** recipes em `data/ars_additions/recipe/locate_structure/*.json` (o 16º arquivo sob `/recipe/` é `ritual/ritual_locate_structure.json`, não uma recipe de localização):
  1. Pillager Outpost — Emerald; 2. End City — Purpur Block; 3. Jungle Temple — Mossy Cobblestone; 4. Wilden Den — Ars Source Gem; 5. Ocean Monument — tag `#minecraft:fishes`; 6. Nether Fortress — Nether Brick; 7. Ancient City — Deepslate Bricks; 8. Igloo — Ice; 9. Bastion — Polished Blackstone Bricks; 10. Desert Temple — Sandstone; 11. Trail Ruins — tag `#minecraft:terracotta`; 12. Arcane Library — Ars Apprentice Spell Book; 13. Stronghold — Ender Eye ×12; 14. Trial Chamber — Ominous Bottle; 15. Woodland Mansion — Brown Mushroom + Red Mushroom.
- **Correção de atribuição:** os defaults vêm de `LocateStructureRecipe$Serializer.CODEC` (`lambda$static$0`), não de `ExplorationScrollData`: `radius` = `optionalFieldOf("radius", 50)` (`bipush 50`, offsets 47-53) ⇒ **50 chunks**; `skip_known_structures` = `optionalFieldOf("skip_known_structures", true)` (`iconst_1`, offsets 54-60) ⇒ **true**.
- `structure` aceita chave ou tag (`ResourceOrTag.STRUCTURE_CODEC`); receitas podem ser sobrepostas por datapack.
- Pool assíncrono: `ServerConfig.lambda$new$11` (`locator.threads`): default **1**, mínimo 1, máximo **2147483647**, `worldRestart` (offsets 296-324).
- N/A para duração de spell, custo de mana e XP.

## 5. Grafo técnico e consumidores

`RitualLocateStructure` → registry de `LocateStructureRecipe` → matcher de augmentos → `LocateUtil.locateCenter` → `AsyncLocator.locate(...).then(...)` → `MinecraftServer.submit` → Wayfinder (`wayfinder_data` + `LODESTONE_TRACKER`). A cadeia para no Wayfinder e na capacidade de localização do provedor; o custo real de `findNearestMapStructure` em mundo é fronteira de QA, não perseguida além do necessário.

## 6. Autoria, estado e persistência

Owner é o jogador que executa o ritual; o resultado é transportado no Wayfinder (`GlobalPos` + chave opcional), não em ledger paralelo. Não há cooldown próprio, contador independente, mudança de dimensão implícita nem hook homologado. A lista de 15 receitas é o conjunto embutido do JAR SHA-exato; datapacks podem acrescentar outras, sem alterar este denominador observado.

## 7. Interoperabilidade e design de perks

Pontos observáveis: 15 receitas, atributos `radius`/`skip_known_structures` com defaults do `Serializer.CODEC`, o executor com default 1 e o Wayfinder. Um perk não deve espelhar este locator numa segunda pipeline de busca, nem tratar a posição encontrada como permissão de teleporte/chunk-load/world-effect. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: 15 recipes no ZIP; `Serializer.CODEC` com `radius=50` e `skip_known_structures=true` (corrigindo a atribuição anterior a `ExplorationScrollData`); `LocateUtil.locateCenter` → `AsyncLocator.locate(...).then(...)` com `MinecraftServer.submit`; `ServerConfig.locating_threads` default 1/máx 2147483647; emissão de Wayfinder e devolução em falha. Não verificados: custo real de localização em mundo, config efetiva e QA físico/performance. `provider_universe_closed=false`; o recorte observado `systems/` fecha em 11/11 neste lote, sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §8, `javap -p -s -c -constants` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only dos JSONs. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO E PERFORMANCE NÃO TESTADOS.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:locate_structure` + 15 recipes no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §8; dumps `LocateStructureRecipe*` |
| Comportamento | Rituais com matcher dedicado; locate assíncrono; Wayfinder/devolução. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §8 |
| Parâmetros e escala | Defaults do `Serializer.CODEC`: 50 chunks / skip true; threads 1..Int max. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §8 |
| Alvo, área, duração | Estrutura por chave/tag; raio 50; N/A para duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Augmentos consumidos; sem mana/XP próprios. | Esta ficha, seção 4 |
| Integração e autoridade | Wayfinder e locate do provedor; sem hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; custo em mundo e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §1, §8 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
