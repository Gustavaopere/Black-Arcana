# Mana Maneuver Gear

**Interpretação funcional** — Usa mana para saltar junto a paredes e reduzir dano de queda. Ao descer encostado, controla a velocidade vertical gratuitamente.

## Identidade e recorte

O título é o nome oficial em `assets/apprenticecodex/lang/en_us.json`. Acessório Curios `apprenticecodex:mana_maneuver_gear` do Apprentice's Codex (#038), registrado em [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) por `MANA_MANEUVER_GEAR` (`<clinit>`, JVM 1508). A distribuição inclui `data/curios/tags/item/feet.json` e `data/apprenticecodex/recipe/mana_maneuver_gear.json`. O pacote declara Curios API 9.6.1+1.21.1 e Iron's Spells ’n Spellbooks 3.16.4.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · Apprentice's Codex 1.0.1.1 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Contato e salto

O acessório unitário admite equipar pelo uso. No cliente, `ManaManeuverGearClientInputEvent` observa `ClientTickEvent.Pre`. Pressionar salto no ar com o Curio e sem tela envia `ClientManaManeuverGearJumpPacket` sem vetor. Pressionar no chão bloqueia o pedido até soltar. Remoção do equipamento, tela aberta ou ausência de jogador ou mundo limpam as teclas memorizadas.

O handler encaminha o remetente ao [gerenciador](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manamaneuvergear/ManaManeuverGearManager.java). `tryWallJump(ServerPlayer)` recusa espectador, passageiro, jogador no chão, sem item, sobre escalável ou no bloco de andaime. Criativo e permissão de voo não dispensam o teste de mana. [isTouchingWall(Entity)](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manamaneuvergear/ManaManeuverGearMovement.java) exige colisão via `!level.noCollision` na caixa do corpo expandida 0,001 bloco em cada face X/Z e encolhida 0,001 em cada face Y. A verificação é geométrica, sem tag de parede.

O servidor aceita no máximo um salto por UUID e `gameTime`. Requer `MagicData` e `mana + 0,0001 ≥ custo`. Em `Items.ManaManeuverGear`, `manaCostPerJump=10` admite inteiros de 0 a 10000. Insuficiência avisa na barra de ação. Com direção do olhar normalizada d (zero se norma quadrada abaixo de 0,000001), a velocidade em blocos/tick fica

`(vx + 0,4 dx, 0,4 + 0,2 max(0, dy), vz + 0,4 dz)`.

O servidor marca impulso, zera `fallDistance`, registra o salto, encerra a sequência de deslizamento e debita o custo positivo com piso zero. Envia ao titular `SyncManaPacket` após débito e `SyncManaManeuverGearJumpPacket` com o impulso para aplicação local. Sem outro cooldown, nível, concentração ou projétil próprio, N/A para essa ação de movimento.

## Deslizamento e mitigação

- `curioTick(SlotContext, ItemStack)` chama `tickWallSlide(ServerPlayer)` apenas no servidor para o primeiro Curio desse tipo por índice e identificador. Exige contato, equipamento, fora do chão, sem escalável nem andaime e `vy < 0`. Não repete os testes de passageiro e espectador do salto. Zera a distância de queda, preserva X/Z e ajusta `vy = max(vy, −0,12)` sem mana. Só uma correção de velocidade marca impulso e envia `SyncManaManeuverGearSlidePacket` com Y. Inicia os efeitos ao começar ou após lacuna maior que um tick.
- [ManaShieldCharmEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manashieldcharm/ManaShieldCharmEvents.java) resolve imunidades em `LivingIncomingDamageEvent` (HIGHEST e nova checagem em HIGH) antes do gasto. Considera a janela de invulnerabilidade do escudo, Mirage Avoidance, os dois blinks e o avanço elemental do manto. Em HIGH, [reduceFallDamage(LivingIncomingDamageEvent, ServerPlayer)](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manamaneuvergear/ManaManeuverGearDamageLogic.java) exige equipamento, `MagicData`, evento ativo, dano D positivo e tipo exato `DamageTypes.FALL`. Independe de ter deslizado.
- `manaPerDamage=5` vai de 0 a 10000, double convertido em float. Se a taxa r for zero, cancela tudo gratuitamente. Para r positiva e saldo M positivo, absorve `A = min(D, M/r)`, gasta `A × r` inclusive frações com piso de saldo zero e sincroniza. Sem saldo, deixa passar. Se `D − A ≤ 0,0001`, cancela. Caso contrário, altera o valor do evento. Somente o residual positivo e ativo segue ao [Mana Shield Charm](mana-shield-charm.md). Outros listeners e mitigação posterior determinam a perda final de vida. A origem do dano permanece a da queda.

## Estado e interoperabilidade

O gerenciador guarda os tempos de salto e deslizamento em mapas transitórios por UUID, limpos em morte e logout. A perda das condições encerra o deslizamento quando avaliado. Não há limpeza explícita por mudança de dimensão nem carga no stack. `FakePlayer` fica fora dos envios de sincronização de mana e movimento.

Curios e o evento de dano NeoForge são os pontos externos existentes. A fórmula do impulso e a taxa de absorção são observáveis. Uma perk hipotética de economia alteraria o saldo disponível ao escudo e o residual do mesmo evento. Mastery deve distinguir salto aceito (UUID e tick) de queda realmente mitigada (uma ocorrência por evento), sem repetir crédito por pacote, efeitos de deslizamento ou passagem pelo escudo.

O servidor do provider decide o efeito nativo. Uma integração futura deixaria a política com Black Arcana, a progressão com RPG Skill Tree e a apresentação com Enshrouded. Nenhuma alteração de runtime nesta ficha.

## Evidência e limites

Consulte a [classe do acessório](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manamaneuvergear/ManaManeuverGear.java), os [parâmetros declarados](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ManaManeuverGearServerConfig.java), os [hashes compartilhados](../EXACT-1.0.1.1-N2-EVIDENCE.json) e o [procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md). Para repetir a inspeção, execute `javap -classpath "$AC_JAR" -p -s -c jp.aquafactory.apprenticecodex.item.curios.manamaneuvergear.ManaManeuverGearManager`. Em `tryWallJump`, 148 aplica o impulso e 199 debita mana. Em `tickWallSlide`, 56 aplica a limitação. Na classe `ManaManeuverGearDamageLogic.reduceFallDamage`, 75 e 155 cancelam, 125 debita e 164 substitui o dano.

A fonte inclui [EquipmentGameTests de manobras](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/manamaneuvergear/EquipmentGameTests.java). Execução de GameTests, configuração efetiva, datapacks e resultado em sessão real — **NÃO VERIFICADO**. Na QA física, verificar bordas, andaimes, pedido duplicado no mesmo tick, contato a velocidade baixa e dano fracionário junto ao escudo.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
