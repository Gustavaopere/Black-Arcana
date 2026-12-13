# Twin Bladed Channeling Staff

**Cajado de canalização e propulsão** · `apprenticecodex:charged_twin_blade_staff`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Na mão principal, o jogador pode prender uma magia ao ponto de impacto. Riptide muda o uso para deslocamento do próprio jogador. O nome vem de `en_us.json`.

## Ativação e consumidores

`ItemRegistry.CHARGED_TWIN_BLADE_STAFF` → `use(Level,Player,InteractionHand)` inicia até 72.000 ticks, recusando a outra mão. `releaseUsing` trata primeiro a manutenção, ignora carga menor que 10 ticks e prioriza Riptide > 0. Sem Riptide, só o servidor testa saldo e paga. No bytecode de `releaseUsing`, `spendThrowMana` @80 antecede `capture` @104 e `shootFromRotation` @160. O retorno de `addFreshEntity` @166 é descartado. A cópia do item conserva o original.

Com Channeling, `ChargedTwinBladeStaffSpellPayload.capture` exige seleção válida e `RemoteOwnerCastRules.checkImbue` para `CHARGED_TWIN_BLADE_STAFF_IMPACT`. Guarda ID, nível resolvido por `getLevelFor`, origem e slot. Recusa produz carga vazia. Ao acertar bloco ou entidade, `finishImpact` @202 encaminha o impacto ao [serviço de cast remoto](../systems/remote-owner-cast.md) se resolver um `ServerPlayer`. O retorno positivo de `hurt` só condiciona o pós-ataque. `tryCastAtImpact` exige spell reconstruído, usa o mesmo custo e filtros do serviço, adiciona cooldown `WEAPON_IMBUE_WITH_LONG_CAST_EXTENSION` no sucesso simples e registra sessão contínua por até 100 ticks com âncora fixa, chave `charged_twin_blade_staff_impact` e política `WEAPON_IMBUE`.

## Parâmetros e custos

- Modificadores da mão principal em `buildMainhandModifiers` de +10 dano e −3 velocidade aditivos, +0,10 à base de poder mágico. A variante lançada pede dano `trident` com base **11** passada a `EnchantmentHelper.modifyDamage` e autoria do dono ou da entidade lançada se ele faltar. O custo inicial padrão em mana é `100 / (1 + Loyalty)` em ponto flutuante. Só a dica arredonda para cima. `instabuild` dispensa o gasto do item.
- `apprenticecodex:charged_twin_blade_staff_thrown` mede 0,25 × 0,25. Nasce nos olhos −0,1 em Y, potência 2,5 e imprecisão 1. Movimento seguido por arrasto 0,99 e Y −0,05 por tick. `tickCount > 400` encerra o voo. `ProjectileUtil`, `super.canHitEntity` e `CombatTools.isValidCombatTarget` aceitam vivos e End Crystal, resolvem partes e protegem espectador, emissor, passageiros do mesmo veículo, criaturas próprias e aliados conforme PvP e fogo amigo. `EventHooks.onProjectileImpact` pode vetar. A posição usa interseção com caixa expandida em 0,3 e recuo 0,01 ou normal do bloco ×0,05. A direção prioriza a trajetória das últimas quatro posições, distância² 0,01…256 e produto normalizado ≥ −0,25 com a direção inicial válida. Alternativas em ordem são direção inicial, movimento e olhar.
- `handleRiptideRelease` usa 50 de mana, impulso na mirada `3 × (1 + nível) / 4`, `startAutoSpinAttack(20, 8, stack)` e elevação 1,1999999 se no chão. Reusar durante o giro com a mesma pilha ativa manutenção. `ChargedTwinBladeStaffRiptide.tick` interpola a velocidade com fator 0,2 rumo a `(12 + 4 × nível) / 20` blocos/tick, renova o giro por dois ticks e cobra 20 de mana após os 20 iniciais e a cada 10 seguintes. As três bases de custo aceitam inteiros de 0 a 2³¹−1. Não há exigência local de chuva. N/A para área e dano próprios da magia remota, definidos pela seleção.

## Autoria e ciclo de vida

`WeaponStack`, `SpellPayload` (nível mínimo 1), `OwnerUuid`, `InitialForward`, `Impacted`, `ImpactTick` e `MaxFlight` são gravados. Posição de impacto fixa e descarte após diferença de 100 ticks desde o impacto. O histórico de voo não é persistido. A predição de bloco no cliente cede ao estado sincronizado. O giro mantém estado em memória, sincroniza `SyncChargedStaffRiptidePacket` e `SyncManaPacket` e termina ao soltar manutenção, ficar sem saldo ou interromper o giro. Troca de pilha, morte, saída e mudança de dimensão limpam o estado. Servidor compara referência da pilha, cliente compara item e componentes.

## Contrato de integração

O evento de impacto e as consultas de custo são pontos distintos para analisar perks de mobilidade ou canalização. São hipóteses. Para Mastery, distinguir tentativa, colisão e cast aceito por dono e entidade. Não premiar novamente por tick de sessão. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ChargedTwinBladeStaff](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/chargedtwinbladestaff/ChargedTwinBladeStaff.java) · `c26577d8c529be6c` · [ChargedTwinBladeStaffRiptide](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/chargedtwinbladestaff/ChargedTwinBladeStaffRiptide.java) · `6a9e4da86d68484c` · [ChargedTwinBladeStaffSpellPayload](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/chargedtwinbladestaff/ChargedTwinBladeStaffSpellPayload.java) · `894129d4b65989c5` · [ChargedTwinBladeStaffThrownEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/entity/ChargedTwinBladeStaffThrownEntity.java) · `5f13f0328fb15055` · [ChargedTwinBladeStaffSpellCastManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/chargedtwinbladestaff/ChargedTwinBladeStaffSpellCastManager.java) · `cccbd7f69d108099` · [ChargedTwinBladeStaffServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ChargedTwinBladeStaffServerConfig.java) · `766efae58d0a9061` · [EntityRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/EntityRegistry.java) · `ce6f522d9ddc9f0c` · [CombatTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/CombatTools.java) · `f292b25c085ba664` · [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) · `c1ffe791d657174b`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.chargedtwinbladestaff.ChargedTwinBladeStaff`

**NÃO VERIFICADO em jogo.** Comparar cargas 9/10, Loyalty fracionária, impacto cancelado, alvo protegido, inserção recusada, reentrada do chunk e saldo na primeira cobrança de manutenção.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
