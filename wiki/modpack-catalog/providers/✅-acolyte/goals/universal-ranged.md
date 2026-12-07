# UniversalRangedGoal — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classe: `net.raptorzizi.acolyte.entity.goals.UniversalRangedGoal`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Goal de IA `net.raptorzizi.acolyte.entity.goals.UniversalRangedGoal<T extends PathfinderMob & RangedAttackMob>`, superclass Minecraft `Goal`. Sem registry ID ou magia própria; agenda o ataque à distância do mob. Eventuais magias do perfil/ataque continuam sob Iron's, **+0 magias Acolyte**.

Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`. Fonte exclusiva: o publisher SHA-exato; nenhum disassembly ou asset publicado. Evidências R1–R7 são localizadores classe/método/descriptor/PC no `javap -p -c -s -constants`.

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| R1 | `<init>(Lnet/minecraft/world/entity/PathfinderMob;DIF)V` | 4–11 cooldown −1/seeTime 0; 14–33 recebe mob, speed, intervalo, raio; 36–46 flags MOVE/LOOK |
| R2 | `isHoldingRangedWeapon()Z` | 0–31 aceita `Items.BOW` ou `Items.CROSSBOW` em `mob.isHolding` |
| R3 | `canUse()Z`; `canContinueToUse()Z` | 0–31 target vivo + arma; 0–22 continua por `canUse()` ou `mob.isUsingItem()` |
| R4 | `stop()V` | 0–9 redefine seeTime=0 e cooldown=−1 |
| R5 | `tick()V` | 0–33 target, distância² e LOS; 35–70 integrador seeTime limitado −60…60; 73–126 navegação; 129–141 olhar 30/30 |
| R6 | `tick()V` | 144–229 ramo usando item: aborta com LOS ausente e seeTime≤−60; em carga≥intervalo chama `performRangedAttack(target,BowItem.getPowerForTime(carga))`, grava cooldown=intervalo |
| R7 | `tick()V` | 232–265 fora de uso: decrementa cooldown e começa MAIN_HAND se cooldown≤0, LOS e seeTime≥0 |

## 2. Ativação, causalidade e condições

O construtor recebe `(mob, speedMod, attackInterval, attackRadius)` e armazena os três parâmetros sem clamp local. Cooldown inicial **−1**, `seeTime` inicial **0**, flags **MOVE + LOOK**. O tipo genérico exige `RangedAttackMob`, embora o descriptor JVM apague o tipo para `PathfinderMob`; o cast ocorre ao disparar em R6.

Human Archer e Demon Archer instanciam este goal na prioridade **3** com speed **1,0**, intervalo `selectedProfile.attackInterval` e raio **15,0**; em ambos `registerArchetypeGoals()V`PCs 115–140 prova a composição. O goal não é registrado pelas outras classes de role no conjunto auditado. Ver [Human Archer](../entities/human-archer.md) e [Demon Archer](../entities/demon-archer.md).

`canUse` exige target não nulo, vivo e `mob.isHolding(Items.BOW)` ou `mob.isHolding(Items.CROSSBOW)`. Não é teste genérico para todo `BowItem`/`CrossbowItem` customizado. A checagem usa a mão examinada por `isHolding`; o início de uso escolhe explicitamente **MAIN_HAND**, sem resolver aqui a mão da arma. `canContinueToUse` aceita qualquer estado `isUsingItem`, mesmo que os testes de `canUse` deixem de passar.

## 3. Efeitos primários e secundários

**Geometria e visão:** usa distância² entre entidades e LOS de `mob.getSensing().hasLineOfSight(target)`. `seeTime` é integrador saturado: +1 com LOS, −1 sem LOS, limitado a **[−60, 60]**; não é zerado nas transições. Recuperar de −60 até 0 exige 60 avaliações com LOS; de +60 até −60 exige 120 sem LOS.

**Navegação:** se distância² > raio², solicita `navigation.moveTo(target, speedMod)` somente quando `mob.tickCount % 5 == 0`; dentro/inclusive no raio chama `navigation.stop()`. Sempre orienta o look control ao target com limites **30°/30°**. A velocidade é modificador de navegação, não bloco por tick garantido. **O raio limita a decisão de perseguir, não o disparo**; os ramos de carga/disparo não reavaliam o raio. Não há strafe local, raycast de projétil, filtro de equipes/claims, teste de munição ou seleção de projétil nesta classe.

**Carga e disparo:** enquanto usa item, lê `getTicksUsingItem()`. Sem LOS e `seeTime ≤ −60`, apenas `stopUsingItem`. Caso contrário, quando carga ≥ `attackInterval`, chama primeiro `stopUsingItem` e depois `RangedAttackMob.performRangedAttack(target, BowItem.getPowerForTime(carga))`, gravando cooldown = `attackInterval`. O mesmo intervalo parametriza **limiar de carga e espera entre cargas**, não cadência isolada de um tiro a cada N ticks.

**Início de uso:** fora do uso, o cooldown é pré-decrementado; quando ≤0, com LOS e `seeTime ≥ 0`, inicia uso na main hand. O cooldown não é diminuído no ramo de uso. Um disparo pode ocorrer sem LOS atual enquanto `seeTime > −60`. A conversão carga→força usa `BowItem.getPowerForTime`, inclusive quando a arma elegível é crossbow; este goal não implementa o pipeline vanilla de carregamento de crossbow.

**Fronteira de dano:** o goal não cria projétil nem calcula dano, velocidade balística, dispersão, munição, durabilidade, encantamentos ou magia. Tudo isso pertence à implementação do mob em `performRangedAttack`. A chamada é tentativa de disparo, sem retorno de hit/aceitação. Sem cast/mana/recast próprios; spell barrage e single-use são outros goals.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Construtor | `(mob, speedMod, attackInterval, attackRadius)`; sem clamp local nesta classe. |
| Estado inicial | cooldown **−1**, `seeTime` **0**, flags **MOVE + LOOK**. |
| Callers | prioridade **3**, speed **1,0**, intervalo `attackInterval` do perfil, raio **15,0**. |
| Elegibilidade de arma | `Items.BOW` ou `Items.CROSSBOW` via `isHolding`; início de uso em `MAIN_HAND`. |
| `seeTime` | integrador saturado **[−60, 60]**; +1 com LOS, −1 sem LOS, sem reset nas transições. |
| Perseguição | `moveTo(target, speedMod)` se distância² > raio² e `tickCount % 5 == 0`; `stop()` dentro do raio. |
| Olhar | limites **30°/30°** ao target. |
| Carga/disparo | dispara quando carga ≥ `attackInterval`; força = `BowItem.getPowerForTime(carga)`; cooldown = `attackInterval`. |
| `stop()` | redefine somente `seeTime=0` e `attackCooldown=−1`. |

Os contadores são avaliações de `tick` do goal; a classe não declara `requiresUpdateEveryTick`. O contador de carga pertence ao mob. Não converter em segundos, DPS ou cadência efetiva sem QA.

## 5. Grafo técnico e consumidores

Cadeia: perfil `attackInterval` → `registerArchetypeGoals` → `UniversalRangedGoal` (prioridade 3) → `RangedAttackMob.performRangedAttack(target, força)` → mob host → projétil/dano vanilla. Callers confirmados no dump completo: `DemonArcherEntity` e `HumanArcherEntity`. A `tick` consome target/LOS do mob e escreve navegação/uso de item; a resolução final de dano e owner é do host. Nenhum consumidor Black Arcana na `main`.

## 6. Autoria, estado e persistência

Acolyte detém o goal e a política de perseguição/carga; o mob detém target, LOS, `getTicksUsingItem` e `performRangedAttack`; vanilla detém projétil/dano. `stop` redefine apenas `seeTime` e `attackCooldown`, não chama `stopUsingItem`, não cancela navegação nem limpa target; `tick` com target nulo retorna sem cancelar item. Campos não têm NBT/serializer/packet próprios; cooldown e visão reiniciam com nova instância. Nenhum callback local de hit, dano ou cancelamento confirmado; uso de item é estado Minecraft/mob.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite |
|---|---|
| Identidade / gates | IA da entidade; sem spell unlock. RPG Skill Tree só recebe progressão por fronteiras confirmadas. |
| Targeting / proteção | Target/LOS do mob; raio 15 nos archers regula perseguição. Claims/friendly fire pertencem à entidade/projétil/host. |
| Dano / cura / atributos | Delegados a `performRangedAttack` e projétil. Não somar dano nem conceder Mastery por início de carga/release; cura N/A local. |
| Custos / mana / munição | N/A mana local; munição/durabilidade delegados ao mob. Nenhum débito BA adicional. |
| Cooldown / carga / recast | Integra duas fases com o mesmo intervalo e integrador de LOS. Hook seguro para alteração não verificado; recast mágico N/A local. |
| Movimento / animação | MOVE/LOOK, perseguição a cada quinto `tickCount`, olhar 30/30 e uso de item. Eventos animados dos archers pertencem ao mob; Epic Fight não testado. |
| Persistência / rede | Sem estado serializado ou pacote próprio. Uso de item é estado Minecraft/mob; reload e multiplayer pendentes. |
| Mundo / callbacks / liquidação | Não altera blocos diretamente; efeitos do projétil são delegados. `WorldEffectPolicy` BA não intercepta automaticamente; nenhum callback de sucesso/exactly-once. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

R1–R7 resolvidos no dump SHA-exato; verificação cruzada de **27 checagens bytecode**, 0 falhas, no [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3. A segunda leitura confirmou `seeTime` saturado −60…60, raio 15 só na perseguição e uso do mesmo intervalo para carga e espera. Callers confirmados por varredura das 93 classes.

`NOT_TESTED`: bow/crossbow e armas customizadas em cada mão, munição, troca de equipamento durante carga, target nulo/morto, `stop` durante uso, LOS oscilante, disparo além do raio, cadência real, persistência após unload/restart, dano/owner do projétil, multiplayer e animações. Nenhuma alteração runtime, adapter ou certificação foi promovida nesta ficha.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Goal sem registry; +0 magias próprias; classe no dump SHA-exato. | [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Elegibilidade de arma, integrador de LOS, navegação, carga e disparo lidos em bytecode. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Cooldown −1, flags, speed 1,0, raio 15,0, seeTime −60…60, intervalo duplo em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Target/LOS do mob; raio limita perseguição, não disparo; sem AOE própria. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | N/A: mana/custo/munição delegados; nenhum custo de XP/perk local. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (AI) → mob host (projétil) → vanilla (dano). | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode SHA-exato; cadência/dano reais e QA físico pendentes. | [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3–5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
