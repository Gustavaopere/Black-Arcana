# Affix Potato Cannon Mob Effect Acidic

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade

Apothic Compats 0.2.4.2, JAR apothic_compats-0.2.4.2.jar; SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; Apotheosis 8.8.0, AA 2.10.1, Placebo 9.9.2, Create 6.0.10. Registro apotheosis:affix; regular e ancient IDs distintos, não casts. Ancient Reforging ausente na modlist pinada. [Consumo Create](EVIDENCE-POTATO-CANNON-6.0.10.md).

## `apothic_compats:potato_cannon/mob_effect/acidic`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/mob_effect/acidic.json), blob `72498b7dc1142f30394af21acd784490968c23cd`.
- Codec `apotheosis:mob_effect`; efeito `apothic_attributes:sundering`, target `projectile_target`, stacking=true, limite=4.
- Tipos/categorias `["apothic_compats:potato_cannon"]`, condições `[{"type":"neoforge:mod_loaded","modid":"create"}]`, definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"pinnacle":{"quality":5,"weight":20}}}`.

| Raridade | Duração (ticks) | Amplificador zero-based | Cooldown (ticks) |
|---|---|---|---|
| apotheosis:mythic | 80 a 160; step 20 | 0 | 40 |

## `apothic_compats:potato_cannon/mob_effect/ancient/acidic`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/mob_effect/ancient/acidic.json), blob `76d50aac34d13d48f8a6b15004a3cfa8794a9648`.
- Codec `apotheosis:mob_effect`; efeito `apothic_attributes:sundering`, target `projectile_target`, stacking=true, limite=255 (default do codec).
- Tipos/categorias `["apothic_compats:potato_cannon"]`, condições `[{"type":"neoforge:mod_loaded","modid":"create"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"pinnacle":{"quality":5,"weight":20}}}`.

| Raridade | Duração (ticks) | Amplificador zero-based | Cooldown (ticks) |
|---|---|---|---|
| ancientreforging:ancient | 160 a 320; step 20 | 0 | 30 |

## Causalidade, targeting e parâmetros

[MobEffectAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java), blob 52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf: onProjectileImpact exige ENTITY e LivingEntity; projectile_target aplica ao alvo vivo, projectile_self ao owner living, sem exigir AbstractArrow nem confirmação hurt aceito nesse callback. Snapshot do affix/raridade/L conforme evidência Potato Cannon. applyEffect rejeita cliente e CD ativo; stacking: D=max(D_atual,D_nova), amp=min(limite,amp_atual+1+amp_novo), update/callOnEffectUpdated/onEffectStarted; caso contrário addEffect. Se CD≠0, startCooldown após tentativa sem testar retorno. [Cooldown](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md) efetivo depende do CDR do receptor, timestamp por ID e entidade, comparação inclusiva.

[ALObjects](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java), blob 18d281a8f884d5f5034b00ce30952e27523e4af3 registra SUNDERING; [SunderingEffect](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/SunderingEffect.java), blob ecaada063d47ecb8bbd20e9ebb8a8a3312fbca06, harmful sem tick próprio. [LivingEntityMixin.apoth_sunderingApplyEffect](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java), blob d01883c1607b8a590c29b04240d930ceef2cefea, redirect Math.max em getDamageAfterMagicAbsorb: se SUNDERING e fonte não BYPASSES_RESISTANCE, value += damage×(amp+1)×0.2; se value>=newDamage atual, escreve value no container; retorna max(value,max). Redireciona hasEffect para true e getAmplifier(null)→-1 para alcançar caminho sem Resistance. Aumenta dano processado nessa etapa, não dano próprio por tick, nem multiplicador garantido do dano liquidado. Interações com Resistance e proteções pertencem ao host.

[StepFunction Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: N=round((max−min)/step), m=min+int(N×(L+.5/N))×step; getInt trunca; default step .01; constante independente de L. L normal [0,1), persistido até 2. Peso relativo, não chance absoluta.

## Custos, estado e interoperabilidade

Não é spell/cast autônomo; sem mana ou charges próprias. CD de efeito conforme dados e CDR do receptor; recarga/munição/desgaste de arma pertencem ao Create, affixes/raridade ao Apotheosis. [Consumo Create](EVIDENCE-POTATO-CANNON-6.0.10.md) delimita snapshot, autoria, gates e lifecycle. Não duplicar aplicação/dano/recovery ou alterar arma/estado/cooldown. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. Sem SHA-256, equivalência binária ou configuração instalada demonstrados. Reproduzir git show dos caminhos/revisões.
