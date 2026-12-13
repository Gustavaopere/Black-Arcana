# Mana Thruster

**Interpretação funcional** — Impulsiona o portador enquanto mantém o salto iniciado no ar. Em nado e voo planado, a propulsão acompanha a direção do olhar.

## Identidade e recorte

O título é o nome oficial em `assets/apprenticecodex/lang/en_us.json`. Acessório Curios `apprenticecodex:mana_thruster` do Apprentice's Codex (#038), registrado em [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) por `MANA_THRUSTER` (`<clinit>`, JVM 1491). A distribuição inclui `data/curios/tags/item/feet.json` e `data/apprenticecodex/recipe/mana_thruster.json`. O pacote declara Curios API 9.6.1+1.21.1 e Iron's Spells ’n Spellbooks 3.16.4.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · Apprentice's Codex 1.0.1.1 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Pedido de propulsão e validação

O acessório unitário permite equipar pelo uso. [ManaThrusterClientInputEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/client/ManaThrusterClientInputEvent.java) observa início do salto em `ClientTickEvent.Pre` e confirma em `Post`. Com o item equipado e sem tela, uma nova pressão fora do chão ativa o pedido. Se a tecla já veio pressionada do chão ou do estado bloqueado, exige soltura. Soltar, aterrissar, abrir tela ou perder o equipamento interrompe o envio ativo. Perder jogador ou mundo reinicia o estado local sem pacote.

`ClientManaThrusterInputPacket(boolean, float, float)` leva estado e eixos lateral e frontal. Cada eixo ativo finito é limitado a [−1, 1], enquanto valor não finito ou inativo vira zero. O cliente reenvia a direção se algum eixo diferir do último em mais de 0,0001. O handler enfileira `setJumpInput` apenas para `ServerPlayer` fora de espectador. Esse método guarda a entrada por UUID. A verificação de equipamento ocorre no tick, depois do pedido.

[ManaThrusterContext.isDisabled(Player)](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manathruster/ManaThrusterContext.java) impede espectador, morto, `instabuild`, `mayfly`, `flying`, jogador sobre escalável ou passageiro. Um pedido ativo no chão ou em contexto impedido limpa o estado e solicita interrupção ao cliente. Em `ICurioItem.curioTick(SlotContext, ItemStack)`, somente a primeira cópia equipada por identificador e índice avança no servidor. [tickEquippedPlayer(ServerPlayer)](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manathruster/ManaThrusterFlightManager.java) exige estado ativo, revalida chão e bloqueios e exige `MagicData` e `mana + 0,0001 ≥ custo`. A falta desses recursos desativa entrada e eixos e pede que o cliente aguarde a próxima soltura.

## Movimento, custo e limites

Em [ManaThrusterMovement.applyThrust(Entity, float, float)](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manathruster/ManaThrusterMovement.java), a velocidade é em blocos/tick e a aceleração é aplicada por tick.

- **Modo comum** — vertical `vy' = min(vy + 0,16, 0,55)`. Para lateral L, frontal F e yaw θ em radianos, a direção horizontal é `(L cos θ − F sen θ, F cos θ + L sen θ)` com módulo limitado a 1. Se ambos os eixos estiverem em módulo abaixo de 0,0001 ou a direção tiver norma quadrada menor que 0,000001, preserva X/Z sem impor teto. Caso contrário soma `0,045 × direção` a X/Z e limita o módulo resultante a 0,34.
- **Planando ou nadando** — `isFallFlying` ou `isSwimming` ativa `v' = v + 0,08 × olhar normalizado`, com teto de 1,5 no módulo tridimensional. Olhar de norma quadrada menor que 0,000001 encerra apenas o cálculo de velocidade.
- Quando altera o vetor, marca `hasImpulse` e `hurtMarked`. Mesmo no retorno por olhar degenerado, o gerenciador zera `fallDistance`, paga e reproduz os efeitos. Não altera permissões de voo. Alvo externo, dano, nível de feitiço, custo inicial e cooldown são N/A nesta propulsão contínua.

`Items.ManaThruster.manaCostPerTick` tem padrão 7,5 e intervalo 0–10000 (double lido como float), equivalente a 150 de mana por segundo nominal no padrão. Cada tick aceito cobra o valor positivo depois do impulso, com piso de saldo zero e `SyncManaPacket`. O modo gratuito ainda requer `MagicData` no servidor. O som começa no primeiro tick e se repete após pelo menos 10 ticks. As partículas por tick são visuais.

## Estado, sincronização e interoperabilidade

`STATES` guarda entrada, eixos e tempo do som em memória. Desativar a tecla zera a entrada. Chão, contexto impedido, desequipar, morte e logout removem o registro. Não há carga persistente, timeout próprio ou remoção explícita do mapa em mudança de dimensão. `ManaThrusterConfigSyncEvents` envia o custo em login, respawn, dimensão e carga ou reload da configuração de servidor. Logout restaura o padrão local.

O cliente antecipa movimento e distância de queda se a taxa for zero, se faltar `MagicData` local ou se enxergar saldo suficiente. `SyncManaThrusterActivePacket(false)` corta a previsão e exige soltura. Os envios de mana e inativação pulam `FakePlayer`. A predição não comprova a cobrança.

O tick Curios e os eventos de cliente são APIs existentes. O gerenciador e o cálculo de velocidade oferecem pontos de observação. Uma perk hipotética de autonomia exigiria coerência entre custo no servidor e previsão. Mastery poderia registrar o início de uma sequência efetiva por portador, sem repetir por tick, mudança de eixo, pacote ou efeito visual.

O servidor do provider decide o efeito nativo. Uma integração futura deixaria a política com Black Arcana, a progressão com RPG Skill Tree e a apresentação com Enshrouded. Nenhuma alteração de runtime nesta ficha.

## Evidência e limites

Consulte a [classe do acessório](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manathruster/ManaThruster.java), os [parâmetros declarados](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ManaThrusterServerConfig.java), os [hashes compartilhados](../EXACT-1.0.1.1-N2-EVIDENCE.json) e o [procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md). Para repetir a inspeção, execute `javap -classpath "$AC_JAR" -p -s -c jp.aquafactory.apprenticecodex.item.curios.manathruster.ManaThrusterFlightManager`. Em `tickEquippedPlayer`, JVM 98 aplica o impulso e 123 chama `MagicData.setMana(float)`.

A fonte inclui [EquipmentGameTests do propulsor](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/manathruster/EquipmentGameTests.java). Execução de GameTests, configuração efetiva, datapacks e resultado em sessão real — **NÃO VERIFICADO**. Na QA física, comparar os dois modos com e sem entrada, insuficiência de mana sob latência, troca de dimensão, remoção de uma entre duas cópias e alteração do custo com o impulso ativo.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
