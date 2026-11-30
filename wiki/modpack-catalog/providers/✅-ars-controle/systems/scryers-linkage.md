# Scryer's Linkage — `ars_controle:scryers_linkage`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Controle** (`ars_controle`)
- Versão: `1.21.1-1.6.16` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_controle-1.21.1-1.6.16.jar`, 313828 bytes, SHA-1 `795567371450debec83fe634fd0114c295f7da5a`, SHA-256 `595990B532B7E8CF23A5897C39EDCDD9ADD52F208BE9517FF7304E3B35361441`
- Classes: `dev.qther.ars_controle.block.ScryersLinkageBlock`, `...block.tile.ScryersLinkageTile`, `...mixin.ComparatorBlockMixin`, `...config.ACStartupConfig`, `ArsControle.onRegisterCapabilities`
- Proveniência histórica preservada: `Vonr/Ars-Controle@ecbb83ba512bc9ca7a025556fb9c62dbd32b6430` (fonte 1.6.15; divergência resolvida, prova atual é bytecode 1.6.16)
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_controle:scryers_linkage` é um bloco com BlockEntityType registrado (`ACRegistry$Tiles`, literal `scryers_linkage` em `ACNames`). Guarda um alvo remoto por attachment `block_target` (`GlobalPos`) e delega capabilities NeoForge genéricas ao bloco remoto. Identidade única; a tag de blacklist e as config são superfícies de filtro, não objetos independentes. Evidência: [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §5; `ACRegistry$Attachments`.

## 2. Ativação, causalidade e condições

`setBlock(ServerLevel, BlockPos)` grava `GlobalPos` e chama `notifyChange()` → `Cache.invalidateAll()` @148–149/@189–190. A tag `ars_controle:scryers_linkage_blacklist` rejeita blocos; dimensão ausente/inválida resolve `getTargetInfo() == null` → nenhuma capability. `onLastConnection`/`onFinishedConnectionLast` vinculam via callback `IWandable`. Registro de capabilities ocorre em `RegisterCapabilitiesEvent`: iteração `BlockCapability.getAll()` @36 com filtro de classes blacklistadas @99–108. Nenhuma autorização Black Arcana é criada. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §5.

## 3. Efeitos primários e secundários

Efeito observável: `getCapability(BlockCapability, C)` `(Lnet/neoforged/neoforge/capabilities/BlockCapability;Ljava/lang/Object;)Ljava/lang/Object;` delega a capability solicitada ao BlockEntity remoto via `BlockCapabilityCache` em `CAPABILITY_CACHES` (cache Guava; `Query` @14–24, cache @26+). Rejeição fail-closed quando tipo ou implementação casa com a startup-blacklist. `StackOverflowError` na tabela de exceções de `ArsControle` @192 é tratado como linkagem recursa provável: log, remoção do alvo e nenhuma capability devolvida. `ComparatorBlockMixin` projeta sinal analógico contextual; o ticker compara identidade do BlockEntity remoto e chama `updateNeighborsAt` @230. O efeito final da capability pertence ao provider remoto — não perseguido. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §5.

## 4. Parâmetros e fórmulas exatas

- Blacklist padrão declarada (`ACStartupConfig.DEFAULT_CLASS_BLACKLIST`): `LecternInvWrapper` (Ars) e `appeng.api.networking.IInWorldGridNodeHost` (resolvido condicionalmente, mensagem `Could not find blacklisted capability class: {}` @107); filtro por `Class.isAssignableFrom(typeClass)` @105.
- Delegação é **genérica** sobre `BlockCapability.getAll()` — não uma lista fixa item/fluid/energy.
- `scryers_linkage.load_time = 600` está **declarado** @270, mas os paths auditados não contêm `addRegionTicket` nem referência ao campo → force-load **não afirmado** (`NÃO VERIFICADO`).
- Aquisição (`recipe/scryers_linkage.json`): apparatus, reagente `ars_nouveau:scryers_crystal`, 4× `c:ender_pearls`, 4× `popped_chorus_fruit`, `sourceCost: 0`.
- N/A para AOE/duração próprias; redstone/analógico é projeção, não área.

## 5. Grafo técnico e consumidores

`IWandable` → `ScryersLinkageTile.setBlock` (attachment + invalidação) → `RegisterCapabilitiesEvent` (`BlockCapability.getAll()` menos blacklist) → `getCapability` → `BlockCapabilityCache` → capability do bloco remoto → `ComparatorBlockMixin`. O ticker invalida em mudança de identidade. A cadeia para na capability do provider remoto; nenhum consumidor Black Arcana na main. [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §5.

## 6. Autoria, estado e persistência

Owner é quem vincula (`LivingEntity`/`Player`). Estado: `GlobalPos` em attachment com codec; `loadAdditional`/`saveAdditional` e `migrateOldData` em `ScryersLinkageTile` preservam legado. A referência é por posição, não cópia de inventário/estado. `CAPABILITY_CACHES` é cache em memória (não persistente) invalidada em mudança. Sem ledger paralelo, cooldown próprio, hook homologado ou force-load confirmado. `mutating_hook=NOT_VERIFIED`; `runtime_dispatch=NOT_VERIFIED`.

## 7. Interoperabilidade e design de perks

Pontos observáveis: bloco/tile, attachment de alvo, tag de blacklist, blacklist de classes, delegação via cache, tratamento de recursão, projeção de redstone. Um perk não deve: tratar `GlobalPos` como autorização de alvo Black Arcana, duplicar transferências item/fluid/energy, inferir posse pela referência, herdar force-load não provado nem converter a capability remota em evento duplicado de recurso/Mastery. `mutation=NO_MUTATION` (fail-closed).

## 8. Validação e pendências

Segunda leitura confirmou no bytecode `1.6.16`: attachments (`relay_uuid`/`association`/`block_target`/`entity_target`), `getAll()` @36 e `isAssignableFrom` @99–108, `StackOverflowError` @192, `getCapability` @436–490, `invalidateAll` @148–149/@189–190, `updateNeighborsAt` @230, `load_time=600` @270 **sem** ticket de chunks. Não verificados: chunk-load efetivo, capabilities contra alvos descarregados, correntes Linkage→Linkage, custo de neighbor-update sob muitas links e blacklist após datapack reload. `provider_universe_closed=false`; recorte `systems/` fecha 6/6 sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-30): [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2, §5, `javap -p -s -c -constants` no JAR SHA-1 `795567371450debec83fe634fd0114c295f7da5a`. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `scryers_linkage`, tile e attachment `block_target` no JAR SHA-exato. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.1, §5 |
| Comportamento | Delegação genérica via `BlockCapabilityCache`; recursão fail-closed; projeção de redstone. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §5 |
| Parâmetros e escala | Blacklist `LecternInvWrapper`/`IInWorldGridNodeHost`; `load_time=600` declarado, sem ticket. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §2.2, §5 |
| Alvo, área, duração | `GlobalPos` remoto; N/A para AOE/duração próprias. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | `sourceCost: 0` na aquisição; sem custo de uso, XP ou Mastery. | Esta ficha, seção 4 |
| Integração e autoridade | Capability pertence ao provider remoto; sem hook homologado nem force-load provado. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode SHA-exato; runtime, config efetiva e QA pendentes. | [dossiê](../EXACT-1.6.16-SYSTEMS-BYTECODE-CONTRACTS.md) §1, §5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
