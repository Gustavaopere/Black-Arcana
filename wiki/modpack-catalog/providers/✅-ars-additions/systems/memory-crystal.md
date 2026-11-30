# Memory Crystal — `ars_additions:memory_crystal`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / AQUISIÇÃO NÃO PROVADA NO ZIP / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classes: `com.github.jarva.arsadditions.common.item.MemoryCrystal`, `...common.item.data.MemoryCrystalData` (+ `MemorySlot`), `...common.memory.MemoryHandlerRegistry`, `...setup.networking.PacketMemoryCrystalAction`, `...setup.registry.AddonAttachmentRegistry`
- Suporte: data component persistente + network, `Codec`/`StreamCodec`, `HandlerID`, `MemoryHandler`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_additions:memory_crystal` é um item de transferência de estado com dado próprio `MemoryCrystalData`. O registro, o modelo, a documentação e o comportamento de runtime foram confirmados na passada SHA-exata; **não há receipt** `memory_crystal` no ZIP 21.3.0 (somente assets e tabelas de loot). Aquisição permanece `UNPROVEN`, não inventada. Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §6; dumps `javap-com.github.jarva.arsadditions.common.item.data.MemoryCrystalData.txt`, `javap-com.github.jarva.arsadditions.common.memory.MemoryHandlerRegistry.txt`, `javap-com.github.jarva.arsadditions.setup.networking.PacketMemoryCrystalAction.txt`.

## 2. Ativação, causalidade e condições

- Shift-interação com bloco/entidade suportado: salva o estado no slot selecionado vazio ou carrega o estado gravado de volta via `MemoryHandler` registrado.
- Seleção de slot, limpeza e lock são dirigidos pela UI radial; o dado autoritativo é carregado no `ItemStack`.
- `PacketMemoryCrystalAction` carrega `handler id`, `slot` e tipo de ação; a ação é processada no servidor antes de tocar o dado.
- `MemoryCrystalData` normaliza a lista na construção (`normalizeSlots`) e limita o índice selecionado (`clampSelectedSlot`); índices inválidos não são propagados como estado.

## 3. Efeitos primários e secundários

Efeito observável: captura/restauração de configuração de entidades/blocos compatíveis no slot escolhido, com `locked` por slot. Não há mana, Source, XP, dano, teleporte nem alteração de inventário além do próprio crystal. Cada payload identifica o `HandlerID` usado na interpretação; ids desconhecidos/corrompidos são expostos, não coagidos para outro tipo. A aceitação efetiva de cada handler em jogo não é afirmada.

## 4. Parâmetros e fórmulas exatas

- `MemoryCrystalData.MAX_SLOTS = 10` (`public static final int`, offsets 9-11).
- `normalizeSlots`: `new ArrayList<>(10)`, copia `Math.min(size, 10)` entradas e completa com `MemorySlot.EMPTY` até 10 (offsets 58-101) — lista sempre com **10** posições.
- `clampSelectedSlot`: `< 0 → 0`; `>= 10` limitado ao topo (offsets 106-113 e 302-306).
- Cada `MemorySlot`: `CompoundTag` opcional + booleano `locked`.
- Cinco handlers instalados na passada estática: **Turret, Starbuncle, Rune, Spell Sensor, Item Detector**; `MemoryHandlerRegistry.register` é `public`, extensível por outros mods.
- Dado `memory_crystal_data`: persistente + sincronizado em rede (`CODEC`/`STREAM_CODEC`).
- N/A para AOE, duração, custo Source no uso e aprendizagem de spell.

## 5. Grafo técnico e consumidores

`MemoryCrystal` (shift/UI) → `PacketMemoryCrystalAction` (servidor: `handler id` + `slot` + ação) → `MemoryCrystalData` (10 slots normalizados, `selectedSlot` clampado) → `MemoryHandlerRegistry` → `MemoryHandler` (Turret/Starbuncle/Rune/Spell Sensor/Item Detector). A cadeia para no handler registrado; o conteúdo específico de cada `CompoundTag` pertence ao handler e não foi perseguido além do necessário ao contrato.

## 6. Autoria, estado e persistência

Owner é o portador do crystal; o estado vive no `ItemStack` via `memory_crystal_data`, serializado por `Codec`/`StreamCodec` e replicado pela rede. Não há ledger paralelo, cooldown próprio, contador independente nem hook homologado. O lock é sinalizado no próprio slot, não em persistência externa. Dado um `HandlerID` desconhecido, o contrato é falhar fechado (expor), não converter o payload.

## 7. Interoperabilidade e design de perks

Pontos observáveis: presença do dado, 10 slots, `selectedSlot` clampado, `locked`, os cinco handlers, `register` público e o `HandlerID` no payload. Um perk não deve desserializar NBT arbitrário como spell Black Arcana, não deve presumir que todo payload pertence ao Ars Additions e não deve copiar configuração do provedor para persistência própria. Integração futura exige handler/API explicitamente suportado. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: `MAX_SLOTS=10`; `normalizeSlots` com `Math.min(size,10)` e padding `EMPTY`; `clampSelectedSlot`; `Codec`/`StreamCodec`; cinco handlers e `register` público; `HandlerID` no payload. Ausência de recipe confirmada por varredura do ZIP com SHA-1 `ce2440b6`. Não verificados: aceitação em jogo dos handlers, teor dos payloads, config efetiva e QA físico. `provider_universe_closed=false`; o recorte observado `systems/` fecha em 11/11 neste lote, sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §6, `javap -p -s -c -constants` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` e varredura read-only do ZIP. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo e não certifica aquisição.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `memory_crystal` com `MemoryCrystalData` e handlers no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §6; dumps `MemoryCrystalData`/`MemoryHandlerRegistry` |
| Comportamento | Salvar/carregar via handler; UI radial; ação validada no servidor. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §6 |
| Parâmetros e escala | 10 slots normalizados; clamp; 5 handlers; `register` público. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §6 |
| Alvo, área, duração | Bloco/entidade suportada por handler; N/A para AOE e duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Sem Source, XP ou custo de uso; aquisição `UNPROVEN`. | Esta ficha, seções 1 e 4 |
| Integração e autoridade | Handler registrado é autoridade; sem ledger paralelo nem hook. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode/ausência de recipe SHA-exatos; runtime e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §1, §6 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
