# Affix Potato Cannon Mob Effect Ensnaring

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2; SHA-1 de release `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; CF 8483936. Fonte oficial fixada `0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`. Minecraft 1.21.1, Apotheosis 8.8.0, AA 2.10.1, Create 6.0.10; Ancient Reforging não encontrado na modlist pinada, perfil ancient condicional. Não reivindica paridade binária.

## Perfis declarados

### apothic_compats:potato_cannon/mob_effect/ensnaring

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/mob_effect/ensnaring.json), blob `62c2c63200bd902af5d4d6037889e929f7445baf`.

- Condições: `[{"type":"neoforge:mod_loaded","modid":"create"}]`.
- Codec: apotheosis:mob_effect; tipo basic_effect; categoria `apothic_compats:potato_cannon`; exclusões `[]`; pesos `{"quality":0.1,"weight":25}`.
- Efeito `minecraft:slowness`; alvo `projectile_target`; stacking false; limite omitido (default do codec).

| Raridade | Duração ticks | Amplificador (zero-based) | CD base ticks |
|---|---:|---:|---:|
| apotheosis:uncommon | 40–80 (passo 20) | 0 | 160 |
| apotheosis:rare | 40–100 (passo 20) | 0 | 160 |
| apotheosis:epic | 40–120 (passo 20) | 0–1 (passo 0.25) | 160 |
| apotheosis:mythic | 80–160 (passo 20) | 0–2 (passo 0.25) | 160 |

### apothic_compats:potato_cannon/mob_effect/ancient/ensnaring

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/mob_effect/ancient/ensnaring.json), blob `07c262e18df65ea7a867e1f77648e590c1707dd1`.

- Condições: `[{"type":"neoforge:mod_loaded","modid":"create"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Codec: apotheosis:mob_effect; tipo basic_effect; categoria `apothic_compats:potato_cannon`; exclusões `[]`; pesos `{"quality":0.1,"weight":25}`.
- Efeito `minecraft:slowness`; alvo `projectile_target`; stacking false; limite omitido (default do codec).

| Raridade | Duração ticks | Amplificador (zero-based) | CD base ticks |
|---|---:|---:|---:|
| ancientreforging:ancient | 150–350 (passo 20) | 0–3 (passo 0.25) | 80 |

## Execução e targeting

[Evidência do Potato Cannon](EVIDENCE-POTATO-CANNON-6.0.10.md): snapshot por Apotheosis em EntityJoinLevelEvent; seleção getUseItem/mainhand/offhand e fallback isRanged, categoria custom não implica automaticamente isRanged. Não garante snapshot correto em todo disparo instantâneo. ProjectileImpactEvent consome instância se snapshot elegível, EntityHitResult com alvo LivingEntity; receptor é alvo vivo do impacto, não necessariamente após dano aceito. Não exige AbstractArrow. [MobEffectAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java) blob 52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf. Consumidor minecraft:slowness: StatusEffects, modificador MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL -0,15 × (A+1), clamp/composição nativos. Não garante imobilização nem altera velocidade do projétil. Referência vanilla 1.21.1 e contrato [Apotheosis 8.8.0](../✅-apotheosis/affixes/ranged/mob_effect/ensnaring.md).

## Fórmulas, custo e estado

StepFunction: N=round((max-min)/step), m=min+int(N×(L+.5/N))×step; getInt trunca, default step .01. L é nível interno da instância, não raridade nem amplificador. [Dispatcher e cooldown](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): CD por receptor e ID da instância; base>0, efetivo max(1,round(base×(1-CDR do receptor))); teste inclusivo last+C>=gameTime; grava após tentativa, não só sucesso; CD=0 não consulta/grava. Stacking gera candidato duração max(antiga,nova), amplificador min(limite,antigo+1+novo), respeita update/merge nativos (cap do candidato, não teto garantido de efeito já ativo). Sem mana, charge ou custo próprio do affix; custo de disparo/recarga nativo do Create. Efeitos e cooldown permanecem nas autoridades originais; não duplicar aplicação, modificar dano final nem cobrar novamente. 20 ticks/s nominal; lag não altera números de ticks.

## Interoperabilidade e validação

Contrato de fonte pinada e SHA-1 de release; JSONs, consumidores e condições acima. Não homologado hook mutador, bridge ou QA físico; sem paridade binária verificada. Teste futuro: comparar categoria e snapshot real, hit living/nonliving, troca de arma/owner, aceitação/imunidade, CD inclusivo e amplificador. Ancient somente com dependência efetiva. NO_MUTATION.
