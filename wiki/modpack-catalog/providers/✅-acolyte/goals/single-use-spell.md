# SingleUseSpellGoal — Acolyte 1.0.3

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Acolyte** (`acolyte`)
- Versão: `1.0.3` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `acolyte-1.0.3.jar`, 621837 bytes, SHA-1 `ad0abc821f3f8a6573ac19a50970fc1bc46b4275`, SHA-256 `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256`
- Proveniência: mesmo SHA-1/SHA-256 do publisher; comparação com o JAR físico registrada em [dossiê §1](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) (evidência suplementar; gate canônico `installed_artifact_identity=NOT_VERIFIED`)
- Classe: `net.raptorzizi.acolyte.entity.goals.SingleUseSpellGoal`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

Goal de IA, sem registry ID, item ou identidade de magia própria. Classe `net.raptorzizi.acolyte.entity.goals.SingleUseSpellGoal`, superclass Minecraft `Goal`. Acolyte agenda uma tentativa de magia do host; **Iron's mantém a propriedade da magia e o delta semântico Acolyte é +0**.

Publisher: CurseForge `1534642 / 8098233`, Modrinth `S1u5j9dB / r0BSsxdc`; o conflito publisher ARR / TOML MIT permanece sem inferir licença. Nenhum corpo de método, disassembly ou asset é reproduzido. Evidências S1–S4 são localizadores `classe → método + descriptor → PC` no `javap -p -c -s -constants` do JAR SHA-exato.

| Evidência | Método / descriptor | PC e fato observado |
|---|---|---|
| S1 | `<init>(Lio/redspace/ironsspellbooks/api/entity/IMagicEntity;Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;IIII)V` | 4–10 flags vazias; 13–44 exige `PathfinderMob`; 55–83 sorteia nível/delay; 86–102 fixa raio 20 e quadrado 400 |
| S2 | `canUse()Z` | 0–13 bloqueia single attack já usado; 14–43 captura target vivo; 44–57 bloqueia durante casting; 58–73 decrementa delay; 74–99 testa distância² ≤ 400 |
| S3 | `canContinueToUse()Z` | 0–1 retorna falso |
| S4 | `start()V` | 0–9 marca single attack usado; 10–25 orienta olhar 45°/45°; 28–40 chama `IMagicEntity.initiateCastSpell(AbstractSpell,int)` |

## 2. Ativação, causalidade e condições

O construtor recebe `(mob mágico, spell, nível mínimo, nível máximo, delay mínimo, delay máximo)` e exige que o primeiro argumento também seja `PathfinderMob`; caso contrário lança `IllegalStateException` (PCs 13–44). O nível é sorteado **uma vez na construção** por `Utils.random.nextIntBetweenInclusive(min,max)`; o delay inicial usa uma segunda chamada inclusiva ao mesmo RNG global do host. Não há clamps ou validação adicional dos limites nesta classe.

Os quatro callers diretos são Human/Demon Archer e Human/Demon Warrior. Em cada `registerArchetypeGoals()V` (PCs 65–114), adicionam o goal somente quando `selectedProfile.singleUseSpell` existe, na prioridade **2**, nível **1–1**, delay inclusivo **D…D+20**, com `D = selectedProfile.singleUseSpellDelay`. Não há uso direto nos dois Mage nem no Lieutenant no inventário das 93 classes. A identidade concreta da magia provém do perfil e continua Iron's-owned. Ver [Human Archer](../entities/human-archer.md), [Demon Archer](../entities/demon-archer.md), [Human Warrior](../entities/human-warrior.md) e [Demon Warrior](../entities/demon-warrior.md).

## 3. Efeitos primários e secundários

`canUse` consulta primeiro `getHasUsedSingleAttack()`. Caso falso, grava `mob.getTarget()` no campo local, exige target não nulo e `isAlive()`, e exige `!isCasting()`. **Só depois** decrementa o delay e avalia o raio. Consequências verificadas: tempo sem target vivo ou durante cast não consome o delay; tempo com target elegível, mesmo além de 20 blocos, consome; o contador não reinicia quando o target muda ou sai do raio; após zero pode continuar negativo em avaliações elegíveis fora do raio. O valor mede avaliações elegíveis de `canUse`, não um cooldown comprovadamente em segundos nem em todos os ticks físicos. A classe não redefine `requiresUpdateEveryTick`.

Não há teste local de linha de visão, equipe, dono, claim, tipo de dano, escola, imunidade ou posição de blocos; seleção e relações do target pertencem à entidade/host. `start` marca `setHasUsedSingleAttack(true)` **antes** de `initiateCastSpell`: o sinal significa consumo da oportunidade de IA, sem callback local de cast aceito, efeito aplicado ou dano confirmado. Não existe reset dessa flag nesta classe. `canContinueToUse=false` torna a execução pontual; a continuação do cast fica no `IMagicEntity`/host.

Mana, tempo de conjuração, spell cooldown, DamageSource, dano, cura, projéteis, efeitos, recast e cancelamento são **delegados ao spell/entidade Iron's**. O delay de IA não equivale ao cooldown da magia; não há custo de item/XP/emerald neste goal.

## 4. Parâmetros e fórmulas exatas

| Parâmetro | Valor verificado e limite |
|---|---|
| Flags | `EnumSet.noneOf` — nenhuma flag `MOVE`/`LOOK` adquirida, embora `start` altere o olhar. |
| Nível / delay iniciais | `nextIntBetweenInclusive(min,max)` aplicado uma vez cada na construção. |
| Raio | Fixo **20 blocos**; comparação inclusiva `distanceToSqr(target) ≤ 400` em `canUse`. Não demonstra alcance/splash/colisão da magia. |
| Callers | prioridade 2; nível 1–1; delay `[D, D+20]`, `D = singleUseSpellDelay` do perfil. |
| Olhar em `start` | limites **45°/45°**. |
| Execução | `canContinueToUse()` retorna `iconst_0`; `start` chama `initiateCastSpell(spell, nível)` uma vez por execução. |

Os valores são construídos no bytecode; não são garantia de cast aceito, dano ou custo efetivo.

## 5. Grafo técnico e consumidores

Cadeia: perfil `singleUseSpell` → `registerArchetypeGoals` → `SingleUseSpellGoal` (prioridade 2) → `IMagicEntity.initiateCastSpell(AbstractSpell,int)` → Iron's (spell/mana/cast) → dano/efeitos do host. Os quatro callers confirmados no dump completo são `DemonArcherEntity`, `DemonWarriorEntity`, `HumanArcherEntity` e `HumanWarriorEntity`. Não há consumidor Black Arcana na `main`; o goal não cria identify própria nem segundo despacho.

## 6. Autoria, estado e persistência

Acolyte detém o agendamento e o cálculo do delay/raio; Iron's detém spell, mana, cast e o campo de flag exposto por `IMagicEntity`; vanilla detém dano/projétil final. Campos locais: referências finais a mob/spell, nível final, raio e raio² finais, delay mutável e target mutável. Não declara serializer, NBT, packet, `stop`, callback de cancelamento, settlement ou retorno de sucesso. A persistência da flag, se houver, pertence ao implementador; reconstruir o goal cria novos sorteios de nível e delay.

## 7. Interoperabilidade e design de perks

| Eixo | Contrato observado e limite de integração |
|---|---|
| Identidade / progressão / gates | Goal não é magia aprendível. RPG Skill Tree controla perks/Mastery/gates somente por contratos verificados; não atribuir segunda identidade ao spell escolhido. |
| Targeting / proteção | Usa o target corrente e raio 20. Sem veto de proteção neste goal; `WorldEffectPolicy` BA não é interceptador demonstrado deste caminho. |
| Dano / cura / atributos | Delegados ao host; `start` não é hit nem cura confirmada. Não criar multiplicador ou segundo proc neste callback. |
| Custos / casting / mana | Delegados a Iron's. Não reservar/debitar mana adicional ao observar a chamada. |
| Delay / cooldown / recast | Só o delay local e a flag de single use estão provados. Alterar ambos ou o cooldown host exige hook seguro ainda não verificado. |
| Movimento / animação | Sem flags de exclusão; ajusta olhar 45/45. Navegação e animação de cast são da entidade/host; compatibilidade Epic Fight não testada. |
| Persistência / multiplayer | Sem NBT ou sincronização próprios. Reload e autoridade lógica precisam de QA do implementador. |
| Eventos / Mastery / exatamente uma liquidação | Uma chamada `initiateCastSpell` por execução, com flag marcada antes. Nenhum evento de conclusão ou garantia de exactly-once após reload. Não premiar Mastery por `canUse` ou pela flag. |

`mutating_hook=NOT_VERIFIED`, `runtime_dispatch=NOT_VERIFIED`, `mutation=NO_MUTATION`, `provider_universe_closed=false`.

## 8. Validação e pendências

S1–S4 resolvidos no dump SHA-exato; verificação cruzada de **27 checagens bytecode**, 0 falhas, no [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3. Callers confirmados por varredura das 93 classes. A segunda leitura crítica confirmou raio 20/400, delay inclusivo e `iconst_0` de continuação.

`NOT_TESTED`: cadência do scheduler, delay ao alternar target/casting/raio, target invalidado entre `canUse` e `start`, recusa/cancelamento do host após consumir a flag, save/reload, chunk unload, sincronização multiplayer, magia real do perfil e seu custo/sucesso no Iron's instalado. Nenhum adapter, alteração de runtime ou certificação de hook foi criado.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | Goal sem registry; +0 magias próprias; classe no dump SHA-exato. | [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §2–3 |
| Comportamento | `canUse`, flag de single use, `start` e continuação pontual lidos em bytecode. | Esta ficha, seções 2–3 |
| Parâmetros e escala | Nível/delay inclusivos, raio 20/400, prioridade 2, olhar 45/45 em §4. | Esta ficha, §4; [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Target vivo do host; raio 20 é elegibilidade, não alcance de spell; sem AOE. | Esta ficha, seções 2–4 |
| Custos e aprendizagem | N/A: mana/custo/cooldown no Iron's; nenhum custo de XP/perk local. | Esta ficha, §7 |
| Integração e autoridade | Acolyte (agendamento) → Iron's (spell) → host (dano). | Esta ficha, seções 5–7 |
| Grau de validação | Bytecode SHA-exato; cast real e QA físico pendentes. | [dossiê](../EXACT-1.0.3-GOALS-BYTECODE-CONTRACTS.md) §3–5 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.
