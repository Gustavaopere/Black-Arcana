# Brutal Rotating — apotheosis:brutal/rotating

## Identidade
Perfil de dados `rogue_spawners/brutal/rotating.json`, codec apotheosis:rogue_spawner; Apotheosis 8.9.0, fonte `7dd7cec26830074f1745529eb8f1f533092733d0`, SHA-1 físico anterior `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`. Blob `26054ebf1f882b7e9bca43a7394359bf731fc16e`. Modlist publicada indica 8.8.0; sem confirmação de equivalência binária nova.

## Comportamento
Geração por RogueSpawnerFeature.place(FeaturePlaceContext):boolean: dimensão em whitelist (stock overworld), teste random.nextFloat() <= success_chance 0.01, pedra BASE_STONE_OVERWORLD abaixo, ar acima e origem ar ou pedra. Registry ponderado (quality=0) seleciona perfil; place instala spawner, stats, spawnPotentials e sorteia nextSpawnData inicial. Baú abaixo, cover acima, vines nas laterais vazias. Não equivale a invocação do jogador. No ramo Apothic Spawners, PresetSpawnerStats.apply delega à registry de SpawnerStat; se tile incorreta não aplica stats, sem fallback automático; stat desconhecido/erro de codec é registrado. Sem Apothic Spawners, apenas seis campos vanilla numéricos são escritos.
Consumidor ApothSpawnerTile.SpawnerLogicExt.serverTick: exige ativação por jogador no alcance (salvo stat externo IGNORE_PLAYERS) e eventual redstone; decrementa atraso apenas quando ativado. Depois de atraso zero, tenta até spawn_count usando um SpawnData corrente para todo o ciclo. X/Z = centro + (U1−U2)*spawn_range; Y = origem + inteiro −1..1, salvo Pos explícita. Checa colisão, regras de spawn e limite próximo da classe Java em AABB do bloco inflada por spawn_range. Rejeições/quantidade real dependem dos gates, não throughput garantido. Se sucesso ou certos erros, delay() sorteia min_delay + nextInt(max_delay−min_delay) se max>min; caso contrário min_delay; novo potencial ponderado. PositionCheck e finalizeMobSpawnSpawner permanecem sob NeoForge. NBT com mais do que id não satisfaz shouldFinalize vanilla; evento ainda pode disparar.

## Parâmetros
Peso do perfil 10/170 no conjunto stock de nove perfis (probabilidade condicional 5.88%, não chance por chunk). Stats declarados:

| Stat | Valor |
|---|---:|
| apothic_spawners:max_delay | 400 |
| apothic_spawners:max_nearby_entities | 7 |
| apothic_spawners:min_delay | 180 |
| apothic_spawners:req_player_range | 12 |
| apothic_spawners:spawn_count | 3 |
| apothic_spawners:spawn_range | 5 |

Potenciais, dados exatos de efeito e modificadores:

- minecraft:zombie; peso 30; Health inicial 30; efeitos: minecraft:fire_resistance, amplifier 0, duração 10000000 ticks, visible=0, show_particles=0. Atributos declarados: minecraft:generic.movement_speed base 0.23, placebo:brutal_max_spd add_multiplied_total 0.15 (valor isolado 0.2645); minecraft:generic.attack_damage base 3, placebo:brutal_max_dmg add_multiplied_total 0.5 (valor isolado 4.5); minecraft:generic.max_health base 20, placebo:brutal_max_hp add_multiplied_total 0.5 (valor isolado 30).
- minecraft:husk; peso 20; Health inicial 30; efeitos: minecraft:fire_resistance, amplifier 0, duração 10000000 ticks, visible=0, show_particles=0. Atributos declarados: minecraft:generic.movement_speed base 0.23, placebo:brutal_max_spd add_multiplied_total 0.15 (valor isolado 0.2645); minecraft:generic.attack_damage base 3, placebo:brutal_max_dmg add_multiplied_total 0.5 (valor isolado 4.5); minecraft:generic.max_health base 20, placebo:brutal_max_hp add_multiplied_total 0.5 (valor isolado 30).
- minecraft:pillager; peso 10; Health inicial 36; mão principal minecraft:crossbow; efeitos: minecraft:fire_resistance, amplifier 0, duração 10000000 ticks, visible=0, show_particles=0. Atributos declarados: minecraft:generic.movement_speed base 0.35, placebo:brutal_max_spd add_multiplied_total 0.15 (valor isolado 0.4025); apothic_attributes:projectile_damage base 1, placebo:brutal_max_dmg add_multiplied_total 0.3 (valor isolado 1.3); minecraft:generic.max_health base 24, placebo:brutal_max_hp add_multiplied_total 0.5 (valor isolado 36).

Valores isolados de atributo são base*(1+modificador add_multiplied_total), antes de demais fontes, clamp e consumidores. Projectile_damage é multiplicador de dano de projétil do Apothic Attributes, não dano fixo de uma flecha. Os efeitos são níveis codificados zero-based: speed 0/1/2 corresponde I/II/III; duração 10.000.000 ticks, não infinita. Fire resistance protege do dano de fogo abrangido pelo efeito nativo, não todos os danos. Não declarar dano real de ataques, veneno, IA ou XP como efeito novo do perfil.

## Targeting e custos
Spawner de bloco; alvos de spawn são tipos do potencial, ativação pelo jogador dentro de req_player_range; sem ownership causal do jogador. Spawn_count é tentativas, max_nearby_entities é limite, spawn_range é parâmetro de posição/consulta, não raio de magia. Sem mana, charge, item consumido ou cooldown de cast; delays em ticks. Baú usa `apotheosis:chests/spawner_brutal` ou `apotheosis:chests/chest_valuable` quando sorteio <= spawnerValueChance (stock 0.11). Loot de baú não é drop garantido do mob.

## Integração e estado
`RogueSpawnerRegistry`, `RogueSpawner.place(WorldGenLevel,BlockPos,RandomSource):void`, `PresetSpawnerStats.apply(SpawnerBlockEntity):void`, `ApothicSpawnersCompat.applyStats`, spawnPotentials/nextSpawnData e BaseSpawnerAccessor. Persistência nativa da tile; Apothic Spawners guarda stats adicionais em NBT stats. Authority do worldgen e spawner, não de perk. NO_MUTATION / fail-closed; não reproduzir spawn, gerar loot duplicado ou atribuir autoria a proximidade. Instabilidade/explosão, modificadores e XP do spawner pertencem à dependência, não são efeitos próprios deste perfil.

## Validação
[JSON fixado](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/rogue_spawners/brutal/rotating.json), [RogueSpawner](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/spawner/RogueSpawner.java), [PresetSpawnerStats](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/util/PresetSpawnerStats.java), [compat](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/compat/spawners/ApothicSpawnersCompat.java), [consumidor Apothic Spawners](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/fa52d69e86817a377116b669383703f8b6838f8a/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java); [dossiê comum](../EVIDENCE-8.9.0-ROGUE-SPAWNERS.md). Contrato estático da fonte; hooks NOT_VERIFIED, QA NOT_TESTED; não prova instalação atual nem configuração de servidor.

## Versão declarada 8.8.0 — complemento de fonte

Recurso do perfil e consumidores relevantes mantêm os blobs; Apothic Spawners 1.4.0 é a dependência declarada. O delta da compat acrescenta chave Capturing, sem alterar a aplicação dos presets. Ver [prova diferencial](../EVIDENCE-8.9.0-ROGUE-SPAWNERS.md#complemento-880--perfis-e-dependência-efetivamente-declarada). Certificado ativo 8.8.0: fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`; prova específica de fonte, não transferência automática de certificado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; não prova equivalência binária ou configuração instalada.
