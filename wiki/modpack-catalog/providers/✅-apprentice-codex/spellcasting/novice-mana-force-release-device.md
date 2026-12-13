# Mana Force Release Device — Novice, Adept e Master

**Conversão da reserva de mana em efeito de alvo único** · `apprenticecodex:novice_mana_force_release_device` · `apprenticecodex:adept_mana_force_release_device` · `apprenticecodex:master_mana_force_release_device`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Os três itens de `ItemRegistry` compartilham `ManaForceReleaseDevice` e diferem pelos parâmetros de `ManaForceReleaseTier`. A seleção e a aplicação ocorrem na conclusão da carga. A entidade luminosa representa o trajeto do efeito.

## Ativação e consumidores

`use(Level, Player, InteractionHand)` exige mão principal, ausência de cooldown, mana finita positiva ≥20% de `MAX_MANA` e, no servidor, ausência de cast ativo. Após iniciar, `onUseTick` interrompe se houver cast ou se a mana cair abaixo da exigência. Só a segunda condição impõe 40 ticks de cooldown nesta verificação. Soltar antecipadamente encerra a animação. Após **40 ticks**, `finishUsingItem` exige `ServerPlayer`, pilha idêntica na mão, saldo válido e nenhum cast. `fire` captura a mana corrente `m` e a zera @21, envia `SyncManaPacket` e aplica 40 ticks de cooldown antes de selecionar alvo. Não há dispensa explícita de mana por modo criativo neste método.

## Parâmetros e custos

| Variante | Alcance em blocos | Dano base da ação | Dano nominal de contato, durabilidade, encantabilidade |
|---|---:|---|---|
| Novice | 16 | `3 + min(m,C)/20 + max(0,m−C)/200`, C = 300 | 6, 250, 14 |
| Adept | 24 | `5 + min(m,C)/25 + max(0,m−C)/100`, C = 500 | 7, 1.561, 10 |
| Master | 24 | `5 + m/30` | 7, 2.031, 15 |

`C` configurável em 1…1.000.000. `damage` multiplica a base por `SPELL_POWER` e multiplicador do tier (padrão 1, 0…10.000) e converte para float. Em vivos aplica `2 − softCapFormula(r)`, com `r = SPELL_RESIST` e somente em Master `r = min(r, 1)`. Na API de Iron’s Spells 3.16.4, `io.redspace.ironsspellbooks.api.util.Utils.softCapFormula(double)` retorna o argumento até 1,5 e `2 − 0,25 / (r − 1)` acima. `CombatTools.applyUnscaledDamage` @223 usa `apprenticecodex:mana_force_release_device`, recuo padrão e sem reaplicar a resistência de escola. Vida efetivamente perdida depende da aceitação e mitigação.

`RaycastTools.raycastFromEyeWithAimAssist` @94 e @124 segue a visão dos olhos até o colisor de bloco ou limite, ignora fluidos e expande caixas em **0,5** por lado, repetindo com **2** só se não houver alvo. Escolhe a interseção válida mais próxima, exigindo ponto no alvo real em alcance, profundidade admissível e sem oclusão. Candidatos vivos, selecionáveis e não espectadores, partes resolvidas, inclusive End Crystal. `CombatTools` protege o jogador, passageiros comuns, entidades próprias, aliados e PvP vetado. N/A para área coletiva ou múltiplos impactos.

Contato usa aditivos de dano nominal menos 1 e velocidade −3. `postHurtEnemy` pede um ponto de desgaste. Reparação com Arcane Essence.

## Autoria e ciclo de vida

O jogador origina o dano. `apprenticecodex:mana_force_release_bolt` de 0,25 × 0,25 pode ser inserida @314 desde os olhos +0,55 à frente e −0,22 em Y. `ShockBoltEntity.setup` guarda destino, duração visual de 10 ticks, semente e indicação de encontro com entidade. Descarte ao alcançar a duração. Mesmo sem entidade atingida, `fire` contabiliza uso e solicita um ponto de desgaste @355. Não há carga de mana persistente própria do dispositivo.

## Contrato de integração

`ManaForceReleaseTier.baseDamage` e `resistanceMultiplier` permitem localizar as diferenças entre variantes. Alterações de alcance ou curva seriam hipóteses. Para Mastery use o resultado do dano por ativação e jogador, evitando premiar a animação, a estatística ou o esvaziamento do saldo como acerto. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ManaForceReleaseDevice](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/manaforcereleasedevice/ManaForceReleaseDevice.java) · `7b3061569d6c3371` · [ManaForceReleaseTier](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/manaforcereleasedevice/ManaForceReleaseTier.java) · `90931557079a75e7` · [ManaForceReleaseDeviceServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ManaForceReleaseDeviceServerConfig.java) · `e5391a611fa6afde` · [ManaForceReleaseBolt](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/manaforcereleasedevice/ManaForceReleaseBolt.java) · `007be3f7d7a7b59c` · [ShockBoltEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/shock/ShockBoltEntity.java) · `239d4197bfdc6881` · [RaycastTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/RaycastTools.java) · `e605d162a1050fca` · [CombatTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/CombatTools.java) · `f292b25c085ba664` · [EntityRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/EntityRegistry.java) · `ce6f522d9ddc9f0c` · [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) · `c1ffe791d657174b`

- `data/apprenticecodex/damage_type/mana_force_release_device.json` · SHA-256 `13823f0a9003df959bea59b7c127ac0276610db8af7e1a48f1254627c12dc720`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.manaforcereleasedevice.ManaForceReleaseDevice`

**NÃO VERIFICADO em jogo.** Conferir o limite de 20%, perda de mana no último tick, alcance com cobertura parcial, resistência acima de 1,5, dano rejeitado e ausência de alvo.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
