# Inferno — gema

**✅ Contrato técnico estático — fonte 8.9.0; sem paridade binária**

## Identidade e proveniência

Gema condicionada ao Apothic Enchanting; solicita Detonation ao atacar com arma, aumenta níveis de Berserker's Fury/Efficiency e modifica fire_damage do portador.

Registry dinâmico gems; ID `apotheosis:the_nether/inferno`; item/codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/the_nether/inferno.json), Git blob SHA-1 `9c16ffc38322c54c19c6e119dd1e7afc4ca13b1c`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`; versão declarada #030 na [modlist fixada](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1; Placebo 9.9.2. Sem releitura física do JAR. [Dossiê compartilhado](../../CORE-GEMS-8.8.0.md).

## Ativação, geração, targeting e estado

Pureza mínima `flawed`, unique=true (uma instância válida do mesmo ID por item na inserção, não limite global). Dimensão de geração: `minecraft:the_nether`; pesos explicitamente definidos: ascent: weight 50, quality 2; summit: weight 50, quality 2; pinnacle: weight 50, quality 2. Não são probabilidades absolutas. Condição de carregamento: neoforge:mod_loaded:apothic_enchanting. [Constraints.test(GenContext):boolean](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/tiers/Constraints.java) testa dimensões na geração; [Gem.canApplyTo/isValidIn](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/Gem.java) verifica unique, categoria e pureza na inserção, sem revalidar dimensão no despacho. SocketingRecipe/SocketHelper: slot vazio/inválido, eventos e elegibilidade; consome insumo na receita, helper copia item, componentes gem/purity/sockets/socketed_gems persistentes. Bônus só despacha com instância válida; não é novo cast.

## Parâmetros stock por pureza

| Categoria | Tipo/recurso/operação | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---|---|---|---|---|
| apotheosis:melee_weapon, apotheosis:trident | [mob_effect](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/MobEffectBonus.java) / apothic_attributes:detonation / attack_target | — | — | — | — | duration=80; amplifier=0; cooldown=1200 | duration=80; amplifier=1; cooldown=1200 |
| apotheosis:chestplate | [enchantment](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/EnchantmentBonus.java) / apothic_enchanting:berserkers_fury | — | — | 1 | 1 | 2 | 2 |
| apotheosis:breaker | [enchantment](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/EnchantmentBonus.java) / minecraft:efficiency | — | — | 1 | 2 | 3 | 4 |
| apotheosis:helmet | [attribute](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/AttributeBonus.java) / apothic_attributes:fire_damage / add_multiplied_total | — | — | 0.5 | 0.625 | 0.75 | 0.9 |

— = ausência de valor no mapa, não zero; a pureza da gema é clampada ao mínimo e cada bônus testa suporte específico. Atributos são modificadores, não totais; cooldown/duração em ticks, amplifier zero-based, chances e frações em escala 0–1 quando aplicável.

## Efeitos e cadeia causal

Condição de carregamento neoforge:mod_loaded apothic_enchanting; modlist atual #035 declara 1.6.2. MobEffectBonus.doPostAttack para ATTACK_TARGET requer LivingEntity e aplica efeito por receptor; CD 1200, stacking false; purezas sem mapa não suportam bônus. EnchantmentBonus modo default SINGLE solicita upgrade(n+v), inclusive se nível inicial zero, sem gravar persistência. AttributeBonus adiciona modificador total no slot do capacete. Dano de fogo não equivale a toda fonte fire tag; consumidores AA no dossiê melee/core.

Referências de despacho: [AdventureEvents](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) / [SocketedGems](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/SocketedGems.java) / [GemInstance](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/GemInstance.java) / [GemBonus](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/socket/gem/bonus/GemBonus.java) / [AffixHookLootModifier](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/modifiers/AffixHookLootModifier.java). As fórmulas, filtros, slots e custos compartilhados permanecem no dossiê. Custo de mana, cast, projétil novo, AOE, alcance, dano, duração e autoria próprios são N/A quando não descritos pelo ramo aplicável; não presumir mutação de outros providers.

### Detonation e Efficiency

[DetonationEffect.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/DetonationEffect.java) (ca2d7631cdd61c2c1b45c7dc1b7b5bb232442785): shouldApplyEffectTickThisTick(duration,amp) retorna duration==1. applyEffectTick(LivingEntity,int):boolean lê remainingFireTicks F; se F>0, zera fogo e solicita hurt com ALObjects.DamageTypes.BLEEDING, dano (1+amp)*F/14, sem atacante explícito; depois partículas/som. F<=0 não causa dano. Não é gatilho geral de remoção ou AOE. Embora [ALObjects](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java) registre DETONATION, esse método usa BLEEDING. Flawless A=0 (F/14), Perfect A=1 (2F/14); duração 80 ticks não equivale a F restante. Fogo zerado antes de hurt. [Enchantments.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/enchantment/Enchantments.java) linhas 735–759: Efficiency ATTRIBUTES de PLAYER_MINING_EFFICIENCY MAINHAND ADD_VALUE, LevelsSquared(1); [LevelsSquared.getValue](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/enchantment/EnchantmentLevelBasedValue.java) retorna L²+1. SINGLE pode criar nível 1/2/3/4 sem anterior, bônus 2/5/10/17. Com nível existente n, considerar n+v e clamp. Velocidade de mineração depende do bloco e consumidor, ver [Omnetic](../../affixes/breaker/effect/omnetic.md).

## Integração, validação e limites

Parâmetros observáveis: mapa de pureza/categoria e consumidores indicados; manter autoridade nativa, deduplicação e custos. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `NO_MUTATION` / `mutating_hook=NOT_VERIFIED` / `physical_qa=NOT_TESTED`. Reprodução: consultar revisão e blob do JSON, conferir mapa e seguir dispatch/consumidor no source fixado. Sem paridade binária, datapack ou configuração instalada confirmada.

**Lacuna histórica resolvida:** ver migração diferencial abaixo.

## Migração 8.9.0 — 05/12/2026

Apotheosis 8.9.0 SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e` (identidade física anterior); fonte oficial `7dd7cec26830074f1745529eb8f1f533092733d0`; JSON e callbacks próprios invariantes por blob. [GEMS-NETHER-8.9.0.md](../../GEMS-NETHER-8.9.0.md) contém delta e consumidores. AE 1.6.2/1.6.4: Berserker's Fury é ativado por LivingDamageEvent.Post na vítima com source entity presente e cooldown livre; usa maior nível efetivo equipado. Solicita custo corrupted 2.5^L, aplica Resistance/Strength/Speed por 500 ticks, amp L−1, CD 900 ticks. Gemas modificam nível gameplay-only via evento NeoForge; não persistem novo encantamento. Detonation usa BLEEDING, que integra bypasses_armor, e dano (1+A)*F/14 para fogo restante F>0. Sem prova de classificação final por tags instaladas. Parâmetros, targeting, custos e efeitos nas seções anteriores continuam stock. NO_MUTATION, PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, NOT_VERIFIED, NOT_TESTED; sem releitura física.

## Contrato da versão declarada 8.8.0

Apotheosis 8.8.0, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`; AA 2.10.1 / AE 1.6.2 / Placebo 9.9.2 conforme modlist 44fb4488cc4dd6a316f13e3ed29dc070086f0b3a. A lacuna antiga de Berserker's Fury foi resolvida pela fonte AE 1.6.2 (00fbcf00a2f42701645daf8906e54f67ec65a5dc) e comparação de consumidores específicos. Custo corrupted 2.5^L, duração 500 ticks, CD 900 ticks e amplificador L−1; Detonation AA 2.10.1 usa BLEEDING e fogo restante, como a seção histórica. [Prova](../../GEMS-NETHER-8.9.0.md#versão-declarada-880--fechamento). Sem nova prova binária, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
