# WarriorMeleeGoal — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classe: `net.raptorzizi.acolyte.entity.goals.WarriorMeleeGoal<T extends AbstractSpellCastingMob & IAnimatedAttacker>`
- Superclass: Iron's `GenericAnimatedWarlockAttackGoal<T>`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Goal de IA melee com animações do host, sem registry ID e sem magia própria; **+0 magias Acolyte**. Magias auxiliares dos warriors são goals separados e continuam Iron's-owned. Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`; nenhum corpo de método, disassembly ou asset reproduzido.

Evidências W1–W5 apontam classe, método/descriptor e PC no `javap -p -c -s -constants` do JAR SHA-exato; os fatos não reproduzem implementação ou animações.

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| W1 | `<init>(Lio/redspace/ironsspellbooks/entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob;FII)V` | 0–7 delega mob, speed convertido float→double (`f2d`) e dois inteiros ao construtor host `(PathfinderMob,double,int,int)` |
| W2 | `tick()V` | 0–35 escolhe moveset por `mainHand.item instanceof AxeItem`; 36–37 chama tick do host; 40–42 grava `wantsToMelee=true` |
| W3 | `doMovement(D)V` | 0–30 target ausente/dead-or-dying para navegação; 31–45 olha target; 48–59 compara argumento com `meleeRange()²` (`fmul`, `dcmpl`); 62–113 persegue ou para |
| W4 | `doSpellAction()V` | PC 0 retorna, sem ação local |
| W5 | `<clinit>()V` | 0–79 cria lista SWORD; 82–147 cria lista AXE usando `AttackAnimationData(int,String,int[])` |

## 2. Ativação, causalidade e condições

Human Warrior e Demon Warrior constroem este goal em `registerArchetypeGoals()V`, PCs 115–169. Com `A=selectedProfile.attackInterval`, calculam **a=A/2** por divisão inteira Java e **b=a+10**. Passam speed **1,0**, limites **a,b**, configuram `setComboChance(0,3F)`, repetem **a,b** em `setMeleeAttackInverval` (grafia publicada), ajustam `setMeleeMovespeedModifier(1,3F)` e registram prioridade **3**. Os métodos de configuração pertencem ao host; probabilidade efetiva, seleção temporal e combo final dependem de sua implementação. Ver [Human Warrior](../entities/human-warrior.md) e [Demon Warrior](../entities/demon-warrior.md).

O construtor desta classe não define dano, atributo de ataque, reach, alvo ou timers adicionais; transmite os argumentos à superclass Iron's. `canUse`, continuação, `start`/`stop`, cooldowns, janela do hit, seleção de combo, DamageSource e liquidação de dano são **herdados**, não redefinidos aqui. Valores de atributo/arma das entidades constam nas fichas delas; não substituir dano final por um valor do moveset.

## 3. Efeitos primários e secundários

**Seleção de moveset (por `tick`):** `AxeItem na mão principal` seleciona AXE; qualquer outra classe de item, inclusive mão vazia, seleciona SWORD. Não se exige `SwordItem`. A escolha é refeita antes do `tick` do host, permitindo troca de moveset conforme equipamento. Após o retorno do host, marca `wantsToMelee=true`; a ordem é parte do contrato. [W2]

**Navegação (`doMovement(double)`):** usa o campo `target` herdado. Target nulo ou `isDeadOrDying()` provoca `navigation.stop()` e retorno. Caso válido, olha o target (`setLookAt(Entity)`) e lê **`meleeRange()` herdado**; compara o argumento recebido com o quadrado desse alcance (`fmul` + `dcmpl`). **Não há alcance numérico fixo nesta classe**; o significado do argumento é contrato do caller host. Acima do limiar, solicita `navigation.moveTo(target, meleeMoveSpeedModifier)` somente quando `mob.tickCount % 5 == 0` (`iconst_5`/`irem`); dentro/inclusive no limiar para a navegação. Nos dois callers o modificador configurado é **1,3**. Sem teste local de LOS, colisão, equipe, dono, claim ou proteção — filtros, seleção de target e hit efetivo dependem da entidade e superclass. [W3]

**Supressão de spell local:** `doSpellAction()` retorna sem ação; suprime apenas este ponto virtual do goal host, **não desliga todo casting da entidade**. Os warriors também registram `SpellBarrageGoal` e `SingleUseSpellGoal` quando os perfis os fornecem. [W4]

**Listas estáticas de animação (W5):** argumentos exatos ao API `AttackAnimationData(int,String,int[])`, não provas de FPS visual, número de hits aceitos, multiplicador de dano ou segundos. A interpretação, despacho e consumo dos marcadores pertencem ao goal/animação Iron's no host em uso. Nenhum asset de animação foi copiado.

| Lista | Identificador de animação host | Inteiro temporal | Marcadores inteiros | PC de W5 |
|---|---|---:|---|---|
| SWORD | `simple_sword_lunge_stab` | 8 | `[6]` | 0–16 |
| SWORD | `simple_sword_stab_alternate` | 10 | `[8]` | 19–35 |
| SWORD | `simple_sword_horizontal_cross_swipe` | 10 | `[8]` | 38–54 |
| SWORD | `simple_sword_downstrike` | 20 | `[16]` | 57–73 |
| AXE | `simple_sword_downstrike` | 20 | `[16]` | 82–98 |
| AXE | `simple_sword_horizontal_cross_swipe` | 10 | `[8]` | 101–117 |
| AXE | `sword_slash_stab` | 38 | `[13,33]` | 120–141 |

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Construtor | `(AbstractSpellCastingMob, float speed, int, int)` → delegação `(PathfinderMob, double=speed via f2d, int, int)` à superclass. |
| Callers | prioridade **3**; `a=A/2` (divisão inteira), `b=a+10`, `A=selectedProfile.attackInterval`; speed **1,0**; `setComboChance(0,3F)`; `setMeleeAttackInverval(a,b)`; `setMeleeMovespeedModifier(1,3F)`. |
| Moveset | `instanceof AxeItem` na `MAIN_HAND` → AXE; caso contrário SWORD. |
| Alcance de perseguição | Argumento de `doMovement` comparado a **`meleeRange()²`**; sem valor numérico fixo local. |
| Perseguição | `navigation.moveTo` quando argumento > `meleeRange()²` **e** `tickCount % 5 == 0`; `stop()` dentro/inclusive. |
| Movimentos | **1,3** configurado nos dois callers via `setMeleeMovespeedModifier`. |
| Animações | sete entradas `AttackAnimationData`; SWORD `8/[6]`, `10/[8]`, `10/[8]`, `20/[16]`; AXE `20/[16]`, `10/[8]`, `38/[13,33]`. |
| Combate | Dano, cooldown, janela de hit, combo efetivo e DamageSource **herdados** do host; nenhum valor numérico local. |

Os valores são lidos do bytecode ou argumentos ao host; não são dano confirmado, FPS, cadência ou hook seguro.

## 5. Grafo técnico e consumidores

Cadeia: perfil `attackInterval` → `registerArchetypeGoals` (Human/Demon Warrior) → `WarriorMeleeGoal` (prioridade 3) → `setMoveset` / overrides → superclass Iron's `GenericAnimatedWarlockAttackGoal` → dano/animação do host → vanilla. Callers confirmados no dump completo das 93 classes: `DemonWarriorEntity` e `HumanWarriorEntity`. A seleção de moveset consome a mão principal do mob; a navegação consome `target`/`meleeRange`/`tickCount`. Consumidores finais são o goal host e a entidade; nenhum consumidor Black Arcana existe na `main`.

## 6. Autoria, estado e persistência

Acolyte detém a seleção de moveset por equipamento, a lógica de navegação em `doMovement`, a supressão de `doSpellAction` e as listas estáticas; Iron's detém a superclass, `meleeRange`, cooldowns, combo e consumo das animações; vanilla detém dano/projétil final. Campos herdados: `mob`, `target`, `meleeMoveSpeedModifier`, `wantsToMelee`; listas estáticas `SWORD_MOVESET`/`AXE_MOVESET` criadas em `<clinit>`. A classe não redefine `canUse`, `canContinueToUse`, `start`, `stop`, save/load, packet ou callback de dano; não declara NBT/serializer próprios. Não inferir persistência de combo/timer a partir das listas estáticas: elas são definições de moveset, não estado de combate salvo. Restart/unload, reset de cooldown e autoria de ataque dependem dos goals/entidade do host. A autoridade lógica cliente/servidor não é checada localmente.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / RPG Skill Tree | Goal não é habilidade aprendível; +0 magias Acolyte. Perks/Mastery/gates ficam no RPG Skill Tree somente após fronteiras de ataque confirmadas. |
| Targeting / proteção | Acolyte decide a navegação ao target herdado. Validação de alcance/hit, friendly fire e claims precisa de prova no host. `WorldEffectPolicy` BA não é veto comprovado deste melee. |
| Dano / atributos / cura | Fórmula e retorno de dano são do host/entidade/arma. Não tratar marcador de animação como dano confirmado; cura N/A local. |
| Custos / cast / mana | N/A local; `doSpellAction` vazio é somente este ponto virtual. Custos de goals mágicos separados (SpellBarrage, SingleUse) continuam no host. |
| Cooldown / combo / recast | Argumentos `a,b` e combo 0,3 configurados pelos warriors; sem confirmação de distribuição/duração física. Recast mágico N/A local; hook mutador seguro não verificado. |
| Movimento / animação | Moveset depende da classe do item na main hand; navegação 1,3 nos callers. Host controla consumo dos marcadores. Epic Fight/GeckoLib/multiplayer não testados. |
| Persistência / rede | Sem serializer próprio; goals/entidade host determinam resets. Não escrever campos herdados por reflexão. |
| Eventos / Mastery / liquidação | Nenhum callback próprio de hit concluído. Black Arcana não cria segundo melee/proc nem premia Mastery por tick ou animação. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

W1–W5 resolvidos no dump SHA-exato; verificação cruzada de **27 checagens bytecode**, 0 falhas, no [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3. A segunda leitura crítica confirmou construtor `f2d`→superclass, `instanceof AxeItem`, `meleeRange²` com `fmul`/`dcmpl`, perseguição a cada quinto `tickCount`, `doSpellAction` vazio e sete `AttackAnimationData` (SWORD `8/[6]`, `10/[8]`, `10/[8]`, `20/[16]`; AXE `20/[16]`, `10/[8]`, `38/[13,33]`). Callers confirmados por varredura das 93 classes.

`NOT_TESTED`: host exato, reach efetivo, atributo/arma, hits dos sete registros, mudança entre AxeItem/outras armas durante combo, cadência e cooldown, targets inválidos, LOS/claims, unload/restart, multiplayer e coexistência de casting auxiliar com melee/animações/Epic Fight. Nenhuma alteração runtime, adapter ou certificação de hook foi promovida nesta ficha.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Goal sem registry; +0 magias; superclass Iron's no dump SHA-exato. | [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | Seleção de moveset, `doMovement` e `doSpellAction` vazio lidos em bytecode; demais pontos herdados. | Esta ficha, seções 2–3 |
| Parâmetros e escala | `a=A/2`, `b=a+10`, combo 0,3, speed 1,0/1,3, `meleeRange²`, sete animações em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Target herdado; alcance do host (`meleeRange²`), sem valor local fixo; sem AOE própria. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | N/A: mana/custo/cooldown no host; nenhum custo de XP/perk local. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (moveset/navegação) → Iron's (superclass) → vanilla (dano). | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode SHA-exato; dano/animação reais e QA físico pendentes. | [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3–5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
