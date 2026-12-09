# Affix Melee Mob Effect Anti Virulence

**Estado:** ⚠️ perfil condicionado a mod-alvo não encontrado na modlist consultada; downstream não certificado.

## Identidade

Apothic Compats 0.2.4.2, apothic_compats-0.2.4.2.jar; SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; Apotheosis 8.8.0, Placebo 9.9.2. Registry apotheosis:affix; regular e ancient são IDs de dados distintos, não casts separados. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be.

## `apothic_compats:melee/mob_effect/anti_virulence`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/melee/mob_effect/anti_virulence.json), blob `1cc344898a690a712cf63e6f76c9cf6b4b9d4a17`.
- Codec `apotheosis:mob_effect`, efeito `undergarden:virulent_resistance`, target `attack_self`, stacking=true, limite=3.
- Tipos `["apotheosis:melee_weapon","apotheosis:trident"]`, condições `[{"type":"neoforge:mod_loaded","modid":"undergarden"}]`, definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração (ticks) | Amplificador zero-based | Cooldown (ticks) |
|---|---|---|---|
| apotheosis:uncommon | 80 a 120; step 20 | 0 | 80 |
| apotheosis:rare | 80 a 160; step 20 | 0 | 80 |
| apotheosis:epic | 120 a 200; step 20 | 0 | 80 |
| apotheosis:mythic | 160 a 240; step 20 | 0 a 1; step 0.125 | 80 |

## `apothic_compats:melee/mob_effect/ancient/anti_virulence`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/melee/mob_effect/ancient/anti_virulence.json), blob `912eafa09ed4efe4cb36add303614e448fdee1f4`.
- Codec `apotheosis:mob_effect`, efeito `undergarden:virulent_resistance`, target `attack_self`, stacking=true, limite=3.
- Tipos `["apotheosis:melee_weapon","apotheosis:trident"]`, condições `[{"type":"neoforge:mod_loaded","modid":"undergarden"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração (ticks) | Amplificador zero-based | Cooldown (ticks) |
|---|---|---|---|
| ancientreforging:ancient | 200 a 280; step 20 | 1 a 2; step 0.125 | 80 |

## Causalidade, parâmetros e autoridade

[MobEffectAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java), blob 52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf: canApplyTo exige tipo/categoria (ou conjunto vazio) e raridade presente; doPostAttack(AffixInstance, LivingEntity, Entity):void aplica ATTACK_SELF ao usuário ou ATTACK_TARGET à entidade-alvo se LivingEntity. applyEffect rejeita lado cliente e cooldown ativo por receptor e ID de affix. Se stacking e efeito existente, duração=max(atual,nova), amplificador=min(limite,atual+1+novoAmp); MobEffectInstance.update, callOnEffectUpdated e onEffectStarted. Caso contrário addEffect; se cooldown ≠0 inicia após tentativa, sem testar retorno addEffect. O efeito final e imunidades permanecem com o host. Não há nova chamada de hurt neste produtor. [StepFunction Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: N=round((max−min)/step), magnitude=min+int(N×(L+.5/N))×step, getInt trunca; constante não depende de L; default passo .01. L normal [0,1), persistido até 2. Duração/CD em ticks (20 t/s nominal). Pesos dependem do tier e luck, não probabilidade absoluta.

## Custos, estado e interoperabilidade

Sem cast, mana, charges ou custo próprio; ataque/stack/raridade/nível e cooldown/efeito do receptor pertencem ao host. Pontos observáveis: elegibilidade de categoria, L, parâmetros do efeito, cooldown e resultado da aplicação. Não duplicar proc, custo ou atribuição. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. SHA-1 da release é proveniência, não paridade binária; SHA-256 indisponível. Reproduzir git show das revisões e caminhos indicados.

## Dependência e lacuna

O namespace do efeito e o gate estão nos JSONs individuais. Busca literal por Undergarden, Bumblezone e Eternal Starlight na modlist pinada não retornou entradas. Ancient Reforging também ausente conforme checkpoint anterior. Não atribuir versão instalada, classes downstream, magnitude de dano, duração efetiva ou resultado final do MobEffect sem evidência. Perfis preservados para fechamento de escopo condicionado; não certificar conteúdo ativo.
