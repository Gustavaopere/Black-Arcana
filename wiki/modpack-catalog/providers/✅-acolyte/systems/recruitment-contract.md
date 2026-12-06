# `systems/recruitment-contract` — contrato de recrutamento — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmos tamanho, SHA-1 e SHA-256 do publisher (`1534642 / 8098233`); a leitura do JAR físico autorizado é evidência suplementar em [EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS](../EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS.md) §1. Gate canônico: `installed_artifact_identity=NOT_VERIFIED`.
- Classe: `IRecruitableCompanion`, `HumanEntity`, `PacketConfirmRecruit`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

Fonte: [dossiê SHA-exato](../EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS.md), [contratos binários](../BINARY-CONTRACTS-1.0.3.md) e [manifesto](../ARTIFACT-CATALOG-MANIFEST-1.0.3.json). Cada PC é um localizador no dump `javap -p -c -s -constants` do JAR pinado (SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df`); nenhum corpo de método, disassembly ou asset é reproduzido. O conflito publisher ARR / TOML MIT segue sem inferência de licença.

## 1. Identidade e proveniência

Recrutamento é uma mecânica de companion/economia do provider, com **0 spells próprios**. `IRecruitableCompanion` define APIs de propriedade, ordem e contrato. `HumanEntity` implementa a interface; Human Mage, Warrior e Archer herdam a implementação. O [protocolo de confirmação](recruit-confirmation-protocol.md) aceita apenas `HumanEntity`, de modo que o uso do mesmo host de spell por um demônio não o torna recrutável por esta rota.

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| S1 | `IRecruitableCompanion#isRecruited`/`#isOwnedBy`/`#getOwner` / `#getRecruitCost` / `#getContractDurationTicks` | PCs 0–14 / 0–13 / 0–26 / 0–1 / 0–3. |
| S2 | `IRecruitableCompanion#hasActiveContract`/`#getRemainingContractTicks`/`#getContractProgress`/`#tickContract` | PCs 0–16 / 0–26 / 0–27 / 0–34. |
| S3 | `IRecruitableCompanion#recruit(Player,Level)` default / serialização / `#onContractExpired` default | PCs 0–59 / 0–33 / 0–52 / 0–61. |
| S4 | `HumanEntity#getRecruitCost` / `#getContractDurationTicks` | PCs 0–60 / 0–65. |
| S5 | `HumanEntity#recruit` / `#onUnRecruit` / `#onContractExpired` / `#tick` / `#die` / `#mobInteract` | PCs 0–60 / 0–64 / 0–64 / 0–40 / 0–72 / 0–63. |
| S6 | `HumanEntity` save/load e `lambda$new$0` | PCs 0–88 / 0–147 / 0–22. |
| S7 | `PacketConfirmRecruit#lambda$handle$2` e helpers de esmeralda | PCs 0–209 / 0–63 / 0–72. |

## 2. Ativação, causalidade e condições

Interagir com um Human sem dono abre o menu no servidor. Um dono existente pode reabrir o menu próprio; a interação de outro jogador delega ao superclass do host. Contratar é uma confirmação explícita cliente→servidor. O servidor obtém o custo **atual**, conta stacks exatas de `minecraft:emerald` no inventário principal, remove o preço e só então atribui propriedade e tempo de fim de contrato. Nenhum item é fornecido pela entidade; mana, XP, escola, nível de spell ou gate de progressão não são testados por esta rota. Modo criativo não tem exceção no handler.

## 3. Efeitos primários e secundários

Contratar define `ownerUUID = UUID do jogador` e `contractEndTime = level.gameTime + getContractDurationTicks()`, então envia a mensagem de contratação. `HumanEntity` também emite 10 partículas de aldeão feliz no servidor. A duração usa **tempo de jogo do mundo**, não hora do dia nem prazo em tempo real. Os helpers da interface definem: contrato ativo quando `contractEndTime > 0` (propriedade não faz parte da condição); ticks restantes 0 se inativo, senão `max(0, contractEndTime − level.gameTime)`; progresso 0 se inativo, senão `remainingTicks / getContractDurationTicks()` atual, como float — uma fração restante, não progresso decorrido, sem clamp superior; expiração no tick de contrato do servidor quando ativo e restantes ≤ 0 invoca `onContractExpired()`.

`HumanEntity#tick` chama essa verificação depois do tick do host. Uma entidade descarregada não é pollada por esse método; seu próximo tick de servidor avalia o prazo absoluto salvo contra o tempo de jogo atual. Não há pausa por dono offline, extensão por morte do dono, reembolso ou renovação nestes métodos. Confirmação contra entidade já recrutada retorna sem estender o prazo, mesmo para o dono atual.

A expiração real de Human **libera o companion**. Tanto `HumanEntity#onUnRecruit` quanto `onContractExpired` executam partículas de fumaça no servidor, limpam UUID do dono, definem fim como −1 e limpam a ordem de estadia. Não descartam o Human e não reembolsam esmeraldas. A implementação padrão da interface de expiração envia `contract_expired` e descarta a entidade, mas Human a sobrescreve sem chamar esse default; esses efeitos padrão não devem ser atribuídos a estas três famílias recrutáveis.

Se um Human com dono morre no servidor, envia `gui.acolyte.recruit.companion_died` ao dono quando este resolve como `ServerPlayer`, limpa propriedade/fim e delega à morte normal do host. Combate, drops e mudança de alvo após perda de propriedade pertencem à [família Human](../entities/human-family.md), não a um spell de recrutamento separado.

## 4. Parâmetros e fórmulas exatas

| Estado do perfil selecionado | Preço em esmeraldas | Duração em ticks de jogo | Tempo nominal a 20 TPS |
|---|---:|---:|---:|
| Tier 1, ou qualquer tier diferente de 2–4 | 5 | 24,000 | 20 minutos |
| Tier 2 | 7 | 48,000 | 40 minutos |
| Tier 3 | 9 | 72,000 | 60 minutos |
| Tier 4 | 11 | 96,000 | 80 minutos |
| Perfil selecionado nulo | 1 | 72,000 | 60 minutos |

Os seis pools live do publisher contêm apenas tiers 1–3. Tier 4 é suportado pelos switches de custo/duração de Human, mas não é um quarto tier de fato nos pools. Os defaults genéricos da interface são 1 esmeralda e 24,000 ticks; a tabela registra os overrides reais de Human, inclusive a duração distinta para perfil nulo. O tier exibido no menu cai para 1 quando o perfil é nulo, de modo que esse rótulo não estabelece preço/duração de fallback.

`isRecruited()` significa apenas que o UUID do dono não é nulo. `isOwnedBy(Player)` compara o UUID do jogador com esse UUID armazenado. O objeto dono é resolvido por `Level.getPlayerByUUID` no nível atual do companion; não é uma busca global entre dimensões. UUID do dono, tempo de fim e ordem de estadia são campos comuns de Human, não os campos sincronizados de skin/raiva; o menu fornece um snapshot voltado ao destinatário.

## 5. Grafo técnico e consumidores

Cadeia: `HumanEntity#mobInteract` → `openRecruitScreen` → `PacketConfirmRecruit#handle` → `lambda$handle$2` → contagem/remoção de esmeralda → `HumanEntity#recruit` → owner/end time → `tick` → `tickContract` → expiração → `onContractExpired`. Ordens Follow/Stay são ações de packet restritas ao dono; veja [stay-order](../goals/stay-order.md) para as condições de solo/água/ameaça ao dono. Nenhuma ordem ou liberação cobra esmeralda ou mana.

## 6. Autoria, estado e persistência

NBT persistido:

| Chave NBT | Valor armazenado / fallback de leitura |
|---|---|
| `OwnerUUID` | UUID escrito quando não nulo; ausente/inválido lê como sem dono. |
| `ContractEndTime` | Long; chave ausente lê como −1. |
| `OrderedToStay` | Booleano de Human; restaurado quando a chave existe, senão o default false do construtor permanece. |

Save/load de Human chama a serialização de propriedade da interface e persiste separadamente estadia, perfil, skin e raiva. Campos de perfil/skin e implicações de ordem de load estão em [archetype-loadout-pipeline](archetype-loadout-pipeline.md). Esses caminhos binários estabelecem persistência pretendida, não um teste bem-sucedido de restart/migração de dimensão.

Acolyte detém interface, propriedade, relógio de contrato, preço, NBT e liberação; Minecraft detém `gameTime`, jogadores, inventário e partículas; a confirmação de cliente pertence ao protocolo documentado na ficha de protocolo. Não há cast, Stage, mana ou perk criado por contratação. Proteção, multiplayer, observadores Black Arcana, Mastery/perks e ciclo de vida do pack integrado permanecem `NOT_VERIFIED` / `NOT_TESTED`.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / progressão / gates | Owner UUID e ID de entidade; não criar identify duplicada nem tratar contrato como spell. |
| Targeting / proteção | Interação normal inicia o menu; confirmação não acrescenta distância ou LOS. Ver protocolo. |
| Dano / cura / atributos | N/A: contratação, ordem e liberação não causam dano direto; partículas são cosméticas. |
| Custos / casting / mana | Preço em esmeraldas exatas; sem mana, etapa de cast ou cooldown de ação. |
| Delay / cooldown / recast | Prazo absoluto em ticks de jogo; renovação não é fornecida pela confirmação. |
| Movimento / animação | Ordem Stay é consumida pelo goal; flag sozinha não executa movimento. |
| Persistência / multiplayer | NBT documentado; restart, dimensão e multiplayer `NOT_TESTED`. |
| Eventos / Mastery / exatamente uma liquidação | Uma contratação remove o preço uma vez; não premiar Mastery por recrutar. |

## 8. Validação e pendências

Resolvido no dump SHA-exato: S1–S7; a segunda leitura crítica confirmou os overrides de custo/duração, o prazo absoluto, a liberação sem descarte e a ausência de renovação. A anomalia do expiry default da interface foi separada do comportamento real de Human. Nenhum hook mutador homologado.

`NOT_TESTED`: contratação em jogo, relog/restart, migração de dimensão, dono offline, morte do dono, servidor dedicado, multiplayer, proteção de mundo e Mastery/perks.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Interface de companion + Human; cinco estados de preço/duração documentados. | §1; dossiê §3 |
| Comportamento | Aquisição, propriedade, relógio, liberação e expiração lidos em bytecode. | Esta ficha, §§2–3 |
| Parâmetros e escala | 5/7/9/11/1 esmeraldas; 24k/48k/72k/96k/72k ticks; progresso como fração restante. | Esta ficha, §4 |
| Alvo, área, duração | Um Human do nível atual; prazo absoluto de jogo; sem raio de efeito. | Esta ficha, §§2–5 |
| Custos e aprendizagem | Esmeraldas exatas; sem mana, XP ou Stage. | Esta ficha, §§3–4 e §7 |
| Integração e autoridade | Acolyte (owner/contrato/NBT) → Minecraft (gameTime/inventário) → host. | Esta ficha, §§5–6 |
| Grau de validação | Bytecode SHA-exato; persistência física, multiplayer e hook pendentes. | Dossiê §3 |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`, `perk_certification=NOT_CERTIFIED`, `installed_artifact_identity=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
