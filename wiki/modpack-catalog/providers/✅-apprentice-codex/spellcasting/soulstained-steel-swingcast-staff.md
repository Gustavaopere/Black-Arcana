# Soulstained Steel Swingcast Staff

**Cajado mágico · `ItemRegistry.<clinit>` @2653** · `apprenticecodex:soulstained_steel_swingcast_staff`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Com Malum, solicita até três lâminas mágicas por ataque, com custo ligado à recuperação de carga e ao saldo de mana.

## Ativação e consumidores

No [fluxo de ataque compartilhado](copper-swingcast-staff.md#entrada-compartilhada-e-epic-fight), o servidor resolve a mão e a stack do jogador. `AttackcastRingAttackTrigger.tryTriggerAttack` exige `MagicData` fora de conjuração e `getAttackStrengthScale(0.5) > 0.9` salvo dispensa de carga. A tentativa do item precede os anéis equipados. `SoulstainedSteelSwingcastStaff.canTriggerSpellOnSwing` depende de Malum carregado e mão principal com o próprio cajado. `tryTriggerSpellOnSwing` revalida a mão, o jogador servidor, a carga quando exigida, o intervalo mínimo (@44) e `MagicData`. Calcula o custo (@66) e chama `MalumMnemonicBladeBridge.fire` (@110) se houver ao menos uma lâmina. A ponte recusa ausência de Malum ou `LinkageError`. O uso secundário em `AbstractRightClickMagicWeaponItem.use` só segue na mão principal sem prioridade da outra mão. Tenta a seleção de `SpellSelectionManager` com a origem dela, independentemente da ação de ataque. `SoulstainedSteelSwingcastStaffMeleeEvent` usa `LivingDamageEvent.Pre` positivo de ataque direto do jogador com o cajado na mão principal (tipo `PLAYER_ATTACK` ou mensagem `player`) para som e partículas, sem aplicar uma segunda parcela de dano.

## Parâmetros e custos

Comum, pilha 1, encantabilidade 16. Modificadores de mão principal +2 de dano, −2,4 de velocidade e +3 por `ADD_VALUE` se `lodestone:magic_damage` estiver registrado. `manaCostPerBlade` vem do servidor, padrão 15 em [0, 10000]. Base não positiva ou não finita dá custo zero. Caso contrário, `c = base / max(0,01, CHARGE_RECOVERY_RATE)` com taxa ausente ou não finita tratada como 1. Para `instabuild` ou custo zero, N = 3. Para saldo finito positivo e c positivo, `N = min(3, floor(mana / c))`, senão zero. O total exibido para a sequência cheia é `ceil(3c − 10⁻⁹)`. O débito real com piso zero é `N × c` após sucesso da ponte, exceto `instabuild`. N/A para cooldown de magia inscrita, pois essa rota não usa `ISpellContainer`.

**Fronteira Malum 1.8.2.** `MalumMnemonicBladeBridgeImpl.fire` (@31) chama `HexStaffItem.fireProjectile` com `MNEMONIC_HEX_STAFF` para cada índice i de 0 até N − 1. O JAR de [Malum](https://cdn.modrinth.com/data/jgzwYsAN/versions/BIbVs1fo/malum-1.21.1-1.8.2.jar), SHA-1 `7bea3f874f186a17ad3e271df145c179e81c2a1d`, permite conferir os consumidores com `javap -p -c -classpath "$MALUM" com.sammy.malum.common.item.curiosities.weapons.staff.HexStaffItem com.sammy.malum.registry.common.entity.MalumEntities com.sammy.malum.common.entity.bolt.HexBoltEntity com.sammy.malum.common.entity.bolt.AbstractBoltProjectileEntity`.

- `fireProjectile` cria `malum:hex_bolt` na posição de `getProjectileSpawnPos` com os dois argumentos 0,5. `setData` (@83) registra owner, dano mágico atual de Lodestone e atraso de 3i ticks. `shootFromRotation` (@109) recebe as rotações do jogador, ajuste vertical `−(3 + i)`, velocidade inicial `3 + 0,5i` e imprecisão 0. `MalumEntities.lambda$static$25` define dimensões 1,25 × 1,25. A chamada de inserção @115 descarta o booleano.
- Sem gravidade, `getMaxAge` 40, `getPickRadius` 4. O atraso pausa o tick de movimento. `canHitEntity` exclui o próprio dono e outros `AbstractBoltProjectileEntity` antes do teste herdado. Com `OATH_OF_THE_OVERKEEN_EYE`, `homeIn` busca vivos visíveis, não aliados, diferentes do dono na caixa inflada em 50 e escolhe o maior produto escalar entre direções normalizadas. Abandona se o próximo passo se afastar ou o alinhamento for negativo. A interpolação vetorial usa `0,1 × max(0,6, 2 × alinhamento)` rumo à meia altura do alvo.
- No servidor fora do atraso e do desaparecimento, `onHitEntity` exige owner `LivingEntity`, zera `invulnerableTime` da vítima, solicita `VOODOO` com projétil, owner e `magicDamage` em `hurt` (@86). Se aceito em `LivingEntity`, segue o efeito de impacto e desaparecimento. Contato com bloco também dispara desaparecimento. O valor pedido não garante dano líquido.

## Autoria e ciclo de vida

Sucesso da ponte registra uso e reserva `gameTime + 7` por `ServerPlayer` em `WeakHashMap`, sem cooldown global do item. As chamadas de criação são imediatas e os atrasos individuais. `DATA_SPAWN_DELAY` e `DATA_FADING_AWAY` sincronizam estado. Ao entrar em desaparecimento a idade passa a 30, com descarte na idade 40. O NBT de Malum inclui `magicDamage`, `isHoming`, `age`, `spawnDelay` e `fadingAway`. O tick normal que atinge 40 inicia desaparecimento se ainda ativo.

## Contrato de integração

Uma perk de eficiência teria de distinguir o custo fracionário de `resolveManaCost`, a exibição arredondada e o limite de três. Para Mastery correlacionar UUID do dono e ação aprovada com os projéteis, separando inserção e dano aceito. A ponte não confirma sucessos individuais. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[SoulstainedSteelSwingcastStaff](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SoulstainedSteelSwingcastStaff.java) · `1c1cdce9d6f87397` · [SoulstainedSteelSwingcastStaffServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/SoulstainedSteelSwingcastStaffServerConfig.java) · `4c6eb2a8b6d588be` · [SoulstainedSteelSwingcastStaffMeleeEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/swingstaff/SoulstainedSteelSwingcastStaffMeleeEvent.java) · `694bc8b4062b754f` · [MalumMnemonicBladeBridge](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/malum/MalumMnemonicBladeBridge.java) · `1654c655adc748f1` · [MalumMnemonicBladeBridgeImpl](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/malum/MalumMnemonicBladeBridgeImpl.java) · `ce255a759feceebf` · [AbstractRightClickMagicWeaponItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/AbstractRightClickMagicWeaponItem.java) · `31565f4ef54157d1`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.swingstaff.SoulstainedSteelSwingcastStaff`

**NÃO VERIFICADO em jogo.** Conferir saldo um pouco abaixo de 15, 30 e 45, duas taxas de recuperação, intervalo de sete ticks, inserção recusada, recarga da entidade e seleção com e sem Geas.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
