# Advanced Dominion Wand — `ars_additions:advanced_dominion_wand`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classes: `com.github.jarva.arsadditions.common.item.AdvancedDominionWand`, `...common.item.data.AdvancedDominionData` (`LinkOrder`/`LinkCount`), `...setup.networking.PacketMultiTargetConnection`, `...client.util.MultiTargetUtil`, `...setup.networking.PacketUpdateAdvancedDominionWand`
- Suporte: Ars Nouveau `IWandable.onFinishedConnectionFirst/onFinishedConnectionLast`, `BlockUtil.destroyRespectsClaim`, `Attributes.BLOCK_INTERACTION_RANGE`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_additions:advanced_dominion_wand` é uma variação do Dominion Wand do Ars Nouveau com conexão multi-alvo. `AdvancedDominionData` guarda origem (posição de bloco ou id de entidade), dimensão, ordem de link (`LinkOrder`) e quantidade (`LinkCount`), preservando qual ponta é considerada primeira/segunda nos callbacks do provedor. É uma identidade única; `MultiTargetUtil` e os packets são descoberta/validação, não objetos independentes. Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §2; dumps `javap-com.github.jarva.arsadditions.setup.networking.PacketMultiTargetConnection.txt`, `...AdvancedDominionData.txt`, `...MultiTargetUtil.txt`; JSON `recipe/apparatus/advanced_dominion_wand.json`.

## 2. Ativação, causalidade e condições

A UI pode descobrir/previewar candidatos no cliente (`MultiTargetUtil`), mas `PacketMultiTargetConnection` **revalida tudo no servidor** antes de invocar callbacks. Guardas fail-closed lidas no bytecode:

- total de candidatos `<= 1000`: `iload 4; sipush 1000; if_icmple 61; return` (offsets 52-60);
- item na mão indicada pelo packet deve ser `instanceof AdvancedDominionWand` (offsets 73-82);
- `AdvancedDominionData.fromItemStack(stack).level(): Optional` → `server.getLevel(key)` deve existir (offsets 90-121);
- cada candidato de bloco: `player.distanceToSqr(pos + 0.5d) <= 16384.0d` (offsets 250-260), `BlockUtil.destroyRespectsClaim(player, pos)` (offsets 265-273) e `BlockEntity instanceof IWandable` (offsets 284-304);
- cada candidato de entidade: `distanceToSqr(entity) <= 16384.0d` (offsets 428-435), `destroyRespectsClaim(...)` (offsets 441-451) e `IWandable` (offsets 457-478);
- `performConnection` só então dispara `IWandable.onFinishedConnectionFirst` / `onFinishedConnectionLast` conforme `LinkOrder` (offsets 47-109).

Qualquer guarda falha encerra sem conexão e emite `multi_link_failed`, `multi_link_not_wandable` ou `multi_link_no_targets`; sucesso emite `multi_link_success`.

## 3. Efeitos primários e secundários

Efeito observável: conexões persistentes entre o Wand e alvos `IWandable` aprovados pelo servidor, com ordem preservada. Não há mana, Source, XP, dano, teleporte, alteração de inventário nem cooldown declarado nesta classe. A aceitação efetiva dos callbacks em jogo não é afirmada. O cliente é apenas origem da intenção; não é autoridade.

## 4. Parâmetros e fórmulas exatas

- Limite global: **1000 candidatos** (`sipush 1000`, `if_icmple`).
- Raio por candidato: `distanceToSqr <= 16384.0d` ⇒ **128 blocos** (√16384 = 128), para bloco e entidade.
- Origem: `ResourceKey` de dimensão resolvida por `MinecraftServer.getLevel`; ausência ⇒ aborta.
- Claims: `BlockUtil.destroyRespectsClaim(LivingEntity, BlockPos)` deve passar em ambos os lados do par.
- Aquisição (`recipe/apparatus/advanced_dominion_wand.json`): reagent `ars_nouveau:dominion_wand`; pedestais `minecraft:amethyst_block` + 2× `minecraft:gold_ingot`; `sourceCost: 0`; resultado ×1. `recipe/clear_advanced_dominion_wand.json`: shapeless do próprio item.
- N/A para AOE, duração, tier, custo Source no uso e aprendizagem de spell.

## 5. Grafo técnico e consumidores

`MultiTargetUtil` (cliente) → `PacketMultiTargetConnection` (servidor: 1000 / item / dimensão / 128 blocos / claim / IWandable) → `AdvancedDominionData` (origem + ordem) → `performConnection` → `IWandable.onFinishedConnectionFirst/onFinishedConnectionLast`. A cadeia para nos callbacks do provedor; o efeito final de cada `IWandable` pertence ao alvo e não foi perseguido. `PacketUpdateAdvancedDominionWand` sincroniza o estado da Nova; não é objeto catalogável separado.

## 6. Autoria, estado e persistência

Owner é o portador do Wand; o estado vive em `AdvancedDominionData` no `ItemStack` (origem, dimensão, `LinkOrder`, `LinkCount`) e é trazido na mão pelo packet. Não há ledger paralelo, cooldown próprio, SavedData, mudança de dimensão autorizada sem `getLevel` nem hook homologado. A ordem de link é preservada como intenção do jogador, mas validada no servidor antes de surtir efeito.

## 7. Interoperabilidade e design de perks

Pontos observáveis: presença do item, binding, `LinkOrder`/`LinkCount`, os limites 1000/128 e o fato de a autoridade ser o packet servidor-side. Um perk não deve usar a lista de candidatos do cliente como autoridade, nem bypass de `destroyRespectsClaim`, nem duplicar callbacks de conexão, nem converter linkagem do provedor em spell cast/proc. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: `sipush 1000`, `instanceof AdvancedDominionWand`, `getLevel` da dimensão de origem, `16384.0d` em bloco e entidade, `destroyRespectsClaim` em ambos, `IWandable` no `BlockEntity`/entidade e os callbacks por `LinkOrder`. Receita e shapeless lidas do ZIP com SHA-1 `ce2440b6`. Não verificados: aceitação em jogo dos callbacks, config efetiva, conteúdo de `MultiTargetUtil` além do necessário ao contrato e QA físico. `provider_universe_closed=false`; o recorte observado `systems/` fecha em 11/11 neste lote, sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §2, `javap -p -s -c -constants` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e leitura read-only dos JSONs. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `advanced_dominion_wand`, `AdvancedDominionData` e packets no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §2; dump `PacketMultiTargetConnection` |
| Comportamento | Revalidação servidor-side; callbacks `IWandable` só após guardas. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §2 |
| Parâmetros e escala | 1000 candidatos; 128 blocos (`16384.0d`); claim; dimensão existente. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §2 |
| Alvo, área, duração | Alvos `IWandable`; raio 128 blocos; N/A para AOE e duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | `sourceCost: 0` na aquisição; sem custo de uso, XP ou Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Packet é autoridade; cliente só intenção; sem hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §1, §2 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
