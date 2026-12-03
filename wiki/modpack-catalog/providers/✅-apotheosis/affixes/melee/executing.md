# Executing

## Identidade e evidência

- Apotheosis 8.8.0; ID apotheosis:melee/executing; tipo apotheosis:executing; slot ability; categorias apotheosis:melee_weapon, apotheosis:trident.
- Seleção: peso 25, quality 0.1; exclusive_set vazio.
- [executing.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/executing.json); blob Git SHA-1 `ade38c2cd73d5345661d12c265a4f40be4229883`.
- Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 (SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f), Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física.
- [Dossiê compartilhado](../../MELEE-EFFECT-AFFIXES-8.8.0.md).

## Comportamento e targeting

[ExecutingAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/ExecutingAffix.java) servidor, força local >=0.98, LivingEntity não deadOrDying, HP/maxHP estritamente menor que limiar StepFunction, sem RNG. DamageSource apotheosis:execute com user; [execute.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/resources/data/apotheosis/damage_type/execute.json) exhaustion 100, scaling never. callCheckTotemDeathProtection(src): se true não executa ramo de morte; se false, som de morte quando presente, setLastHurtByMob(user), setLastHurtByPlayer se Player, CombatTracker.recordDamage(src,99999), setHealth(0), die(src). 99999 é registro de combate, não chamada hurt nem dano real. Rota direta não passa pelo pipeline comum de mitigação/dano; die tem eventos host, inclusive LivingDeathEvent cancelável ([LivingEntity.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/LivingEntity.java.patch)); não garantir morte sob listeners. Sem projétil, AOE, mana ou cooldown próprio; custos do ataque base permanecem.

## Parâmetros por raridade

Limiar de HP em %.

| Raridade | Definição stock | L=0 | L=0.5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"min":0.1,"max":0.2} | 10% | 15% | 20% | 30% |
| mythic | {"min":0.15,"max":0.25} | 15% | 20% | 25% | 35% |

L=2 é extrapolação do domínio persistido, não rolagem normal; 20 ticks = 1 s nominal a 20 TPS. Sem garantia de resultado físico sob outros listeners.

## Integração e validação

Contrato estático de fonte stock/dependências pinadas, não confirmação binária ou execução física. Preservar authority, não duplicar dispatch, efeito, custo, atribuição ou dano. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidência compartilhada](../../MELEE-EFFECT-AFFIXES-8.8.0.md).
