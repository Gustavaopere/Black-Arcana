# XP Jar — `ars_additions:xp_jar`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classe: `com.github.jarva.arsadditions.common.item.XPJar` (extends Ars Nouveau `VoidJar`)
- Suporte: `AddonDataComponentRegistry.XP_JAR_REMAINDER`, `Player.giveExperiencePoints`, `VoidJar.use`/`preConsume`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`XPJar` é uma identidade própria que estende `VoidJar` do Ars Nouveau; o construtor só chama `VoidJar."<init>":()V` (offsets 0-4), sem propriedades adicionais declaradas. Registro: `ars_additions:xp_jar`. O componente `XP_JAR_REMAINDER` carrega o carry de 1 bit. Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §2; dump `javap-com.github.jarva.arsadditions.common.item.XPJar.txt`; JSON `recipe/apparatus/xp_jar.json`.

## 2. Ativação, causalidade e condições

O comportamento ocorre quando `VoidJar.use` processa itens para consumo/void: a pai invoca `preConsume(player, stack, stack, count)` (offsets 48-51 do dump de `VoidJar`). `XPJar` **substitui** esse método: não acrescenta mana; converte o `count` em XP vanilla. Não há tick, cooldown, condição de dimensionalidade nem verificação de permissão na classe do provider. A aceitação efetiva do `giveExperiencePoints` em execução não é afirmada.

## 3. Efeitos primários e secundários

Efeito observável: concessão de **XP vanilla** ao jogador via `Player.giveExperiencePoints(total / 2)`. Não é Source, mana, Mastery, XP de RPG Skill Tree nem progressão Black Arcana. O componente `XP_JAR_REMAINDER` retém o bit ímpar (`total % 2`) para a próxima rodada. Não há summon, dano, dano a bloco, teleporte ou alteração de inventário além do próprio stack.

## 4. Parâmetros e fórmulas exatas

- `remainder = XP_JAR_REMAINDER.getOrDefault(stack, 0)` (offsets 0-17).
- `total = amount` (parâmetro `int` da pai, `iload 4`) `+ remainder` (offsets 19-24).
- `XP = total / 2` com `idiv` (divisão inteira, truncamento para baixo) em `giveExperiencePoints` (offsets 26-33).
- Novo `XP_JAR_REMAINDER = total % 2` (`irem`, 0 ou 1) gravado no mesmo stack (offsets 34-48).
- A pai `VoidJar.preConsume` usaria `ManaCap.addMana(5.0d * count)`; `XPJar` sobrescreve o método — sem ganho de mana documentado no override.
- Aquisição (`recipe/apparatus/xp_jar.json`): reagent `minecraft:glass_bottle`; pedestais `ars_nouveau:allow_scroll`, `minecraft:furnace`, `minecraft:cobblestone`, tag `minecraft:coals`, `minecraft:lapis_lazuli`; `sourceCost: 0`; resultado ×1. `recipe/clear_xp_jar.json`: shapeless do próprio item → próprio item ×1.
- N/A para AOE, duração, tier, custo Source no uso e aprendizagem de spell.

## 5. Grafo técnico e consumidores

`VoidJar.use` → `preConsume(player, stack, stack, count)` → `XPJar.preConsume` → leitura/escrita de `XP_JAR_REMAINDER` + `Player.giveExperiencePoints`. Consumidor final é o sistema de experiência vanilla do jogador. A cadeia para no `giveExperiencePoints` e no componente; o destino da XP em progressão externa não é assumido. `VoidJar` não é objeto catalogável separado neste provider (é classe-pai de outro mod, usada apenas para fixar a semântica do argumento).

## 6. Autoria, estado e persistência

Owner é o portador do item. Estado: inteiro no componente `XP_JAR_REMAINDER` (persistência/sincronização gerenciada pelo sistema de data components vanilla). Não há ledger Black Arcana, cooldown, contador próprio ou SavedData. Não há mudança de dimensão relevante. Nenhum hook de terceiros é homologado.

## 7. Interoperabilidade e design de perks

Pontos observáveis: presença do item, valor do `XP_JAR_REMAINDER` (0/1), quantidade de XP vanilla entregue e as receitas. Um perk não deve converter XP vanilla em Mastery/skill XP automaticamente, não deve executar um segundo assentamento de consumo de item e não deve inferir progressão RPG a partir da concessão de XP. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: construtor delegando a `VoidJar`; `getOrDefault(..., iconst_0)`; soma `iload 4 + remainder`; `idiv` por 2 no `giveExperiencePoints`; `irem` gravando o remainder; e o `preConsume(player, stack, stack, count)` da pai (com seu `addMana(5.0d * count)` substituído). Receitas lidas do ZIP com SHA-1 `ce2440b6`. Não verificados: aceitação em jogo do `giveExperiencePoints`, valor efetivo de `count` em execução, config efetiva e QA físico. `provider_universe_closed=false`; demais objetos `systems/` seguem fora deste lote.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §2, `javap -p -s -c` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only dos JSONs. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:xp_jar`, `XPJar extends VoidJar`, `XP_JAR_REMAINDER` no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §2; dump `XPJar` |
| Comportamento | `preConsume` substitui a pai: XP vanilla em vez de mana, com carry. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §2 |
| Parâmetros e escala | `total = amount + remainder`; `XP = total / 2`; `remainder = total % 2`. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §2 |
| Alvo, área, duração | Jogador que consome o jar; N/A para AOE, duração e tier. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | N/A: sem Source, XP de spell ou Mastery; receitas `sourceCost: 0` e shapeless. | Esta ficha, seção 4 |
| Integração e autoridade | Componente no stack; consumidor é XP vanilla; sem ledger paralelo nem hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime, aceitação de XP e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md) §1, §2 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
