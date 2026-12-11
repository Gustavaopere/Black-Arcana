# Affix Armor Mob Effect Inebriation

**Estado:** ⚠️ parcial — perfil regular/ancient e consumidor nativo comprovados; consumidor final e certificado pendentes. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Identidade e versão

Apothic Compats 0.2.4.2, mod ID apothic_compats, Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. JAR apothic_compats-0.2.4.2.jar, CF 8483936, SHA-1 `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`. Apotheosis 8.8.0 declarado; build original addon 8.6.0. Regular e ancient têm IDs de dados distintos e são agrupados por perfil funcional sem presumir equivalência ou ativação.

## `apothic_compats:armor/mob_effect/inebriation`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/mob_effect/inebriation.json), blob `554077e3b12a8493cd3e01027339aa678d9eee19`.
- Codec `apotheosis:mob_effect`; condições `[{"type":"neoforge:mod_loaded","modid":"aether"}]`.
- Categorias de item: `["apotheosis:leggings","apotheosis:boots"]`; definição: `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Efeito `aether:inebriation`; gatilho/alvo `hurt_attacker`; stacking true; teto de amplificador 3 (zero-based).

| Raridade | Duração (ticks) | Amplificador | CD (ticks) |
|---|---|---|---|
| apotheosis:rare | 80–160; step 20 | 0 (constante) | 80 |
| apotheosis:epic | 120–200; step 20 | 0 (constante) | 80 |
| apotheosis:mythic | 160–240; step 20 | 0–1; step 0.125 | 80 |

## `apothic_compats:armor/mob_effect/ancient/inebriation`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/mob_effect/ancient/inebriation.json), blob `3097deec38f0bfd71bce102600f5fed58a970107`.
- Codec `apotheosis:mob_effect`; condições `[{"type":"neoforge:mod_loaded","modid":"aether"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Categorias de item: `["apotheosis:leggings","apotheosis:boots"]`; definição: `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Efeito `aether:inebriation`; gatilho/alvo `hurt_attacker`; stacking true; teto de amplificador 3 (zero-based).

| Raridade | Duração (ticks) | Amplificador | CD (ticks) |
|---|---|---|---|
| ancientreforging:ancient | 200–280; step 20 | 1–2; step 0.125 | 80 |

## Comportamento, targeting e parâmetros

[MobEffectAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java), blob `52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf`: canApplyTo requer tipo elegível (ou conjunto vazio) e raridade presente. doPostHurt(AffixInstance,LivingEntity,DamageSource) para HURT_ATTACKER seleciona source.getEntity() se LivingEntity; não exige entidade direta. applyEffect(LivingEntity,LootRarity,float) rejeita cliente e CD ativo por entidade e ID do affix. Se efeito existente e stacking=true, duração=max(atual,calculada), amplificador=min(3, atual+1+calculado), mantém ambient/visible, atualiza instância e dispara callbacks do efeito; senão solicita addEffect. CD 80t = 4s a 20TPS; não presumir que addEffect foi aceito. Não confundir amplificador 3 com nível III: zero-based = IV. Duração e amplificador são StepFunction.getInt(L).

L é nível interno da instância de affix, não XP. StepFunction e parâmetros de raridade são autoridade Placebo/Apotheosis; valores constantes/intervalos e passos explicitados acima. Passos omitidos dependem do codec stock; não inferir valor final de dano/atributo/efeito sem consumidor específico.

## Custos, estado e interoperabilidade

Sem mana, charges ou cast próprio. Cooldown pertence ao alvo do efeito por ID de affix; não duplicar proc nem estado de CD. Custos nativos de equipamento/ataque/quebra continuam aplicáveis. Persistência de affix/raridade/nível pertence ao item e ao host. Ponto de leitura: instância, categoria, atributo/efeito e parâmetros. Sem hook homologado; não alterar runtime ou criar duplicata de recurso. Ancient exige ancientreforging e mod-alvo; não presumir presença. Fonte e blobs reproduzíveis via git show no commit fixado. Sem identidade binária ou QA física; falta cadeia material do status do host correspondente, incluindo condições e efeitos downstream, antes de certificação.
