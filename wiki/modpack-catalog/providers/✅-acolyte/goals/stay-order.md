# GenericStayOrderGoal (Stay Order) — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classe: `net.raptorzizi.acolyte.entity.goals.GenericStayOrderGoal`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Goal de IA `net.raptorzizi.acolyte.entity.goals.GenericStayOrderGoal`, construtor `(PathfinderMob, Supplier)` com um supplier de entidade dona. Não registra entidade, item ou magia: esta ordem **não é spell e adiciona 0 magias Acolyte**. O registro compartilhado de goals de Human instala o goal na prioridade **2** com o supplier de dono do nível corrente. O [protocolo de confirmação](../systems/recruit-confirmation-protocol.md) permite que o dono armazenado envie Follow (`false`) ou Stay (`true`); a [recrutação](../systems/recruitment-contract.md) persiste o booleano e o limpa na liberação/expiração.

Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`; nenhum corpo de método ou asset reproduzido. Evidências: `<init>(PathfinderMob,Supplier)` PCs 0–27, `canUse()Z` 0–112, `canContinueToUse()Z` 0–40, `start()V` 0–10, `stop()V` PC 0; `HumanEntity#registerGoals()V` PCs 33–50; `lambda$new$0` PCs 0–22; `PacketConfirmRecruit#lambda$handle$2` PCs 88–116.

## 2. Ativação, causalidade e condições

O construtor adquire as flags de goal **MOVE** e **JUMP** (PCs 0–27). `canUse()` exige **todas** as condições: o mob implementa `IRecruitableCompanion` e `isRecruitable()`/`isRecruited()` é verdadeiro; está fora de água/bubble e no chão; o booleano de stay-order é verdadeiro; e **não** se enquadra no caso de ameaça ao dono — supplier retorna um dono vivo, distância² ao dono **estritamente menor que 144 blocos²** (distância < 12 blocos) e `getLastHurtByMob()` do dono é não nulo.

O teste de ameaça lê a referência do último agressor do dono; este goal não acrescenta timer de recenticidade, verificação de distância do agressor nem reatribuição de alvo do dono. Em exatamente 12 blocos a exceção de proximidade **não** se aplica. Um dono nulo ou não vivo não impede a ativação por si só quando as demais condições valem.

`canContinueToUse()` tem conjunto deliberadamente menor: o mob deve implementar a interface, estar fora de água/bubble e manter o booleano de stay verdadeiro. Não repete recrutamento, estar no chão, proximidade do dono nem último agressor. Portanto as condições de entrada e de continuação **não** são idênticas e não devem ser tratadas como tal.

## 3. Efeitos primários e secundários

`start()` chama `PathNavigation.stop()` uma vez (PCs 0–10). `stop()` é vazio (PC 0). A classe não define tick próprio, limpeza de target, cancelamento de cast, teleporte, animação de pose nem ação de dano. As flags MOVE/JUMP participam da arbitragem normal de goals; o comportamento real de combate/follow permanece responsabilidade de Human/role e dos goals do Iron's. Nenhum ataque, cura, mana, munição, cooldown de magia ou efeito de bloco é aplicado por este goal.

## 4. Parâmetros e fórmulas exatas

| Grandeza | Valor / autoridade |
|---|---|
| Flags do goal | **MOVE** e **JUMP**, adquiridas no construtor. |
| Entidade afetada | O único mob companheiro do construtor; sem aquisição de alvo em área. |
| Proximidade de ameaça ao dono | **< 144 blocos²**, equivalente a **< 12 blocos**; usada somente na entrada, não na continuação. |
| Prioridade no Human | **2**, via `registerGoals()` PCs 33–50. |
| Dono | Supplier de entidade; `lambda$new$0` PCs 0–22 resolve `ownerUUID` por `getPlayerByUUID`. |
| Dano / mana / esmeraldas | Nenhum cobrado ou causado por este goal. |
| Nível / cast / cooldown | N/A: é um booleano de ordem e elegibilidade de goal. |
| Duração | Até a continuação falhar ou arbitragem superior intervir; sem contagem fixa de ticks nesta classe. Liberação/expiração limpam a flag. |
| Projétil / velocidade / knockback | N/A. `start` para a navegação; não define vetor de movimento nem valor de velocidade. |
| Persistência | Booleano `OrderedToStay` do Human em NBT; posse/término pertencem ao contrato de recrutação. |

Todos os valores são lidos do bytecode; não são dano, alcance de spell ou hook seguro de perk.

## 5. Grafo técnico e consumidores

Cadeia: `PacketConfirmRecruit` (autorização de Follow/Stay) → booleano `OrderedToStay` persistido pelo contrato de recrutação → `GenericStayOrderGoal.canUse` → `HumanEntity.registerGoals` (prioridade 2) → `PathNavigation.stop` em `start` → arbitragem de goals do mob. O supplier de dono vem de `ownerUUID` resolvido por `getPlayerByUUID` em `lambda$new$0`. Consumidores finais: navegação vanilla e o próprio sistema de goals do mob; sem consumidor Black Arcana na `main`. A verificação da ordem em pacote é `PacketConfirmRecruit#lambda$handle$2` PCs 88–116.

## 6. Autoria, estado e persistência

Acolyte detém o goal e a lógica de elegibilidade/continuação; Human detém o supplier de dono e o NBT `OrderedToStay`; vanilla detém navegação e arbitragem de goals. O booleano de ordem é gravado e limpo pelo contrato de recrutação, não por este goal. Não há NBT, serializer, packet ou savedata próprios nesta classe — apenas leitura do supplier e do estado exposto por `IRecruitableCompanion`. A autoridade lógica cliente/servidor e a sincronização de multiplayer não são checadas localmente.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite |
|---|---|
| Identidade / progressão / gates | Goal não é magia aprendível; sem ID próprio e +0 magias. RPG Skill Tree só recebe progressão por fronteiras confirmadas. |
| Targeting / proteção | Sem alvo de spell; a exceção de proximidade usa o dono, não claims. Não promover este goal a veto de dano. |
| Dano / cura / atributos | N/A: nenhum dano/cura declarado; `start` apenas para a navegação. |
| Custos / cast / mana | N/A: ordem persisted como booleano, sem mana/XP/Mastery. |
| Cooldown / duração / recast | Sem contagem própria; dura até `canContinueToUse` falhar. Não converter "< 144 blocos²" em raio de efeito. |
| Movimento / animação | `start` para a navegação; flags MOVE/JUMP na arbitragem. Sem vetor de movimento, animação ou Epic Fight aqui. |
| Persistência / multiplayer | Booleano de ordem no NBT de Human; ownership/expiração no contrato de recrutação; sincronização não testada. |
| Eventos / Mastery / liquidação | Sem conclusão, dano ou callback que gere Mastery; não premiar ordem de stay com progressão. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

Bytecode resolvido no dump SHA-exato: `<init>` 0–27 (flags MOVE/JUMP), `canUse` 0–112 (`IRecruitableCompanion`, `isRecruited`, `isInWaterOrBubble`, `onGround`, `double 144.0d`, `getLastHurtByMob`, `isOrderedToStay`), `canContinueToUse` 0–40, `start` 0–10, `stop` PC 0; `HumanEntity` prioridade 2 e supplier `lambda$new$0`. Verificação cruzada de **27 checagens bytecode**, 0 falhas, no [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3.

`NOT_TESTED`: hash instalado, ordem stay/follow ao vivo, resposta a ameaça, pathfinding real, multiplayer, proteção e boot dedicado. Nenhum adapter, runtime change ou certificação de hook foi criado.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Goal sem registry, prioridade 2 no Human, +0 magias. | [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Entrada, continuação reduzida e `start`/`stop` lidos em bytecode. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Flags MOVE/JUMP, `< 144 blocos²` somente na entrada, prioridade 2 em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Sem alvo/área de spell; proximidade é critério de dono, não AOE; duração até continuação falhar. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | N/A: nenhum custo de mana/XP; ordem é booleano persistido. | Esta ficha, §7 |
| Integração e autoridade | Recrutação → flag → goal → NBT de Human → navegação vanilla. | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode e protocolos SHA-exatos; QA físico pendente. | [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3–5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
