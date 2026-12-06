# `systems/recruit-confirmation-protocol` — protocolo de confirmação de recrutamento e menu — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmos tamanho, SHA-1 e SHA-256 do publisher (`1534642 / 8098233`); a leitura do JAR físico autorizado é evidência suplementar em [EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS](../EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS.md) §1. Gate canônico: `installed_artifact_identity=NOT_VERIFIED`.
- Classe: `RecruitMenu`, `RecruitScreen`, `PacketConfirmRecruit`, `NetworkHandler`, `HumanEntity`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

Fonte: [dossiê SHA-exato](../EXACT-1.0.3-PROFILES-SYSTEMS-BYTECODE-CONTRACTS.md), [contratos binários](../BINARY-CONTRACTS-1.0.3.md) e [manifesto](../ARTIFACT-CATALOG-MANIFEST-1.0.3.json). Cada PC é um localizador no dump `javap -p -c -s -constants` do JAR pinado (SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df`); nenhum corpo de método, disassembly ou asset é reproduzido. O conflito publisher ARR / TOML MIT segue sem inferência de licença.

## 1. Identidade e proveniência

Estas classes de menu/rede implementam ações de companion e adicionam **0 spells próprios**. O menu é registrado como `acolyte:recruit_menu`. `HumanEntity#openRecruitScreen(ServerPlayer)` captura os valores atuais do servidor, cria um `RecruitMenu` via `HumanEntity$1` e escreve os mesmos valores no construtor do cliente. A tela do cliente envia `acolyte:confirm_recruit`; o servidor valida e executa a ação. Propriedade, pagamento e prazo estão em [recruitment-contract](recruitment-contract.md).

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| S1 | `ModMenuRegistry.<clinit>` + `lambda$static$0` | PCs 0–27 / 0–8: identidade e factory do menu. |
| S2 | `HumanEntity#openRecruitScreen(ServerPlayer)` e lambda de serialize | PCs 0–225 / 0–147. |
| S3 | `HumanEntity#getAllProfileSpells`/`#addSpellArray` | PCs 0–139 / 0–48; `HumanEntity$1#createMenu` PCs 0–61. |
| S4 | `RecruitMenu` buffer constructor / `addPlayerInventory` / `stillValid` / `quickMoveStack` | PCs 0–164 / 0–102 / 0–1 / 0–3. |
| S5 | `RecruitScreen#init` / `renderStats` / `renderSpellIcons` / `renderTierFrame` | PCs 0–273 / 0–290 / 0–128 / 0–76. |
| S6 | `NetworkHandler#onRegisterPayloads` | PCs 0–35: registro play-to-server. |
| S7 | `PacketConfirmRecruit#handle` / `lambda$handle$2` / helpers de esmeralda | PCs 0–14 / 0–209 / 0–63 / 0–72. |
| S8 | `PacketConfirmRecruit#lambda$static$0` / `#lambda$static$1` / `<clinit>` | PCs 0–36 / 0–23 / 0–33: encode, decode e type ID/codec. |

## 2. Ativação, causalidade e condições

A tela envia um packet por clique e fecha imediatamente; Follow pede `orderStay=false`, Stay pede true, Unrecruit marca `unrecruitOnly`. Contratação bem-sucedida reabre o menu a partir do servidor após pagamento e atribuição; os ramos de liberação/ordem não reabrem neste handler. `RecruitScreen#init` ramifica apenas na flag de já recrutado voltada ao destinatário: false mostra Hire; true mostra Follow, Stay e Unrecruit. Não desabilita Hire por affordability nem desabilita ordens por estado selecionado/atual. `TexturedButton` fornece renderização comum/hover e o rótulo, sem política adicional de permissão.

Não há gate explícito de distância, linha de visão, estado vivo, vínculo menu/entidade atual, exceção criativa ou verificação de sistema de proteção neste handler. Busca de entidade no mesmo `ServerLevel`, checagem de tipo `HumanEntity` e verificações de propriedade/pagamento por ramo são as fronteiras demonstradas. Isto descreve as checagens auditadas, não uma alegação de bypass reproduzido ou falha em multiplayer observada.

## 3. Efeitos primários e secundários

Efeito servidor observado, em ordem: (1) exigir `ServerPlayer` e resolver o ID no `ServerLevel` atual, exigindo `HumanEntity`; (2) se `unrecruitOnly`, exigir propriedade, chamar `onUnRecruit` e retornar — esta flag tem precedência se ambas estiverem true; (3) se `hasOrder`, exigir propriedade, definir o booleano solicitado e retornar; (4) se já recrutado, retornar — outro dono recebe `gui.acolyte.recruit.already_hired`, o dono atual não recebe renovação ou nova cobrança; (5) obter o custo atual e contar stacks exatos de esmeralda; se insuficiente, enviar `gui.acolyte.recruit.not_enough_emeralds(cost)` e retornar; (6) remover o preço, chamar `recruit(player,currentLevel)` e reabrir a tela. O helper de contagem examina `Inventory.items`; o de remoção percorre índices do container e reduz stacks exatos pelo menor entre preço restante e contagem da stack até satisfazer o preço. Pagamento precede mutação de propriedade e reabertura. Não há ramo de reembolso ou rollback neste handler.

## 4. Parâmetros e fórmulas exatas

Os campos do menu são snapshots imutáveis feitos na abertura. Buffer ordenado:

| Sequência | Valor | Tipo de wire |
|---|---|---|
| 1 | ID de runtime da entidade | `int` |
| 2–5 | Saúde, saúde máxima, dano de ataque, armadura | Quatro `float`s |
| 6 | Recrutado **e de propriedade deste destinatário** | `boolean` |
| 7 | Fração restante do contrato, ou 0 para destinatário sem propriedade | `float` |
| 8 | Texto do nome de exibição | String UTF |
| 9 | Tamanho da lista de spells | `int` |
| 10 | Cada identidade de spell do host | Entradas de resource location |
| 11 | Custo atual de recrutamento | `int` |
| 12–13 | Ticks restantes e duração total atual do contrato | Dois `long`s |
| 14 | Tier do perfil selecionado, ou 1 se perfil nulo | `int` |

`HumanEntity#getAllProfileSpells()` coleta listas de ataque, defesa, mobilidade e utilidade nessa ordem, depois barrage e single-use; membros null são omitidos, duplicados removidos e o resultado limitado a oito. O menu transmite **identidades**, sem níveis, quality ou cooldown. Essa lista é auxílio de exibição; não prova que cada ícone tenha goal executável naquela role.

A tela 200×217 usa identidade de atlas `acolyte:textures/gui/recruit_screen.png` (200×335). Exibe saúde, armadura e duração capturados e desenha retrato vivo da entidade quando o ID resolve para uma entidade viva. Saúde máxima, dano de ataque e progresso de contrato transmitidos não são renderizados como estatísticas separadas por `renderStats`. A moldura de tier limita visualmente o tier a 1–4. No máximo oito ícones de spell do host são desenhados em duas colunas; resoluções null/`none` do host são ignoradas.

Duração própria exibe o snapshot em minutos:segundos após divisão inteira por 20. Duração alheia exibe dias inteiros do jogo (`ticks/24000`) quando há pelo menos um dia, senão minutos inteiros (`ticks/1200`). Não há atualização de contagem ao vivo nestas classes de tela/menu. O custo em esmeralda é renderizado do preço capturado; affordability é verificada depois pelo servidor.

`RecruitMenu` expõe os 27 slots de inventário e nove de hotbar. `quickMoveStack` devolve vazio e `stillValid(Player)` sempre retorna true; esses métodos não acrescentam validade por distância da entidade nem rota de transferência por shift.

`PacketConfirmRecruit` é um record `(int entityId, boolean unrecruitOnly, boolean hasOrder, boolean orderStay)` que implementa `CustomPacketPayload`. O type ID é **`acolyte:confirm_recruit`**. `NetworkHandler` registra o payload play-to-server sob a string de protocolo **`"1"`**; `handle` enfileira a operação via contexto.

| Factory | `unrecruitOnly` | `hasOrder` | `orderStay` |
|---|---|---|---|
| `recruit(entityId)` | false | false | false |
| `unrecruit(entityId)` | true | false | false |
| `order(entityId,stay)` | false | true | valor solicitado |

Não há métodos `encode`/`decode` nomeados no record: o codec é instalado em `<clinit>` (PC 33) e seus corpos são as lambdas `lambda$static$0` (encode, PC final 36: `writeInt` + três `writeBoolean`) e `lambda$static$1` (decode, PC final 23: `readInt` + três `readBoolean`). A ordem na wire é um inteiro de largura fixa seguido dos três booleanos: **7 bytes de campo de payload**, excluindo framing NeoForge/Minecraft. Não há preço, UUID de dono, duração, nível de spell ou ID de menu neste payload; esses valores são estado do servidor ou ausentes da operação.

## 5. Grafo técnico e consumidores

Cadeia: `HumanEntity#mobInteract` → `#openRecruitScreen` → `HumanEntity$1#createMenu` → `RecruitMenu` → `RecruitScreen#init` → clique → `PacketConfirmRecruit` factory → `NetworkHandler` → `#handle` → `lambda$handle$2` → `#recruit`/`#onUnRecruit`/`OrderedToStay` → reabertura condicional. [Stay-order goal](../goals/stay-order.md) consome a flag; defini-la não executa o goal em si.

## 6. Autoria, estado e persistência

Acolyte detém menu, tela, codec, validação e mutação de propriedade; Minecraft detém inventário, stacks de esmeralda, `ServerLevel` e sincronização de container; Iron's detém as identidades de spell exibidas. Cliente e servidor não compartilham estado de preço/duração além do snapshot; o servidor recomputa o preço. Apresentação de cliente, chegada de packet, ordem entre múltiplos jogadores, menus obsoletos, remoção de entidade, integração com proteção, transições de restart/dimensão e compatibilidade com host instalado não foram exercitados em jogo.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / progressão / gates | Um ID de entidade por operação; apenas `HumanEntity` aceito. Não criar identify duplicada. |
| Targeting / proteção | Sem gate numérico de distância no packet; não tratar ausência de checagem como bypass homologado. |
| Dano / cura / atributos | N/A: atributos exibidos são snapshot; nenhum dano/cura neste handler. |
| Custos / casting / mana | Preço em esmeraldas exatas, recomputado no servidor; sem mana, XP ou cast local. |
| Delay / cooldown / recast | Trabalho enfileirado no servidor; sem cooldown local ou latência especificada. |
| Movimento / animação | N/A no protocolo; ordem Stay é consumida pelo goal correspondente. |
| Persistência / multiplayer | Sem NBT próprio no packet; ordenação entre jogadores e relog `NOT_TESTED`. |
| Eventos / Mastery / exatamente uma liquidação | No máximo uma remoção de preço por confirmação; não premiar Mastery por abrir menu ou enviar packet. |

## 8. Validação e pendências

Resolvido no dump SHA-exato: S1–S7; a segunda leitura crítica confirmou registro do menu, as 14 posições do buffer, o type ID, a versão de protocolo, os três factories e os sete bytes de campo. Nenhum hook mutador homologado.

`NOT_TESTED`: cliente real, servidor dedicado, chegada de packet, múltiplos jogadores, menus obsoletos, remoção de entidade, proteção de mundo, restart/dimensão e compatibilidade do host.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Menu `acolyte:recruit_menu`, packet `acolyte:confirm_recruit`, record de 4 campos. | §1; dossiê §3 |
| Comportamento | Branches de validação, pagamento, propriedade e reabertura lidas em bytecode. | Esta ficha, §§2–3 |
| Parâmetros e escala | 14 campos de buffer, 7 bytes de payload, factories, versão `"1"`, até 8 ícones. | Esta ficha, §4 |
| Alvo, área, duração | ID de entidade no mesmo nível; sem gate de distância ou LOS no packet. | Esta ficha, §§2–4 |
| Custos e aprendizagem | Esmeraldas exatas recomputadas no servidor; sem mana ou XP. | Esta ficha, §§3–4 e §7 |
| Integração e autoridade | Acolyte (menu/packet) → Minecraft (inventário/ServerLevel) → Iron's (ícones). | Esta ficha, §§5–6 |
| Grau de validação | Bytecode SHA-exato; cliente/multiplayer/QA e hook pendentes. | Dossiê §3 |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`, `perk_certification=NOT_CERTIFIED`, `installed_artifact_identity=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
