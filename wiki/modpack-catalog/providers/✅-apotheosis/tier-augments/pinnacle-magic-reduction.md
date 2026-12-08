# Pinnacle Magic Reduction — apotheosis:pinnacle/magic_reduction

## Identidade
Recurso independente de TierAugment `tier_augments/pinnacle/magic_reduction.json`, tipo `apotheosis:damage_reduction`, revisão 8.9.0 `7dd7cec26830074f1745529eb8f1f533092733d0`, blob `dd18c180e9fc6d5de32b8e4771ba1a8140caea12`, SHA-1 físico anterior `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`. Modlist publicada 8.8.0, sem nova paridade binária. Este ajuste já consta da tabela do [World Tier pinnacle](../world-tiers/pinnacle.md); a ficha individual delimita a identidade do registry, não nova mecânica de cast.

## Comportamento e targeting
TierAugmentRegistry.getAugments(WorldTier,Target):List seleciona tier exato e target, agrupa no reload e ordena por sort_index (ordem de apresentação, não prioridade de eventos). MONSTERS: ApothMobEvents no FinalizeSpawnEvent usa contexto de tier do jogador após tentativa de invader, aplica augments e demais passos nativos, marca TIER_AUGMENTS_APPLIED e conserva fração de HP. AdventureEvents.applyMissedTierAugments no join servidor pula se flag true; Mob usa jogador mais próximo sem limite (-1), marca se encontrou, conserva fração de HP. Não exige instanceof Monster no fallback. Mobs já ajustados não perdem o ajuste quando jogador troca tier.

## Parâmetros e efeitos
- Tier: pinnacle; target: monsters; sort_index: 500.
- damage_type: `magic`; amount: 0.15; reduction_id: `apotheosis:pinnacle/magic_reduction`.
Redução 0.15 para DamageSource que satisfaz Tags.DamageTypes.IS_MAGIC; fator isolado 0.85. DamageReductionAugment.apply grava DAMAGE_REDUCTIONS por tipo/ID via Mutable.set (clamp máximo 1, remove se <=0). AdventureEvents.onDamage LOW aplica attachment antes de gemas/afixos. applyReductions multiplica todos fatores coincidentes (produto 1−r_i), não soma. O consumidor do attachment não repete gates BYPASSES_INVULNERABILITY/BYPASSES_ENCHANTMENTS do affix; gates host independentes. Não classificar arbitrariamente qualquer feitiço como magic.

## Custos e lifecycle
Ajuste passivo, não habilidade ativada: sem mana, cooldown, carga, projétil, AOE ou consumo de item. Não depende de distância de ataque; seleção de contexto de spawn não é alcance de spell. Persistente no mob; não removido por mudança do tier do jogador.

## Integração
DamageReductionAugment.apply/remove(ServerLevelAccessor,LivingEntity):void altera attachment por ID/tipo, removendo pelo mesmo ID. TIER_AUGMENTS_APPLIED evita reaplicação no join, não comprova reconciliação de dados removidos após reload. Authority servidor/provider; NO_MUTATION, fail-closed. Não reaplicar por perk, alterar tier ou duplicar modificadores/attachments.

## Validação
[JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/tier_augments/pinnacle/magic_reduction.json), [TierAugmentRegistry](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/TierAugmentRegistry.java), [DamageReductionAugment](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/DamageReductionAugment.java), [evidência diferencial e consumidores](../WORLD-TIERS-8.9.0.md), [dossiê de individualização](../EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md). Reutilização da prova válida de 27 blobs idênticos e consumidores, sem reabrir as fichas dos cinco tiers. STATIC_TECHNICAL_CATALOG_ONLY, hook NOT_VERIFIED, QA NOT_TESTED.

## Contrato da versão declarada 8.8.0

Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. O JSON e seu blob acima também existem na revisão 8.8.0, com os mesmos parâmetros, e a cadeia específica dessa versão está demonstrada. [Evidência de versão e consumidores AA 2.10.1/AE 1.6.2](../EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md#versão-declarada-880--contrato-causal-dos-27-recursos); não transportar cap PROT_SHRED 0.90 nem novos ramos de 8.9.0. Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, sem nova inspeção binária ou QA. NO_MUTATION / fail-closed.
