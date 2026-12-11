# Affix Potato Cannon Mob Effect Ivy Laced

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2; SHA-1 de release 46d3699a4af63531fe84c69fdd2623fbe71fbc75; CF 8483936; fonte `0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`. Minecraft 1.21.1, Apotheosis 8.8.0, AA 2.10.1; Create 6.0.10 ou Ars 5.14.0 conforme condição. Ancient Reforging não encontrado na modlist pinada. Sem paridade binária.

## Perfis declarados

### apothic_compats:potato_cannon/mob_effect/ivy_laced

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/mob_effect/ivy_laced.json), blob `59ce7fe6e493a7e4c45e37e2dac7024979439776`.

- Condições: `[{"type":"neoforge:mod_loaded","modid":"create"}]`.
- Codec: apotheosis:mob_effect; tipo basic_effect; categorias `apothic_compats:potato_cannon`; exclusões `[]`; pesos `{"quality":0.1,"weight":25}`.
- Efeito `minecraft:poison`; alvo `projectile_target`; stacking true; limite 5.

| Raridade | Duração ticks | Amplificador zero-based | CD base ticks |
|---|---:|---:|---:|
| apotheosis:rare | 100–160 (passo 20) | 0 | 40 |
| apotheosis:epic | 100–160 (passo 20) | 0–1 (passo 0.25) | 40 |
| apotheosis:mythic | 100–200 (passo 20) | 0–2 (passo 0.25) | 40 |

### apothic_compats:potato_cannon/mob_effect/ancient/ivy_laced

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/mob_effect/ancient/ivy_laced.json), blob `0afefc941a82f82f95ed8e82f241a67c38e33697`.

- Condições: `[{"type":"neoforge:mod_loaded","modid":"create"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Codec: apotheosis:mob_effect; tipo basic_effect; categorias `apothic_compats:potato_cannon`; exclusões `[]`; pesos `{"quality":0.1,"weight":25}`.
- Efeito `minecraft:poison`; alvo `projectile_target`; stacking true; limite omitido (default codec).

| Raridade | Duração ticks | Amplificador zero-based | CD base ticks |
|---|---:|---:|---:|
| ancientreforging:ancient | 200–400 (passo 20) | 0–3 (passo 0.5) | 20 |

## Execução, targeting e consumidor

[Evidência Potato Cannon](EVIDENCE-POTATO-CANNON-6.0.10.md): disparo instantâneo e seleção snapshot do host não garantem categoria/arma correta em todo disparo. ProjectileImpactEvent, EntityHitResult contra LivingEntity; projectile_target não exige AbstractArrow e aplica ao alvo, sem exigir dano aceito. [MobEffectAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java), blob 52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf. Minecraft 1.21.1 PoisonStatusEffect: I=25 >> A (shift int Java), todo tick se I<=0, senão duração restante % I=0. HP>1 antes de solicitar 1 HP via magic(), sem owner explícito; amplificadores externos podem alterar resultado, não garante piso absoluto. D finita, A fixo: floor(D/I) oportunidades se I>0, D caso contrário. [Fonte Yarn pinada](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/PoisonStatusEffect.java), [contrato host](../✅-apotheosis/affixes/ranged/mob_effect/ivy_laced.md). Regular cap 5; ancient omite limite, não herda cap 5.

## Fórmulas, custo e estado

StepFunction N=round((max-min)/step), m=min+int(N×(L+.5/N))×step; getInt trunca; default .01; L nível interno. [Dispatcher e cooldown](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): CD por receptor e ID da instância; base>0 escala max(1,round(base×(1-CDR receptor))); last+C>=gameTime; inicia após tentativa, CD=0 não consulta/inicia. Stacking gera candidato D=max(D antiga,D nova), A=min(cap,A antiga+1+A nova), update/merge nativo pode preservar efeito mais forte; cap não é teto geral do status ativo. Sem mana ou charges próprias, custo/recarga de disparo nativo. 20 ticks/s nominal. Não duplicar efeito, cobrança ou dano.

## Interoperabilidade e validação

Contrato de fonte fixada e SHA-1 release; dados, execução, consumidor e limites identificados; não prova execução física. Ancient condicional, sem hook/bridge mutador. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem merge parcial. Testes futuros: snapshot, alvo living/nonliving, imunidade/aceitação, CD inclusivo e stacking.
