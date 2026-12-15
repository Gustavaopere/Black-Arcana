# Pirate Saber — Pirate Crew Summon

- Estado: `COUNTED_EXACT` / contrato estático nível 2 (SHA-exato).

## 1) Identidade e proveniência
- Provider: **Bosses'Rise** (`block_factorys_bosses`), versão `2.1.2`, MC 1.21.1 / NeoForge.
- JAR SHA-1 `249a5f2ba43fd341d4a2831691c154d92aa5a12d`; SHA-256 `9e230bd509e7aeb3af4c08125db0340734c0179d83483649a16e45c0ea085e8c`.
- Owner item: `block_factorys_bosses:pirate_saber` (`PirateSaberItem extends SwordItem`).
- Tipo: ação de summon em finish-use.
- Descrição funcional: ao completar uso, invoca Crossbow Pirate e Pirate Rook ligados ao jogador.

## 2) Ativação, causalidade e condições
- `use`: `ItemUtils.startUsingInstantly(...)`.
- `getUseDuration()=14`, `getUseAnimation()=BOW`.
- `finishUsingItem`: se entity é Player e server-side (`!level.isClientSide()`), cria `CrossbowPirateEntity` (owner UUID=player, crossbow em MAINHAND, posição +90° yaw / 1.5707964f, moveTo/addFreshEntity/triggerAnim spawn/skipDropExperience) e `PirateRookEntity` (owner UUID, PIRATE_SABER em MAINHAND, posição -90° / -1.5707964f, mesma sequência).
- Depois (branch player): `awardStat(Stats.ITEM_USED)`, `addCooldown(this, 80)`, se não criativo `hurtAndBreak(10, player, equipmentSlot)`.

## 3) Efeitos primários e secundários
- Primário: 2 summons owner-bound (CrossbowPirateEntity + PirateRookEntity).
- Secundários: stat ITEM_USED, cooldown 80, durabilidade -10 (não criativo), animação spawn.

## 4) Parâmetros e fórmulas exatos
- Duração de uso: 14 ticks.
- Cooldown: 80 ticks.
- Durabilidade: 10 (não criativo).
- Offsets de yaw: +1.5707964f e -1.5707964f (±90°).
- Quantidade: 2 entidades (1 de cada tipo).

## 5) Grafo técnico e consumidores
- Classe: `PirateSaberItem`.
- Métodos: `use`, `finishUsingItem`, `getUseDuration`, `getUseAnimation`.
- Entidades: `CrossbowPirateEntity`, `PirateRookEntity`, `BossesRiseEntities`.
- Loot: `entities/pirate_captain.json`, `entities/pirate_rook.json`.

## 6) Autoria, estado e persistência
- Owner UUID nas duas entidades. Persistência/vida por entity system do provider/vanilla.

## 7) Interoperabilidade e design de perks
- Superfície observável: cooldown 80, durabilidade 10, duração 14, tipos/quantidade de summons.
- Sem hook público verificado. Risco: summons impactam combate/IA/aggro.

## 8) Validação e pendências
- Evidência: `javap -classpath ... -private -c -s net.unusual.block_factorys_bosses.item.PirateSaberItem` no JAR SHA-1 exato.
- Limites: AI/vida/duração/dano dos summons NÃO VERIFICADO; QA físico ausente.
