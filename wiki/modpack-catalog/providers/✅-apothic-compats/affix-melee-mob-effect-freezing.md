# Affix Melee Mob Effect Freezing

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade

Apothic Compats 0.2.4.2, apothic_compats-0.2.4.2.jar; SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; Apotheosis 8.8.0, Placebo 9.9.2. Registry apotheosis:affix; regular e ancient são IDs de dados distintos, não casts separados. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be.

## `apothic_compats:melee/mob_effect/freezing`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/melee/mob_effect/freezing.json), blob `5a444c5503ffe7dc6d9c64a8e2f67fe5bcb8041c`.
- Codec `apotheosis:mob_effect`, efeito `ars_nouveau:freezing`, target `attack_target`, stacking=true, limite=3.
- Tipos `["apotheosis:melee_weapon","apotheosis:trident"]`, condições `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"}]`, definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração (ticks) | Amplificador zero-based | Cooldown (ticks) |
|---|---|---|---|
| apotheosis:uncommon | 100 | 0 | 80 |
| apotheosis:rare | 100 a 120; step 20 | 0 | 80 |
| apotheosis:epic | 100 a 120; step 20 | 0 | 80 |
| apotheosis:mythic | 100 a 120; step 20 | 0 a 1; step 0.125 | 80 |

## `apothic_compats:melee/mob_effect/ancient/freezing`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/melee/mob_effect/ancient/freezing.json), blob `1ea465441ae869726cdc1ae2582cb4da5c6f64e9`.
- Codec `apotheosis:mob_effect`, efeito `ars_nouveau:freezing`, target `attack_target`, stacking=true, limite=3.
- Tipos `["apotheosis:melee_weapon","apotheosis:trident"]`, condições `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração (ticks) | Amplificador zero-based | Cooldown (ticks) |
|---|---|---|---|
| ancientreforging:ancient | 200 a 360; step 20 | 1 a 2; step 0.125 | 80 |

## Causalidade, parâmetros e autoridade

[MobEffectAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java), blob 52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf: canApplyTo exige tipo/categoria (ou conjunto vazio) e raridade presente; doPostAttack(AffixInstance, LivingEntity, Entity):void aplica ATTACK_SELF ao usuário ou ATTACK_TARGET à entidade-alvo se LivingEntity. applyEffect rejeita lado cliente e cooldown ativo por receptor e ID de affix. Se stacking e efeito existente, duração=max(atual,nova), amplificador=min(limite,atual+1+novoAmp); MobEffectInstance.update, callOnEffectUpdated e onEffectStarted. Caso contrário addEffect; se cooldown ≠0 inicia após tentativa, sem testar retorno addEffect. O efeito final e imunidades permanecem com o host. Não há nova chamada de hurt neste produtor. [StepFunction Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: N=round((max−min)/step), magnitude=min+int(N×(L+.5/N))×step, getInt trunca; constante não depende de L; default passo .01. L normal [0,1), persistido até 2. Duração/CD em ticks (20 t/s nominal). Pesos dependem do tier e luck, não probabilidade absoluta.

## Custos, estado e interoperabilidade

Sem cast, mana, charges ou custo próprio; ataque/stack/raridade/nível e cooldown/efeito do receptor pertencem ao host. Pontos observáveis: elegibilidade de categoria, L, parâmetros do efeito, cooldown e resultado da aplicação. Não duplicar proc, custo ou atribuição. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. SHA-1 da release é proveniência, não paridade binária; SHA-256 indisponível. Reproduzir git show das revisões e caminhos indicados.

## Consumidor específico — Ars Nouveau 5.14.0

[ModPotions](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/setup/registry/ModPotions.java), blob 3df824acf97097cd719ff815c203adf2ca8a9887; [LibPotions](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/lib/LibPotions.java), blob b3bf137188c88e6b84dc91ac9405da9074998761: ars_nouveau:freezing = FreezingEffect. [FreezingEffect](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/potions/FreezingEffect.java), blob e88bcc4db2fc121bc08c697e105affd241581ae4: harmful, shouldApplyEffectTickThisTick retorna true em qualquer tick; applyEffectTick(LivingEntity,int) escreve frozenTicks'=min(ticksRequiredToFreeze+3,frozenTicks+3+amp), retorna true. É contador vanilla, não dano fixo nem bloqueio de movimento direto. Dano, imunidade e demais consequências de congelamento seguem Minecraft; não duplicar tick nativo. Busca pinada FREEZING_EFFECT encontrou ChillingPerk (outro produtor) e EffectColdSnap (se alvo com efeito, escreve contador no limiar+3 após rota própria de dano/ice); nenhum é acionado diretamente pelo affix. Ars 5.14.0 declarado; ancientreforging ausente. Sem presumir aceitação do efeito ou resultado físico.

## Dispatch e cooldown efetivo

[Evidência compartilhada](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): pipeline de pós-ataque do host, todos slots do usuário, janela nativa de invulnerabilidade, fórmula CDR do receptor, comparação inclusiva, persistência por entidade/ID e limites de autoridade. Certificação PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY.

[EffectColdSnap](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/spell/effect/EffectColdSnap.java), blob 6bebb7429d6beb45d6d9416fdab15ae927aec2e8, confirmou a rota descrita. [EventHandler.entityHurt(LivingDamageEvent.Pre)](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/event/EventHandler.java), blob ce699b892d5dff84745cace913d5b5336695e0d1: se HEX presente e frozenTicks>=ticksRequiredToFreeze, acrescenta 0.5+0.33×ampHex ao dano em processamento (OR com outros estados), aplica reduções nativas e escreve max(0,amount). Freezing pode satisfazer a condição, não cria HEX nem um ataque extra.
