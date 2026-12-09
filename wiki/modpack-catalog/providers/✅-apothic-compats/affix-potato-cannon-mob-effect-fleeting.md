# Affix Potato Cannon Mob Effect Fleeting

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2; SHA-1 de release `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; CF 8483936. Fonte oficial fixada `0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`. Minecraft 1.21.1, Apotheosis 8.8.0, AA 2.10.1, Create 6.0.10; Ancient Reforging não encontrado na modlist pinada, perfil ancient condicional. Não reivindica paridade binária.

## Perfis declarados

### apothic_compats:potato_cannon/mob_effect/fleeting

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/mob_effect/fleeting.json), blob `35a9e4e4cf7965cee25f7ea3c2c2f970b677f08c`.

- Condições: `[{"type":"neoforge:mod_loaded","modid":"create"}]`.
- Codec: apotheosis:mob_effect; tipo basic_effect; categoria `apothic_compats:potato_cannon`; exclusões `[]`; pesos `{"quality":0.1,"weight":25}`.
- Efeito `minecraft:speed`; alvo `projectile_self`; stacking false; limite omitido (default do codec).

| Raridade | Duração ticks | Amplificador (zero-based) | CD base ticks |
|---|---:|---:|---:|
| apotheosis:uncommon | 100–200 (passo 20) | 0 | 0 |
| apotheosis:rare | 100–200 (passo 20) | 0 | 0 |
| apotheosis:epic | 100–200 (passo 20) | 0–1 (passo 0.25) | 0 |
| apotheosis:mythic | 100–300 (passo 20) | 0–2 (passo 0.25) | 0 |

### apothic_compats:potato_cannon/mob_effect/ancient/fleeting

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/mob_effect/ancient/fleeting.json), blob `216dfdb306ec1ba32a155f39e0a2f35846dd04e1`.

- Condições: `[{"type":"neoforge:mod_loaded","modid":"create"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Codec: apotheosis:mob_effect; tipo basic_effect; categoria `apothic_compats:potato_cannon`; exclusões `[]`; pesos `{"quality":0.1,"weight":25}`.
- Efeito `minecraft:speed`; alvo `projectile_self`; stacking false; limite omitido (default do codec).

| Raridade | Duração ticks | Amplificador (zero-based) | CD base ticks |
|---|---:|---:|---:|
| ancientreforging:ancient | 200–500 (passo 20) | 0–2 (passo 0.25) | 0 |

## Execução e targeting

[Evidência do Potato Cannon](EVIDENCE-POTATO-CANNON-6.0.10.md): snapshot por Apotheosis em EntityJoinLevelEvent; seleção getUseItem/mainhand/offhand e fallback isRanged, categoria custom não implica automaticamente isRanged. Não garante snapshot correto em todo disparo instantâneo. ProjectileImpactEvent consome instância se snapshot elegível, EntityHitResult com alvo LivingEntity; receptor é owner atual LivingEntity, não alvo atingido. Não exige AbstractArrow. [MobEffectAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java) blob 52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf. Consumidor minecraft:speed: StatusEffects, MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL 0,2 × (A+1), composição/clamp nativos. Afeta dono vivo atual, não velocidade do projétil. Referência vanilla 1.21.1 [Apotheosis 8.8.0](../✅-apotheosis/affixes/ranged/mob_effect/fleeting.md).

## Fórmulas, custo e estado

StepFunction: N=round((max-min)/step), m=min+int(N×(L+.5/N))×step; getInt trunca, default step .01. L é nível interno da instância, não raridade nem amplificador. [Dispatcher e cooldown](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): CD por receptor e ID da instância; base>0, efetivo max(1,round(base×(1-CDR do receptor))); teste inclusivo last+C>=gameTime; grava após tentativa, não só sucesso; CD=0 não consulta/grava. Stacking gera candidato duração max(antiga,nova), amplificador min(limite,antigo+1+novo), respeita update/merge nativos (cap do candidato, não teto garantido de efeito já ativo). Sem mana, charge ou custo próprio do affix; custo de disparo/recarga nativo do Create. Efeitos e cooldown permanecem nas autoridades originais; não duplicar aplicação, modificar dano final nem cobrar novamente. 20 ticks/s nominal; lag não altera números de ticks.

## Interoperabilidade e validação

Contrato de fonte pinada e SHA-1 de release; JSONs, consumidores e condições acima. Não homologado hook mutador, bridge ou QA físico; sem paridade binária verificada. Teste futuro: comparar categoria e snapshot real, hit living/nonliving, troca de arma/owner, aceitação/imunidade, CD inclusivo e amplificador. Ancient somente com dependência efetiva. NO_MUTATION.
