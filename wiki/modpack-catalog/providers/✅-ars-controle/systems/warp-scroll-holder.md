# Warp Scroll Holder — `ars_controle:scroll_holder`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Controle** (`ars_controle`)
- Versão: `1.21.1-1.6.16` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_controle-1.21.1-1.6.16.jar`, 313828 bytes, SHA-1 `795567371450debec83fe634fd0114c295f7da5a`, SHA-256 `595990B532B7E8CF23A5897C39EDCDD9ADD52F208BE9517FF7304E3B35361441`
- Classes: `dev.qther.ars_controle.block.ScrollHolderBlock`, `...block.tile.ScrollHolderTile`, `...config.ACServerConfig`, `...cc.ScrollHolderPeripheral` (condicional), `...registry.ACRegistry$Attachments`
- Proveniência histórica preservada: `Vonr/Ars-Controle@ecbb83ba512bc9ca7a025556fb9c62dbd32b6430` (fonte 1.6.15; divergência resolvida, prova atual é bytecode 1.6.16)
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_controle:scroll_holder` é um bloco com BlockEntityType registrado (`ACRegistry$Tiles`, literal `scroll_holder` em `ACNames`). O holder expõe um slot único como `IItemHandler` (`ScrollHolderTile.getItemHandler`) e um periférico CC condicional. Identidade única; portal e Warp Scroll pertencem ao Ars Nouveau. Evidência: [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §4; `recipe/scroll_holder.json`.

## 2. Ativação, causalidade e condições

`ScrollHolderTile.update()` começa pela guarda `ServerConfig.ENABLE_WARP_PORTALS` @68: desligada, o holder não cria portal. `canHoldStack(ItemStack)` `(Lnet/minecraft/world/item/ItemStack;)Z` exige o componente `DataComponentRegistry.WARP_SCROLL` @1 e dado válido (`canPlaceItem` delega). A surface CC só existe se `computercraft` estiver carregado (`ArsControle.onRegisterCapabilities` @21–33). Nenhuma condição de consentimento/teleporte Black Arcana é criada aqui. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §4.

## 3. Efeitos primários e secundários

Efeito observável: montagem de uma moldura de blocos do provider que, contendo um Warp Scroll válido, transforma células internas vazias em `PortalBlock` do Ars Nouveau com estado `AXIS` (@1199–1212). `BlockPos.betweenClosed` @825/@1065 itera o interior; `PortalBlock` existentes @459/@635 são preservados; remover o scroll dispara limpeza no `update()`. Cada portal recebe dados de destino Warp Scroll originais, nome e orientação — sem formato paralelo de destino. A aceitação em jogo do portal não é afirmada. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §4.

## 4. Parâmetros e fórmulas exatas

- Limites de moldura: `bipush 22` @395 e pares `iconst_2`/`bipush 22` @600–641 — varredura limitada a 22 passos e dimensões aceitas entre 2 e 22 blocos nos trechos verificados.
- Custo: `ACServerConfig.SCROLL_HOLDER_SOURCE_COST` @1133, default `1000`, limite declarado `[0, 2147483647]` (`makeBounded` @203–218); `SourceUtil.takeSourceMultipleWithParticles` @1164 — uma tentativa de saque quando se forma interior novo; portais já existentes suprimem a cobrança naquela atualização. Tentativa ≠ efeito aceito.
- Aquisição (`recipe/scroll_holder.json`): `minecraft:crafting_shaped`, padrão `sss / s s / sss`, `s = ars_nouveau:sourcestone_slab`, resultado ×1; sem `sourceCost`.
- N/A para AOE, duração, tier e custo de uso no próprio bloco além da carga de formação.

## 5. Grafo técnico e consumidores

Ars Nouveau (`WARP_SCROLL`, `PortalBlock`, `PortalTile`, `ServerConfig.ENABLE_WARP_PORTALS`, `SourceUtil`) → `ScrollHolderTile.canHoldStack`/`update` (moldura + carga) → `PortalBlock` no mundo. `ItemHandler` é a interface de inventory; `ScrollHolderPeripheral.target()` apenas lê o destino. A cadeia para no PortalTile/host; o comportamento de teleporte pertence ao Ars. Sem consumidor Black Arcana na main. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §4.

## 6. Autoria, estado e persistência

Owner é quem insere o scroll via `IItemHandler`. Estado: item single-slot no BlockEntity (`loadAdditional`/`saveAdditional` em `ScrollHolderTile`); o destino permanece nos dados Warp Scroll do Ars. Sem ledger paralelo, cooldown próprio, SavedData ou hook homologado. `mutating_hook=NOT_VERIFIED`; `runtime_dispatch=NOT_VERIFIED`.

## 7. Interoperabilidade e design de perks

Pontos observáveis: bloco/slot, aceitação de `WARP_SCROLL`, guarda `ENABLE_WARP_PORTALS`, limites 2–22, carga Source de 1000, periférico CC condicional. Um perk não deve: duplicar a carga Source, burlar `ENABLE_WARP_PORTALS`, confundir presença de portal com autorização de teleporte Black Arcana, ignorar Stage 07.04 (destino seguro/consentimento/throughput/no-force-load) nem bypassar `WorldEffectPolicy`. `mutation=NO_MUTATION` (fail-closed).

## 8. Validação e pendências

Segunda leitura confirmou no bytecode `1.6.16`: `WARP_SCROLL` @1, guarda @68, `bipush 22` @395/606/641 e `iconst_2` @600/635, `betweenClosed` @825/1065, `PortalBlock`/`AXIS` @1199–1212, `SCROLL_HOLDER_SOURCE_COST` @1133 e `takeSourceMultipleWithParticles` @1164. Receita shaped lida do ZIP com SHA-1 `7955673`. Não verificados: shapes/orientações reais de moldura, cobrança ao reabrir portais parciais, limpeza pós-reload, coexistência com Ars Two-Way Portals e presence de CC. `provider_universe_closed=false`; recorte `systems/` fecha 6/6 sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-30): [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2, §4, `javap -p -s -c -constants` no JAR SHA-1 `795567371450debec83fe634fd0114c295f7da5a` e JSON lido do ZIP. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `scroll_holder`, tile e slot `IItemHandler` no JAR SHA-exato. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §4 |
| Comportamento | `update()` monta `PortalBlock`; guarda `ENABLE_WARP_PORTALS`; limpa ao remover scroll. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §4 |
| Parâmetros e escala | Moldura 2–22 / 22 passos; custo Source declarado 1000, limite `[0, MAX_INT]`. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.2, §4 |
| Alvo, área, duração | Interior entre corner points; N/A para AOE/duração próprias. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | Shaped de sourcestone_slab sem `sourceCost`; carga de formação 1000; sem XP/Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Ars detém Warp Scroll/Portal; sem hook homologado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode/JSON SHA-exatos; runtime e QA pendentes. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §1, §4 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
