# Magi-Engineer's Leg Exoskeleton

**Interpretação funcional** — Eleva a distância segura de queda do portador e, quando Magitech está disponível, usa mana para um salto aéreo ou uma passada acelerada.

## Identidade e recorte

O título é o nome oficial em `assets/apprenticecodex/lang/en_us.json`. Acessório Curios `apprenticecodex:magi_engineers_leg_exoskeleton` do Apprentice's Codex (#038), registrado em [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) por `MAGI_ENGINEERS_LEG_EXOSKELETON` (`<clinit>`, JVM 1712). A distribuição inclui `data/curios/tags/item/feet.json` e `data/apprenticecodex/recipe/magi_engineers_leg_exoskeleton.json`. O pacote declara Curios API 9.6.1+1.21.1 e Iron's Spells ’n Spellbooks 3.16.4.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · Apprentice's Codex 1.0.1.1 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Bônus e disponibilidade

O item unitário admite equipar pelo uso. Em `getAttributeModifiers(SlotContext, ResourceLocation, ItemStack)`, cada slot acrescenta `+5` blocos a `Attributes.SAFE_FALL_DISTANCE` por `ADD_VALUE`, com o ID do slot seguido de `/exoskeleton_safe_fall`. O bônus soma-se aos modificadores herdados e acompanha o equipamento. A consulta não exige Magitech.

A receita `magitech:infusion` usa `apprenticecodex:mana_thruster` como base. A condição `neoforge:mod_loaded`, a aba criativa e o método `available()` exigem o ID `magitech`, ausente da modlist consultada. Assim, o registro e modificador são auditáveis, mas a aquisição por essa receita e as ações abaixo são condicionais. A trajetória base de Magitech está fora do pacote declarado.

## Do comando ao efeito aceito

[ExoskeletonClientEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/client/ExoskeletonClientEvents.java) compara as teclas de Magitech a cada `ClientTickEvent.Post` sem tela aberta. O chão vale se detectado no pré-tick ou após a atualização. Correr e começar a pressionar `LONG_JUMP` prioriza `GROUND_STRIDER` no chão ou `AIR_STRIDER` fora dele. Caso contrário, começar a pressionar `DOUBLE_JUMP` no ar seleciona `LIFTER`. Não consome o clique das botas externas.

Cliente e servidor verificam o Curio equipado e `ExoskeletonMovement.disabled`. Ficam impedidos espectador, morto, passageiro, jogador com `instabuild`, `mayfly` ou `flying`, sobre escalável, dentro de água ou bolhas ou nadando. Apenas Strider consulta o cooldown do item. `Items.MagiEngineersLegExoskeleton` cobra a cada ação, inclusive a primeira, `lifterManaCost=15` ou `striderManaCost=20`, ambos inteiros de 0 a 2147483647. Zero é gratuito. Não há limite próprio de saltos. Alvo externo, dano, potência de feitiço e área são N/A para o deslocamento do portador.

1. O cliente exige saldo disponível `max(0, mana inteira sincronizada − soma das reservas)`, reserva por sequência crescente, simula a ação e envia `ClientExoskeletonJumpPacket(long, ExoskeletonAction)`.
2. O handler exige `ServerPlayer` real, excluindo `FakePlayer`. [ExoskeletonMovement.accept(ServerPlayer, ExoskeletonAction)](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/magiengineerslegexoskeleton/ExoskeletonMovement.java) confere disponibilidade, bloqueios, equipamento, cooldown e mana real ≥ custo. Aceita a escolha de ação do cliente sem recalcular chão ou corrida. O número de sequência serve à resposta, sem deduplicação nesse método.
3. A [ponte](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/magitech/ExoskeletonMagitechBridge.java) passa jogador, índice zero e stack novo do exoesqueleto a `AetherLifterItem.doubleJump` ou `FlamglideStriderItem.longJump`. Strider grava `fallDistance = −5`. No ar preserva as velocidades X/Z resultantes e substitui Y por `0,4 + 0,2 × olhar.y`, de 0,2 a 0,6 bloco/tick. O [mixin condicional](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/MagitechExoskeletonCooldownMixin.java) troca a duração solicitada em `ItemCooldowns.addCooldown` para 12 ticks apenas neste item dentro de `longJump`. Após a chamada, o servidor grava `max(0, mana − custo)` em `MagicData` e confirma, sem aferir a distância efetiva.

## Estado e rede

A resposta `ExoskeletonJumpAckPacket` devolve sequência e mana truncada para inteiro mesmo em recusa. Sequência pendente libera todas as reservas até ela e atualiza o saldo local. Resposta desconhecida é ignorada. O fluxo não desfaz por si a predição recusada. Só uma ação aceita envia `ExoskeletonJumpEffectPacket` aos observadores. O cliente remoto reproduz a ação no outro jogador e remove ali o cooldown de Strider antes de reaplicar.

Troca de jogador ou mundo e logout limpam entradas e reservas transitórias, preservando a numeração. `ExoskeletonConfigSyncEvents` sincroniza os custos em login, respawn, troca de dimensão e carga ou reload da configuração do mod. Logout restaura os padrões locais. Não há carga persistente no exoesqueleto.

## Interoperabilidade

As extensões reais são modificadores Curios, eventos de tick e a ponte condicional com Magitech. A aceitação e o setter de mana são pontos observáveis. Um desconto hipotético teria de alcançar reserva local, sincronização e débito no servidor. Mastery deveria contar uma aceitação por sessão, jogador e sequência validada, excluindo predição, resposta e reprodução remota. O mixin nativo não autoriza outra intervenção.

O servidor do provider decide o efeito nativo. Uma integração futura deixaria a política com Black Arcana, a progressão com RPG Skill Tree e a apresentação com Enshrouded. Nenhuma alteração de runtime nesta ficha.

## Evidência e limites

Consulte a [classe do acessório](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/magiengineerslegexoskeleton/MagiEngineersLegExoskeleton.java), os [parâmetros declarados](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/MagiEngineersLegExoskeletonServerConfig.java), os [hashes compartilhados](../EXACT-1.0.1.1-N2-EVIDENCE.json) e o [procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md). Para repetir a inspeção, execute `javap -classpath "$AC_JAR" -p -s -c jp.aquafactory.apprenticecodex.item.curios.magiengineerslegexoskeleton.ExoskeletonMovement`. Em `accept`, 42 consulta cooldown, 80 chama `apply` e 95 grava a mana.

A fonte inclui [ExoskeletonGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/magiengineerslegexoskeleton/ExoskeletonGameTests.java). Execução de GameTests, configuração efetiva, datapacks e resultado em sessão real — **NÃO VERIFICADO**. Na QA física, confirmar remoção independente do bônus e a indisponibilidade sem Magitech. Com o complemento, medir a trajetória das três ações, entradas simultâneas, cooldown e recusa com latência.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
