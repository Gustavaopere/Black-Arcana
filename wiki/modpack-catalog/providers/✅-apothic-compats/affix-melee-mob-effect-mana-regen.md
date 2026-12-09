# Affix Melee Mob Effect Mana Regen

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade

Apothic Compats 0.2.4.2, apothic_compats-0.2.4.2.jar; SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; Apotheosis 8.8.0, Placebo 9.9.2. Registry apotheosis:affix; regular e ancient são IDs de dados distintos, não casts separados. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be.

## `apothic_compats:melee/mob_effect/mana_regen`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/melee/mob_effect/mana_regen.json), blob `a4296ecc0764871a1b6ccafc1a7da23a8cd1005d`.
- Codec `apotheosis:mob_effect`, efeito `ars_nouveau:mana_regen`, target `attack_self`, stacking=true, limite=3.
- Tipos `["apotheosis:melee_weapon","apotheosis:trident"]`, condições `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"}]`, definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração (ticks) | Amplificador zero-based | Cooldown (ticks) |
|---|---|---|---|
| apotheosis:uncommon | 100 | 0 | 80 |
| apotheosis:rare | 100 a 120; step 20 | 0 | 80 |
| apotheosis:epic | 100 a 120; step 20 | 0 | 80 |
| apotheosis:mythic | 100 a 120; step 20 | 0 a 1; step 0.125 | 80 |

## `apothic_compats:melee/mob_effect/ancient/mana_regen`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/melee/mob_effect/ancient/mana_regen.json), blob `37ee005de9053f06f508b8ba8bee6b49f8783fd4`.
- Codec `apotheosis:mob_effect`, efeito `ars_nouveau:mana_regen`, target `attack_self`, stacking=true, limite=3.
- Tipos `["apotheosis:melee_weapon","apotheosis:trident"]`, condições `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração (ticks) | Amplificador zero-based | Cooldown (ticks) |
|---|---|---|---|
| ancientreforging:ancient | 200 a 360; step 20 | 1 a 2; step 0.125 | 80 |

## Causalidade, parâmetros e autoridade

[MobEffectAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java), blob 52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf: canApplyTo exige tipo/categoria (ou conjunto vazio) e raridade presente; doPostAttack(AffixInstance, LivingEntity, Entity):void aplica ATTACK_SELF ao usuário ou ATTACK_TARGET à entidade-alvo se LivingEntity. applyEffect rejeita lado cliente e cooldown ativo por receptor e ID de affix. Se stacking e efeito existente, duração=max(atual,nova), amplificador=min(limite,atual+1+novoAmp); MobEffectInstance.update, callOnEffectUpdated e onEffectStarted. Caso contrário addEffect; se cooldown ≠0 inicia após tentativa, sem testar retorno addEffect. O efeito final e imunidades permanecem com o host. Não há nova chamada de hurt neste produtor. [StepFunction Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: N=round((max−min)/step), magnitude=min+int(N×(L+.5/N))×step, getInt trunca; constante não depende de L; default passo .01. L normal [0,1), persistido até 2. Duração/CD em ticks (20 t/s nominal). Pesos dependem do tier e luck, não probabilidade absoluta.

## Custos, estado e interoperabilidade

Sem cast, mana, charges ou custo próprio; ataque/stack/raridade/nível e cooldown/efeito do receptor pertencem ao host. Pontos observáveis: elegibilidade de categoria, L, parâmetros do efeito, cooldown e resultado da aplicação. Não duplicar proc, custo ou atribuição. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. SHA-1 da release é proveniência, não paridade binária; SHA-256 indisponível. Reproduzir git show das revisões e caminhos indicados.

## Consumidor específico — Ars Nouveau 5.14.0

[ModPotions](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/setup/registry/ModPotions.java), blob 3df824acf97097cd719ff815c203adf2ca8a9887; [LibPotions](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/lib/LibPotions.java), blob b3bf137188c88e6b84dc91ac9405da9074998761. Ars Nouveau 5.14.0 declarado, ancientreforging ausente. ars_nouveau:mana_regen registra PublicEffect BENEFICIAL e modificador ADD_VALUE em PerkAttributes.MANA_REGEN_BONUS (ID ars_nouveau:mana_regen_bonus), magnitude base StartupConfig.MANA_REGEN_POTION. [StartupConfig](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/setup/config/StartupConfig.java), blob 9b1cdd3d78813cdc4cd0d7646869580efe38d381, potionRegen default 10, faixa 0..INT_MAX, por nível de efeito; magnitude vanilla base×(amp+1). [PerkAttributes](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/api/perk/PerkAttributes.java), blob 2d2d240e3f026c705fee2b8f5b5e17b87e38a51c: atributo ars_nouveau:ars_nouveau.perk.mana_regen, base 0, faixa [0,2000], sync. [ManaUtil.getManaRegen](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/api/util/ManaUtil.java), blob 65571527a5da8504f1793226d68a8c4e2d3941fc: sem cap retorna 0; raw default 5+0.33×glyphBonus+1×bookTier, atualiza modificador ADD_VALUE transitório ars_nouveau:max_regen_mod, lê valor composto, publica ManaRegenCalcEvent e retorna regen modificado. [ServerConfig](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/setup/config/ServerConfig.java), blob 9248ce223f89649bc33d034e9445bb4b5798d186, intervalo 5t default (1..20). [ManaCapEvents](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/event/ManaCapEvents.java), blob ef5751bc884cbca29a8037002853c4b95a584843: ServerPlayer, se mana atual != max ou forceSync, addMana(regen/max(1,int(MEAN_TPS)/intervalo)) com divisão inteira no denominador; recalcula max/reserve; não concede mana imediatamente no ataque. [ManaCap](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/capability/ManaCap.java), blob 4073bb918896f00ed2ce763d28ce9df84692bea7, addMana via setMana e clamp. Não criar recurso paralelo; efeito sobre regen depende de atributo/cap e demais modificadores/eventos; sem mana cap, não implica ganho.

## Dispatch e cooldown efetivo

[Evidência compartilhada](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): pipeline de pós-ataque do host, todos slots do usuário, janela nativa de invulnerabilidade, fórmula CDR do receptor, comparação inclusiva, persistência por entidade/ID e limites de autoridade. Certificação PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY.
