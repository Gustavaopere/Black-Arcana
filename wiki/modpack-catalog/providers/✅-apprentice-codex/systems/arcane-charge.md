# Arcane Charge · potência e consumo

**Efeito benéfico** · `apprenticecodex:arcane_charge`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** A carga do próprio conjurador contribui para potência geral e também para um fator explícito do feixe.

## Ativação e consumidores

`EffectRegistry.ARCANE_CHARGE` registra `ArcaneCharge`. Um acerto aceito de [Arcane Blast](../ender/arcane-blast.md) solicita 200 ticks com amplificador a = 0 se ausente ou `min(a anterior + 1, 2)` se presente. Outra fonte é [Mana Enveloped Silver](../jewelry/mana-enveloped-silver.md), que pede 100 ticks e escala pela qualidade. As duas propostas passam por `addEffect` no portador. A política de substituição e duração afeta a carga visível.

## Parâmetros e custos

`arcane_charge_spell_power` usa `SPELL_POWER` do Iron’s, `ADD_VALUE` com base 0,15. Para a = 0, 1, 2 são +0,15, +0,30 e +0,45. Em [Arcane Beam](../ender/arcane-beam.md) `onCast` lê a carga do executor. Com potência resolvida P e multiplicador configurado M, base `B = (1 + P/100) × M`. `getChargeDamageAmplifier` chama `Math.round((P − 100)/30)` @12. O pedido de dano é `B × (1 + round((P − 100)/30) × (a+1)/100)` com carga e B sem ela. Para P = 200, a = 2 e M = 1 resulta em 3,27 antes da resolução do alvo. Não há mana, recarga, área ou projétil próprios do status.

## Autoria e ciclo de vida

`onServerCastComplete` descarta o feixe se localizado e chama `removeEffect` @72 fora do teste de existência da entidade. A remoção não depende do valor de `cancelled` dentro desse método. Não se presume que todo cancelamento alcance o callback. A carga pertence ao portador e é distinta das vítimas do feixe.

## Contrato de integração

Rastrear aplicação aceita, potência resolvida e remoção. Evitar somar o atributo outra vez ao calcular o fator do feixe ou conceder Mastery por atualização do mesmo status. Não há mutador externo homologado. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ArcaneCharge](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/effect/ArcaneCharge.java) · `640ccc827d438320` · [EffectRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/EffectRegistry.java) · `6631a5f29a6895ac` · [ArcaneBlast](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/arcaneblast/ArcaneBlast.java) · `a099fe9d04c05aff` · [ArcaneBeam](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/arcanebeam/ArcaneBeam.java) · `775ed9875f097983`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.effect.ArcaneCharge`

**NÃO VERIFICADO em jogo.** Combinar Blast, joia e feixe interrompido. Medir renovação da duração, carga substituída e remoção quando o feixe deixa o mundo.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
