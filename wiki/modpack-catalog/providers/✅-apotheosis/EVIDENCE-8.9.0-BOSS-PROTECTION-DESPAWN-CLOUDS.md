# Apotheosis 8.9.0 — proteção de bosses, despawn e lifecycle de nuvens

Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte release 7dd7cec26830074f1745529eb8f1f533092733d0, JAR físico anteriormente identificado SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71 / SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist #030 ainda declara 8.8.0; corpo do listener também confirmado na fonte 8.8.0. Nenhuma nova prova binária ou QA física.

## Identidade, fontes e reprodução

Revisão oficial Shadows-of-Fire/Apotheosis 7dd7cec26830074f1745529eb8f1f533092733d0, base src/main/java/dev/shadowsoffire/apotheosis/. Reproduzir por git rev-parse REV:PATH e git show REV:PATH; blobs Git não são hashes JAR.

| Arquivo | Blob | Prova |
|---|---|---|
| AdventureEvents.java | 43efeef6adb69c200c4a031ad1c06b780bf56e2f | três listeners e suas guardas |
| AdventureEvents.java (8.8.0 e825cd9dcb9a6fff5e163659812ff32390e343a6) | a932667f501bca3827cf58e25b01936e66f60093 | corpos dos três listeners iguais |
| mobs/types/Invader.java | 0ec3e90b6d59db937c62139c388231cecf41ea66 | marker boolean BOSS_KEY |
| mobs/types/Elite.java | d78d5a47304854c3b4509fb11ff63304deac2bb8 | MINIBOSS_KEY, passageiros, initElite escreve true |
| mobs/ApothMobEvents.java | 576ba6bdf49e67dfabd974f01d5e33113eb32e97 | marker string provisório e transformação delayed |

NeoForge fonte pinada 327897179428559b4dd7fd29ef3f9f83aa40452f, referência host reaproveitada da análise anterior, não nova igualdade binária:
- src/main/java/net/neoforged/neoforge/event/entity/EntityInvulnerabilityCheckEvent.java, 51889eb3a0bec2a4d6a08b5795cf5322b2a4c100;
- src/main/java/net/neoforged/neoforge/common/CommonHooks.java, fa418a3f1d9c37069e5513ae4c4c0ea96e2873dd;
- patches/net/minecraft/world/entity/Entity.java.patch, 5f00155da659381df36e1f40a4445ebd6ff72715;
- src/main/java/net/neoforged/neoforge/event/entity/living/MobDespawnEvent.java, 9feef4dcc82099b1e71aea2c4ac7ea605067468d;
- src/main/java/net/neoforged/neoforge/event/EventHooks.java, c0202f84b30303c24e14d41eeebb5f0161c31552;
- patches/net/minecraft/world/entity/Mob.java.patch, 5ed8d6f87ee303a0501bd4bc9046b7cbee3e3a48;
- src/main/java/net/neoforged/neoforge/event/entity/living/LivingDeathEvent.java, e9a29ac54f02e90327249744a46d5d7311d96bdb.

Espelho decompilado Yarn 1.21.1 Soumeh/1.21.1-Deobfuscated 414d16968de22d168f6b636a9e8d1f80401161d7, não fonte oficial nem identidade física: minecraft/src/net/minecraft/entity/SpawnGroup.java 9bf9de8d621bb1b407df9ce0afb44b63ccdda807 (MobCategory em Mojmap, getImmediateDespawnRange corresponde ao getDespawnDistance); EntityType.java a5e9b0ada2eadd89c35f79476c1a8f85313cbc26; minecraft/src/net/minecraft/nbt/NbtCompound.java ad24aaeae10502bfed55ff91b5f6c101480f3d74 (getBoolean/getByte, string não numérica).

## Escopo

Três efeitos independentes, não contagem de callbacks auxiliares: imunidade IN_WALL, exceção de descarte de golem, cleanup de passageiros AreaEffectCloud. Não duplicam definição dos perfis ou finalização de bosses. Exemplo dedutivo: marker false ainda satisfaz contains da primeira; tick=12000 ou dist²=r² não satisfaz segunda; marker string do elite antes de initElite não satisfaz getBoolean da terceira, após putBoolean(true) satisfaz. Casos derivados da fonte, não testes físicos. RogueSpawnerFeature e placements já delimitados em EVIDENCE-8.9.0-ROGUE-SPAWNERS.md; não recontar os nove perfis como novos objetos. Recorte 256→259, dez Twilight parciais, universo aberto. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
