# Lure e intervalo de pesca

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

O coremod `apothic_enchanting_ench/fishing_hook` é listado no `META-INF/coremods.json` e encaminha o cálculo de atraso para `asm.EnchHooks.getTicksCaughtDelay(FishingHook)`. O alvo é a instância de boia e o valor efetivo `lureSpeed` já estabelecido pelo host.

| Campo | Comportamento |
| --- | --- |
| Atraso mínimo | `max(1, 100 − lureSpeed)`. |
| Atraso máximo | `max(mínimo, 600 − lureSpeed)`. |
| Sorteio | `Mth.nextInt(level.getRandom(), mínimo, máximo)`. Com `lureSpeed = 0`, intervalo de 100–600 ticks. Com `lureSpeed ≥ 599`, ambos os extremos são 1. |
| Custo | O cálculo não altera durabilidade, XP, loot, geometria, dano ou cooldown de conjuração. O ciclo de pesca e o recebimento da captura pertencem à boia vanilla. |

O modificador do atraso pode ser observado como parâmetro da pesca. A existência da transformação e do helper não substitui QA da composição com outros coremods. Apothic Enchanting e a boia conservam a autoridade sobre a espera. RPG Skill Tree pode distinguir a duração de espera de uma captura confirmada.

[Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [EnchHooks](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/asm/EnchHooks.java)
