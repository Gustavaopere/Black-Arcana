# Charm of Monarch Bond

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Distribui cura excedente a aliados vinculados ao jogador e repõe munição de torretas vazias.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `MONARCH_BOND_CHARM` → `apprenticecodex:monarch_bond_charm`. Encaixe declarado em `data/curios/tags/item/charm.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

No servidor, `SpellHealEvent` exige portador como alvo. `LivingDamageEvent.Post` HIGHEST exige portador na origem de `SpellDamageSource` com roubo de vida positivo. `SpellOnCastEvent` de Greater Heal verifica portador conjurador. A reposição independe desses eventos e roda por `curioTick` a cada 20 ticks do portador.

## Efeitos e parâmetros

Busca seres vivos no mesmo nível, caixa do portador inflada em 32 blocos e distância² ≤ 1024. Exclui o portador e exige dono reconhecido por `SummonManager` ou UUID de combate correspondente via `MonarchBondHealingTarget` (por exemplo Healing Bloom, Auto Turret, Companion Trunk e Field Overseer). Ordena por distância², depois UUID.

A solicitação H é a cura do evento ou `lifestealPercent × newDamage`. Distribui apenas `H − max(0, vida máxima − vida atual)` positivo. Para cada alvo reserva o menor entre saldo e déficit, pede `heal` e debita a reserva mesmo se a cura for recusada. A transferência visual requer aumento real. Greater Heal pede todo o déficit de cada alvo sem orçamento de excedente. Não há consumo adicional de mana nessa distribuição.

A reposição usa a mesma geometria e ordem para [Auto Turret](../evocation/auto-turret.md) viva do dono com zero munição. `tryRestock` revalida dono e necessidade, exige `MagicData` e mana + 0,0001 ≥ custo salvo (custo da magia no nível de criação dividido por 4 em inteiros). Pede débito com piso zero e envia `SyncManaPacket`, restaura a contagem inicial e põe `discardDelayTick = −1`. Não mede o débito efetivo antes da restauração.

## Autoria, estado e rede

O dono é o jogador, mesmo com cura concedida por terceiro. Orçamento é local ao evento. Munição e descarte pertencem à entidade da torreta, com contagem sincronizada. O acessório não persiste uma fila de aliados nem busca noutra dimensão.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [MonarchBondHealingEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/monarchbondcharm/MonarchBondHealingEvents.java) — `onSpellHeal(SpellHealEvent)` @0–33, `onSpellLifesteal(LivingDamageEvent$Post)` @0–67, `onGreaterHealCast(SpellOnCastEvent)` @0–53.
- [MonarchBondHealing](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/monarchbondcharm/MonarchBondHealing.java) — `distributeOverflow(ServerPlayer, float)` @0–149, `findTargets(ServerPlayer)` @0–65, `healAll(ServerPlayer)` @0–82.
- [MonarchBondAutoRestock](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/monarchbondcharm/MonarchBondAutoRestock.java) — `tick(ServerPlayer)` @0–162.
- [AutoTurret](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/autoturret/AutoTurret.java) — `getRestockManaCost(int)` @0–7.
- [AutoTurretEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/autoturret/AutoTurretEntity.java) — `tryRestock(ServerPlayer)` @0–188.

## Interoperabilidade e validação

Os eventos de cura e dano são reais. Uma perk de raio afetaria curas e reposição se ambos os filtros mudassem. Mastery deve correlacionar origem, portador e alvo por aumento efetivo ou reposição aceita, evitando somar partículas e tentativas. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, confrontar alvos equidistantes, cura cancelada, vida cheia, torretas de dois donos e mana para uma só reposição.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
