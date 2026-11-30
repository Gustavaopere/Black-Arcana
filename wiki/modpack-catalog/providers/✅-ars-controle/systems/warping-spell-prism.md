# Warping Spell Prism — `ars_controle:warping_spell_prism`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Controle** (`ars_controle`)
- Versão: `1.21.1-1.6.16` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_controle-1.21.1-1.6.16.jar`, 313828 bytes, SHA-1 `795567371450debec83fe634fd0114c295f7da5a`, SHA-256 `595990B532B7E8CF23A5897C39EDCDD9ADD52F208BE9517FF7304E3B35361441`
- Classes: `dev.qther.ars_controle.block.WarpingSpellPrismBlock`, `...block.tile.WarpingSpellPrismTile`, `...config.ACServerConfig`, `...cc.WarpingSpellPrismPeripheral` (condicional), `...registry.ACRegistry$Attachments`
- Proveniência histórica preservada: `Vonr/Ars-Controle@ecbb83ba512bc9ca7a025556fb9c62dbd32b6430` (fonte 1.6.15; divergência de versão resolvida, prova atual é bytecode 1.6.16)
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_controle:warping_spell_prism` é um bloco com BlockEntityType registrado (`ACRegistry$Tiles`) e attachment de alvo `block_target` (`GlobalPos`) ou `entity_target` (UUID), declarados em `ACRegistry$Attachments` com codecs `GlobalPos.CODEC`/`UUIDUtil.CODEC`. Identidade única; o periférico CC e a config são superfícies de descoberta, não objetos independentes. Evidência: [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §3; `ACNames` literal `warping_spell_prism`.

## 2. Ativação, causalidade e condições

`WarpingSpellPrismTile.onLastConnection(GlobalPos, Direction, LivingEntity, Player)` `(Lnet/minecraft/core/GlobalPos;Lnet/minecraft/core/Direction;Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/player/Player;)L...IWandable$Result;` aplica guarda fail-closed para vínculo a outro jogador: `Player.isCreative()` @75 **ou** config `allow_linking_other_players=true` @84; `UUID.equals(plugin.getUUID(), target.getUUID())` @108–116; falha emite `ars_controle.target.set.fail.other_player`. Vínculo a si mesmo segue disponível. Default da config é `false` (@155 de `ACServerConfig`, §4). `WarpingSpellPrismBlock` reage a `EntityProjectileSpell` via `onHit`; a surface CC só registra se `ModList.isLoaded("computercraft")` (`ArsControle.onRegisterCapabilities` @21–33).

## 3. Efeitos primários e secundários

Efeito observável: redirecionamento do **mesmo** projétil Ars ao alvo, preservando o resolver (`changeSpellLevel` copia `resolver`, `prismRedirect`, `age`, `pierceLeft`, `numSensitive`, `deltaMovement`, @16–66; remove o original com `CHANGED_DIMENSION` @74–78). O destino recebe um projétil de substituição na dimensão alvo — não é um novo cast. Divergência material confirmada: ramo de **entidade** resolve efeito (`onResolveEffect` @551) e remove com `DISCARDED` @556–559, retornando @562 **antes** do bloco de cobrança; ramo de **bloco** chega a `getSourceRequired` @609 e `takeSourceMultipleWithParticles` @619–626. A aceitação em jogo não é afirmada. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §3.

## 4. Parâmetros e fórmulas exatas

- `getSourceRequired(HitResult)` `(Lnet/minecraft/world/phys/HitResult;)I`: `null` → 0 @0–5; `D2` por `distanceToSqr` em `BlockHitResult` @18–42 e `EntityHitResult` @74–102; `Cdim = 2000` entre dimensões, senão 0 @43–71/@103–129; `M=1024`, `M2=M*M` (`imul` @155), `P=0.03125` @158–170.
- Se `D2 > M2`: `max(0, (int)min(maxCost|2147483647, Cdim + sqrt(D2−M2)·P))` @180–235. Se `D2 <= M2`: `max(0, Cdim)` @236–242. **Não** é `distância − 1024`.
- Defaults declarados: `max_cost=-1` (`iconst_m1`, convertido em teto MAX_INT no uso), `cost_min_distance=1024`, `cost_per_block=0.03125`, `dimension_cost=2000`, `load_time=600`, `allow_linking_other_players=false` (§2.2).
- Ticket de chunks: `load_time>0` → `TicketType.create("warping_spell_prism", …, load_time)` @233–246 + `addRegionTicket(..., 3, ...)` @249–255; `load_time<=0` e destino não carregado → descarta (`isLoaded` @265).
- Aquisição (`recipe/warping_spell_prism.json`): apparatus, reagente `ars_nouveau:spell_prism`, 4× `c:ender_pearls`, 4× `popped_chorus_fruit`, `sourceCost: 0`. Custo de aquisição ≠ custo de uso.
- N/A para AOE/duração próprias; o custo Source é de uso (ramo bloco).

## 5. Grafo técnico e consumidores

Ars Nouveau (`IWandable`, `EntityProjectileSpell`, `SpellResolver`, `SourceUtil`) → `WarpingSpellPrismTile` (alvo/Source) → `WarpingSpellPrismBlock.onHit` (rota + ticket) → `changeSpellLevel` → projeto de substituição → resolver original. A cadeia para no resolver/host; o efeito final pertence ao Ars. `ACPeripherals` regenera a surface CC condicionalmente; `WarpingSpellPrismPeripheral.target()`/`sourceNeeded()` apenas inspecionam. Não há consumidor Black Arcana na main. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §3.

## 6. Autoria, estado e persistência

Owner é o jogador que vincula (`LivingEntity`/`Player` no callback). Estado: `GlobalPos`/UUID em attachments com codecs; `loadAdditional`/`saveAdditional` persistem NBT (dumps `WarpingSpellPrismTile`). Um attachment por vez; setar um remove o outro. Sem ledger paralelo, cooldown próprio, SavedData ou hook homologado. `mutating_hook=NOT_VERIFIED`; `runtime_dispatch=NOT_VERIFIED`.

## 7. Interoperabilidade e design de perks

Pontos observáveis: item/bloco, attachments de alvo, guarda de other-player, fórmula de Source, divergência de custo por ramo, ticket `warping_spell_prism`, presença condicional de CC. Um perk não deve: replayar o spell no destino, duplicar cooldown/Mastery/Arcane Danger/settlement de mana, herdar o force-load do provider, tratar attachment como autorização de alvo Black Arcana nem confundir custo de aquisição `0` com custo de uso. `mutation=NO_MUTATION` (fail-closed).

## 8. Validação e pendências

Segunda leitura confirmou no bytecode `1.6.16`: guarda @67–116, fórmula `sqrt(D2−M²)` @189–242, ramo entidade `return` @562 antes da cobrança, `takeSourceMultipleWithParticles(...,19,...)` @619–626, `changeSpellLevel` @631–682, ticket @233–255 e `isLoaded` @265. Receita lida do ZIP com SHA-1 `7955673`. Não verificados: liquidação real de Source em jogo (ambos os ramos), persistência pós-restart/chunk-unload, ordem de eventos com outros addons, config efetiva e CC na instância. `provider_universe_closed=false`; recorte `systems/` fecha 6/6 neste lote sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-30): [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2–§3, `javap -p -s -c -constants` no JAR SHA-1 `795567371450debec83fe634fd0114c295f7da5a` e JSONs lidos do ZIP. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `warping_spell_prism`, tile e attachments no JAR SHA-exato. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §3 |
| Comportamento | `onHit` redireciona mesmo resolver; divergência entidade/bloco na cobrança. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §3 |
| Parâmetros e escala | `sqrt(D2−1024²)·0.03125 + Cdim`; `max_cost=-1`; ticket nível 3; `load_time=600`. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.2, §3 |
| Alvo, área, duração | `GlobalPos`/UUID; N/A para AOE/duração próprias. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | `sourceCost: 0` na aquisição; cobrança Source no ramo bloco; sem XP/Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Ars detém resolver/Source; guarda de other-player; sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime e QA pendentes. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §1, §3 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
