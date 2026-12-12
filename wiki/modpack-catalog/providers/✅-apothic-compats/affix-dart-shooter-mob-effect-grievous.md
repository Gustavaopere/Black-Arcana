# Affix Dart Shooter Mob Effect Grievous

**Estado:** ⚠️ perfil de fonte condicionado a Aether ausente; não certificado neste escopo.

## Identidade

Apothic Compats 0.2.4.2; JAR apothic_compats-0.2.4.2.jar; SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75; CF 8483936; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4, Apotheosis 8.8.0, AA 2.10.1, Placebo 9.9.2. Registry apotheosis:affix. Perfis regular/ancient são dados distintos, não casts separados.

## `apothic_compats:dart_shooter/mob_effect/grievous`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/dart_shooter/mob_effect/grievous.json), blob `dab4d8f0dcc55f2d3df5724b5136c7d654a49513`.
- Codec `apotheosis:mob_effect`; efeito `apothic_attributes:grievous`; target `projectile_target`; stack_on_reapply=false; stacking_limit=255 (default do codec).
- Condições `[{"type":"neoforge:mod_loaded","modid":"aether"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`; tipos `["apothic_compats:dart_shooter"]`.

| Raridade | Duração (ticks) | Amplificador (zero-based) | Cooldown (ticks) |
|---|---|---|---|
| apotheosis:uncommon | 200 | 0 | 500 |
| apotheosis:rare | 200 a 300; step 20 | 0 | 500 |
| apotheosis:epic | 200 a 300; step 20 | 0 a 1; step 0.25 | 400 |
| apotheosis:mythic | 200 a 300; step 20 | 0 a 2; step 0.25 | 400 |

## `apothic_compats:dart_shooter/mob_effect/ancient/grievous`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/dart_shooter/mob_effect/ancient/grievous.json), blob `af456a38012d580b8d84c773bad50a151c5b3e7e`.
- Codec `apotheosis:mob_effect`; efeito `apothic_attributes:grievous`; target `projectile_target`; stack_on_reapply=false; stacking_limit=255 (default do codec).
- Condições `[{"type":"neoforge:mod_loaded","modid":"aether"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`; tipos `["apothic_compats:dart_shooter"]`.

| Raridade | Duração (ticks) | Amplificador (zero-based) | Cooldown (ticks) |
|---|---|---|---|
| ancientreforging:ancient | 400 a 600; step 20 | 0 a 3; step 0.5 | 200 |

## Ativação, targeting, fórmulas e autoridade

[ModLootCategories](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/loot/ModLootCategories.java), blob 8b0f3e5206997465c2c25341ff8aad9eb3e6573b: gate aether, DartShooterItem, MAINHAND, prioridade 1000. [AdventureEvents](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) fireProjectile(EntityJoinLevelEvent) HIGH: owner living, ignora apoth.generated, seleção getUseItem e fallback main/offhand conforme isRanged; [Magical Dart](magical-dart.md) registra a seleção e copyToProjectile; categoria custom não garante isRanged. Snapshot de affix/raridade/nível do projétil, não presumir que todo disparo o recebe.

[MobEffectAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java), blob 52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf: canApplyTo exige tipo/categoria (ou vazio) e raridade; onProjectileImpact(float,LootRarity,Projectile,HitResult,Type) exige ENTITY com alvo LivingEntity; PROJECTILE_TARGET aplica à vítima living do impacto. Não exige confirmação de dano aceito nesse método. applyEffect rejeita lado cliente e CD ativo por receptor + ID de affix (AbilityCooldowns). Se stacking e efeito existente, duração=max(atual, nova), amp=min(limite, ampAtual+1+novoAmp); MobEffectInstance.update, callOnEffectUpdated e onEffectStarted; caso contrário addEffect. Se CD≠0, startCooldown após tentativa, sem testar sucesso de addEffect. Perfis com limite omitido usam 255; não copiar limite do regular ao ancient. Efeitos, imunidades e dano subsequente pertencem ao host do MobEffect; parâmetros acima são aplicação, não dano final ou garantia de aceitação.

StepFunction [Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: N=round((max−min)/step), m=min+int(N×(L+.5/N))×step; getInt trunca; constante sem dependência de L. Normal L em [0,1), persistido até 2; 20 ticks/s nominal. Peso efetivo max(0,w+round(luck×quality)). Não criar segunda aplicação/cooldown, nem atribuir um novo owner.

## Custos, persistência, integração e validação

Sem cast, mana ou charges próprios; CD/duração por raridade conforme tabela, autoridade nativa. Estado da stack AFFIXES/RARITY, snapshot do projétil e efeito/cooldown do receptor. Sem Aether ou Ancient Reforging na modlist pinada blob 5886f09c5e89dc556f402de26edd017e20c705be: não presumir categoria ativa, não atribuir versão do consumidor externo. Não se promove contrato integral do dano/efeito downstream sem validação específica da fonte e do host. SHA-256/paridade binária e QA não demonstrados; reproduzir git show das revisões acima. NO_MUTATION / NOT_VERIFIED / NOT_TESTED, fail-closed.
