# Damage Multipliers · escala por caminho de dano

**Sistema compartilhado · chave documental** · `apprenticecodex:damage_multipliers`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Tabela do servidor que fornece coeficientes aos consumidores explícitos. Uma magia pode produzir vários tipos de impacto e nem todo efeito lê a tabela.

## Ativação e consumidores

`DamageMultiplierServerConfig.define` percorre `DamageMultiplierKey.values()` na seção `DamageMultipliers`, uma configuração por chave. `ApprenticeCodexServerConfig.damageMultiplier` encaminha a leitura. `value` chama `floatValue` @17 sobre o double de configuração. Em `ArcaneBeam.getDamage` a multiplicação acontece sobre `1 + P/100` antes da carga. Em `ArcaneBlast` aplica-se à parcela `P/10`. A ficha de cada consumidor delimita o ponto de aplicação.

## Parâmetros e custos

As 55 entradas usam padrão 1,0 e faixa de 0,1 a 10,0 inclusive. A unidade é um fator adimensional. Para base 8, 0,1 pede 0,8 e 10 pede 80, antes dos demais fatores. Para localizar uma entrada use o membro do enum e a chave de configuração correspondente.

| Membro | Chave |
|---|---|
| `SKY_EDGE` | `skyEdge` |
| `ARCANE_BLAST` | `arcaneBlast` |
| `ARCHER_MULTIPLE` | `archerMultiple` |
| `BREACHING_ENEMY` | `breachingEnemy` |
| `ARCANE_BEAM` | `arcaneBeam` |
| `BULLET_STREAM` | `bulletStream` |
| `HIGANBANA` | `higanbana` |
| `WORLD_FLATTER` | `worldFlatter` |
| `FLY_SWATTER` | `flySwatter` |
| `COMPOUND_PHIAL` | `compoundPhial` |
| `COMMENCE_FIRE` | `commenceFire` |
| `PHALANX_CHARGE` | `phalanxCharge` |
| `SLASH_BLADE` | `slashBlade` |
| `THERMAL_PROCESS` | `thermalProcess` |
| `MANTIS_LEAP` | `mantisLeap` |
| `FEATHER_RUSH` | `featherRush` |
| `TINY_LUMBERJACK` | `tinyLumberjack` |
| `MOON_LIGHT` | `moonLight` |
| `QUICK_ARMS` | `quickArms` |
| `MANA_CHARGE` | `manaCharge` |
| `PRECISION_JACK` | `precisionJack` |
| `GRIND_RUNNER` | `grindRunner` |
| `MANA_SLASH` | `manaSlash` |
| `AUTO_TURRET` | `autoTurret` |
| `ILLUMINATE_STELLAR` | `illuminateStellar` |
| `UNITE_LUNA` | `uniteLuna` |
| `HEALING_BLOOM` | `healingBloom` |
| `SHOCK` | `shock` |
| `SILENT_ASSASSIN` | `silentAssassin` |
| `TIRO_VOLLEY` | `tiroVolley` |
| `MAGIC_SPEAR` | `magicSpear` |
| `FROST_RUNE` | `frostRune` |
| `MYSTIC_SHIELD` | `mysticShield` |
| `BOUND_SWORD` | `boundSword` |
| `INSCRIBE_ICE` | `inscribeIce` |
| `HEAVENLY_FIST` | `heavenlyFist` |
| `LETHAL_ASSAULT` | `lethalAssault` |
| `DUAL_ACROBAT` | `dualAcrobat` |
| `ARTISAN_SMASH` | `artisanSmash` |
| `ANCHOR_BLINK` | `anchorBlink` |
| `TOTEM_OF_PERMAFROST` | `totemOfPermafrost` |
| `FIELD_OVERSEER` | `fieldOverseer` |
| `SERVANT_GAZE` | `servantGaze` |
| `FUJIN` | `fujin` |
| `COMBUSTION_JET` | `combustionJet` |
| `BLOOD_BRAND` | `bloodBrand` |
| `SHIDEN` | `shiden` |
| `CATCH_FLAME` | `catchFlame` |
| `THERMAL_SLICE` | `thermalSlice` |
| `LIGHTNING_ARROW` | `lightningArrow` |
| `BLOODY_ARROW` | `bloodyArrow` |
| `SACRED_ARROW` | `sacredArrow` |
| `LUNAR_AIM` | `lunarAim` |
| `ECHO_ARROW` | `echoArrow` |
| `LOCK_ON_RAY` | `lockOnRay` |

## Autoria e ciclo de vida

A definição é comum ao servidor. A escolha da vítima, distância, origem, custos, cooldown e duração permanecem nos consumidores. A tabela não dispara golpes ou projéteis. Os valores ativos do mundo não foram lidos.

## Contrato de integração

Separar alterações globais e modificadores por jogador. Observar o coeficiente uma vez por parcela. Alterar a configuração afetaria outros usuários. Não atribuir Mastery pelo getter ou inferir dano líquido pela chamada. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[DamageMultiplierKey](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/DamageMultiplierKey.java) · `97efe73e22febeb0` · [DamageMultiplierServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/DamageMultiplierServerConfig.java) · `6a8da623b2d4de23` · [ApprenticeCodexServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/ApprenticeCodexServerConfig.java) · `5418155fcf5def07` · [ArcaneBeam](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/arcanebeam/ArcaneBeam.java) · `775ed9875f097983` · [ArcaneBlast](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/arcaneblast/ArcaneBlast.java) · `a099fe9d04c05aff`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.config.DamageMultiplierKey`

**NÃO VERIFICADO em jogo.** Confirmar extremos, recarga do servidor, disparos simultâneos e divergências entre tooltip, pedido e dano resolvido.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
