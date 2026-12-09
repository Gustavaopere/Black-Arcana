# Affix Ranged Mob Effect Gooey

**Estado:** ⚠️ condicional; Undergarden ausente da modlist pinada; NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2; SHA-1 de release 46d3699a4af63531fe84c69fdd2623fbe71fbc75; CF 8483936; fonte `0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`. Minecraft 1.21.1, Apotheosis 8.8.0, AA 2.10.1; Create 6.0.10 ou Ars 5.14.0 conforme condição. Ancient Reforging não encontrado na modlist pinada. Sem paridade binária.

## Perfis declarados

### apothic_compats:ranged/mob_effect/gooey

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/ranged/mob_effect/gooey.json), blob `83e49093e132c75db90fdfb4ac4c557e0dbe09fa`.

- Condições: `[{"type":"neoforge:mod_loaded","modid":"undergarden"}]`.
- Codec: apotheosis:mob_effect; tipo basic_effect; categorias `apotheosis:bow, apotheosis:trident`; exclusões `[]`; pesos `{"quality":0.1,"weight":25}`.
- Efeito `undergarden:gooey`; alvo `projectile_target`; stacking true; limite 3.

| Raridade | Duração ticks | Amplificador zero-based | CD base ticks |
|---|---:|---:|---:|
| apotheosis:uncommon | 80–120 (passo 20) | 0 | 80 |
| apotheosis:rare | 80–160 (passo 20) | 0 | 80 |
| apotheosis:epic | 120–200 (passo 20) | 0 | 80 |
| apotheosis:mythic | 160–240 (passo 20) | 0–1 (passo 0.125) | 80 |

### apothic_compats:ranged/mob_effect/ancient/gooey

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/ranged/mob_effect/ancient/gooey.json), blob `0380edf24f27cec84066d92f060ab3c2791851d7`.

- Condições: `[{"type":"neoforge:mod_loaded","modid":"undergarden"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Codec: apotheosis:mob_effect; tipo basic_effect; categorias `apotheosis:bow, apotheosis:trident`; exclusões `[]`; pesos `{"quality":0.1,"weight":25}`.
- Efeito `undergarden:gooey`; alvo `projectile_target`; stacking true; limite 3.

| Raridade | Duração ticks | Amplificador zero-based | CD base ticks |
|---|---:|---:|---:|
| ancientreforging:ancient | 200–280 (passo 20) | 1–2 (passo 0.125) | 80 |

## Execução, targeting e consumidor

Bow/trident nativos: elegibilidade conforme categoria, snapshot de affix em EntityJoinLevelEvent; categoria não é filtro de classe de projétil no consumidor. ProjectileImpactEvent, EntityHitResult contra LivingEntity; projectile_target não exige AbstractArrow e aplica ao alvo, sem exigir dano aceito. [MobEffectAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java), blob 52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf. Undergarden não encontrado na modlist pinada. Efeito gooey declarado, comportamento consumidor, atributos e fórmula do efeito externo não comprovados. Não inferir lentidão pelo nome; escopo condicional.

## Fórmulas, custo e estado

StepFunction N=round((max-min)/step), m=min+int(N×(L+.5/N))×step; getInt trunca; default .01; L nível interno. [Dispatcher e cooldown](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): CD por receptor e ID da instância; base>0 escala max(1,round(base×(1-CDR receptor))); last+C>=gameTime; inicia após tentativa, CD=0 não consulta/inicia. Stacking gera candidato D=max(D antiga,D nova), A=min(cap,A antiga+1+A nova), update/merge nativo pode preservar efeito mais forte; cap não é teto geral do status ativo. Sem mana ou charges próprias, custo/recarga de disparo nativo. 20 ticks/s nominal. Não duplicar efeito, cobrança ou dano.

## Interoperabilidade e validação

Dados oficiais comprovados; consumidor ausente, não homologar contrato causal integral sem evidência específica. Ancient condicional, sem hook/bridge mutador. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem merge parcial. Testes futuros: snapshot, alvo living/nonliving, imunidade/aceitação, CD inclusivo e stacking.
