# Spell-Charged Greatsword

**Equipamento mágico com carga por feitiço** · `apprenticecodex:spellcharged_greatsword`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Converte tempos declarados de magia em carga, conserva o patamar alcançado até esgotar a reserva e permite trocá-la por uma janela temporária de alcance e varredura.

## Ativação e consumidores

`ItemRegistry.SPELLCHARGED_GREATSWORD` @2483 → `SpellchargedGreatsword`. `SpellchargedGreatswordChargeEvent.onSpellCast(SpellOnCastEvent)` observa em `LOWEST` um `ServerPlayer` com o item na principal. `shouldRecordCast` ignora magia nula ou sentinela. Recast ativo só renova a carência da carga existente. Para uma magia contínua que coincida com a execução ativa em `MagicData` por ID, nível e fonte, a primeira chave adiciona carga e as repetições apenas renovam a carência. A chave inclui UUID, ID, nível, fonte e slot de cast. Sem coincidência ativa o caminho normal é adicionar carga, inclusive para magia de tipo contínuo.

`onSpellCast` calcula @102 e tenta adicionar @105 ou renova @129. Cada ramo tratado reassenta uma cópia na principal @141 e transmite alterações do menu. `addCharge` retorna se o nível aumentou, o que controla o som. Uma soma positiva dentro do mesmo nível também pode alterar a stack. Nenhum acerto de alvo é requisito do listener.

`use` só inicia pela mão principal fora da sobrecarga com nível ≥ 2. `onUseTick` @46 congela a perda enquanto a condição se mantém. `releaseUsing` @76 verifica novamente o nível e ativa após segurar ao menos 20 ticks, calculados como `72.000 − tempo restante`. Soltar antes não converte. `startOvercharge` @17 zera a carga e inicia 200 ticks no nível 2 ou 600 ticks no 3. Durante esse estado não há nova soma nem renovação. A ação não contém segundo débito de mana, cooldown ou projétil próprio. Os custos originais são da magia produtora.

## Parâmetros e custos

`computeChargeGainTicks(AbstractSpell,int)` lê `getCastTime(nível)` @15 e `getSpellCooldown()` @19. Iron’s 3.16.4 converte `COOLDOWN_IN_SECONDS × 20` para inteiro por `d2i` @17. São entradas em ticks, sem leitura do tempo de espera residual do jogador. Para `B = min(200, max(0,tempo) + max(0,recarga))`, ganha `B/2` até B = 40 inclusive e B acima disso. B de 39, 40 e 41 rende 19,5, 20 e 41. Guarda em double e limita a soma a 800.

`getEffectiveChargeTicks` calcula `clamp(carga gravada − 4 × max(0,agora − última carga − 100), 0, 800)` fora da sobrecarga. As promoções em `computeChargeLevel` acontecem com 200, 400 e 800. `getChargeLevel(stack,tempo)` mantém o nível gravado enquanto restar carga positiva. Uma reserva de 800 ainda tem nível 3 após 250 ticks sem atualização, com 200 restantes. Chega a zero em 300 ticks. A renovação grava a reserva efetiva e o instante atual.

`MagicItemAttributeEvent` usa `buildMainhandModifiers`. Com bases de jogador 1 e 4 e modificadores de mão principal +7 e −2,9, os padrões de `SpellchargedGreatswordServerConfig` produzem os seguintes totais antes de outros fatores. Sobrecarga escolhe a própria linha e substitui os bônus de nível.

| Estado | Dano de ataque | Velocidade | Alcance adicional de entidade em blocos | Níveis extras de Sweeping Edge |
|---|---:|---:|---:|---:|
| Sem patamar | 8 | 1,1 | 0,5 | 1 |
| Nível 1 | 10 | 1,1 | 0,5 | 1 |
| Nível 2 | 12 | 0,9 | 0,5 | 1 |
| Nível 3 | 16 | 0,6 | 0,5 | 1 |
| Sobrecarga | 8 | 1,3 | 1 | 3 |

Bônus de dano e velocidade admitem −100 a 1.000, alcance 0 a 100 e níveis extras inteiros 0 a 100. `EnchantmentHelperMixin` soma o bônus b ao consultar Sweeping Edge. Na principal também acrescenta a `SWEEPING_DAMAGE_RATIO` a diferença `f(n+b) − f(n)`, com nível armazenado n e `f(x)=x/(x+1)` para x positivo e 0 nos demais casos. `getSweepHitBox` normalmente delega à superclasse. Em sobrecarga expande a caixa do alvo em (3, 0,25, 3) blocos @36. O filtro final de vítimas, tipo de dano e aceitação do ataque dependem do caminho de combate.

Epic Fight 21.17.3.1 usa `apprenticecodex:spellcharged_greatsword` com negação 30, impacto 5 e `max_strikes=5`. `EpicFightSpellchargedGreatswordCompat` deriva o conjunto de duas mãos de `greatsword_2h` com `SWORD_MASTER` e `SWEEPING_EDGE`. Em sobrecarga na principal, `EpicFightLivingEntityPatchMixin` intercepta o retorno de `getColliderMatching` e solicita `MultiOBBCollider(3, 0.5, 0.8, 1.5, 0, 0, −1.5)`. No tick posterior do servidor, se houver patch com essa habilidade inata e máximo positivo, `refillSweepingEdgeCharge` sincroniza sua carga até o máximo quando abaixo dele. Essa pilha do Epic Fight é diferente da reserva de 800.

Better Combat está ausente da modlist. Seus dados condicionais de duas mãos declaram `upswing=0,5`, alcance adicional 0,75 e três ataques horizontal, frontal e vertical com multiplicadores 0,75, 1 e 1,25 e ângulos 150°, 0° e 150°. `BetterCombatWeaponRegistryMixin` pode selecionar o perfil carregado em sobrecarga, caso registrado, com alcance adicional 1,25 e dois horizontais a 180° e multiplicador 1.

## Autoria e ciclo de vida

Uma unidade por stack, durabilidade 2.031, encantabilidade 22 e reparo por `ARCANE_INGOT` do Iron’s. Em `CUSTOM_DATA` o prefixo `SpellchargedGreatsword` identifica `ChargeTicks`, `LastChargeGameTime`, `ChargeLevel` e os campos `Overcharge…` de ativação, máximo, término, saldo e início do fade. O saldo com instante final é `max(0, ceil(fim − agora))`, senão usa o saldo salvo. Métodos sem tempo explícito consultam o relógio do Overworld e na falta dele recorrem ao estado salvo. `sanitizePersistentGameTimes` corrige inícios futuros e limita um fim anômalo a agora mais o máximo gravado limitado a 600, ou 600 sem máximo positivo. `inventoryTick` limpa carga esgotada no servidor e encerra a sobrecarga vencida. O fade visual de 20 ticks não estende seus atributos.

`ItemTossEvent` remove ambos os estados. O mapa transitório de casts contínuos é limpo em `PlayerTickEvent.Post` quando cessa a correspondência, no logout e ao mudar de dimensão. Essa limpeza não apaga por si os componentes da stack. [Mana Transcription](../eldritch/mana-transcription.md) pode comparar a stack ignorando a variação da carga. O uso e a liberação também podem rodar localmente. A confirmação de inventário do servidor deve prevalecer.

## Contrato de integração

Separar ganho, promoção, uso e acerto. Uma perk de duração afetaria o fim persistido e os consumidores do estado. Uma de carga precisa distinguir a chave contínua do resultado de `addCharge`. Não repetir Mastery por pulso, som, varredura ou reposição da habilidade Epic Fight. O evento do Iron’s é observável. O ajuste de atributos e os mixins internos não constituem permissão de escrita externa. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[SpellchargedGreatsword](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellchargedgreatsword/SpellchargedGreatsword.java) · `5c7b688b996839ff` · [SpellchargedGreatswordChargeEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellchargedgreatsword/SpellchargedGreatswordChargeEvent.java) · `52692c85aa8d6833` · [SpellchargedGreatswordServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/SpellchargedGreatswordServerConfig.java) · `5d4df536d974dcdc` · [MagicItemAttributeEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/MagicItemAttributeEvent.java) · `c24facbd056a1320` · [EnchantmentHelperMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/EnchantmentHelperMixin.java) · `b50822c8e5c8cb2a` · [SpellchargedGreatswordEpicFightEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellchargedgreatsword/SpellchargedGreatswordEpicFightEvents.java) · `edcdfd8676ca62b9` · [EpicFightSpellchargedGreatswordCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/epicfight/EpicFightSpellchargedGreatswordCompat.java) · `9730bdc87c6e81e5` · [EpicFightLivingEntityPatchMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/EpicFightLivingEntityPatchMixin.java) · `1a9b6d7ef48574c5` · [BetterCombatWeaponRegistryMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/BetterCombatWeaponRegistryMixin.java) · `a65ef4a92aed1fbf` · [PersistentGameTimeSanitizer](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/PersistentGameTimeSanitizer.java) · `481d72f8eb9003ae`

- `data/apprenticecodex/recipe/spellcharged_greatsword.json` · SHA-256 `59376cd61f83f099f044855087c4512120b3a86497cad34eb5d3d05fb1fc8ded`
- `data/apprenticecodex/capabilities/weapons/spellcharged_greatsword.json` · SHA-256 `d50d30053bc4eec436a0662551649a94d58b45aebc7d04f25d2d1a9390ba27e0`
- `data/apprenticecodex/weapon_attributes/spellcharged_greatsword.json` · SHA-256 `3929b5c5f58669271d0cc08c6b516a6ae82d56617b8a5ddccedbd8cef75c8a92`
- `data/apprenticecodex/weapon_attributes/spellcharged_greatsword_charged.json` · SHA-256 `a20adfaf0cf37167e2a50ac47e455b23b858d3d58addae6bbf93924ee133273e`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.spellchargedgreatsword.SpellchargedGreatsword`

**NÃO VERIFICADO em jogo.** Conferir casts de 40 e 41 ticks, recast e emissão contínua sem MagicData correspondente, consumo nos ticks 19 e 20, expiração, descarte, relog, troca de dimensão, varredura e habilidade inata em multiplayer. O JAR permite conferir os valores e chamadas. A ativação conjunta dos mixins e a aplicação física final exigem teste.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
