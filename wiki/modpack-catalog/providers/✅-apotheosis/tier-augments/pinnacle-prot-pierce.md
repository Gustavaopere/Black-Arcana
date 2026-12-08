# Pinnacle Prot Pierce — apotheosis:pinnacle/prot_pierce

## Identidade
Recurso independente de TierAugment `tier_augments/pinnacle/prot_pierce.json`, tipo `apotheosis:attribute`, revisão 8.9.0 `7dd7cec26830074f1745529eb8f1f533092733d0`, blob `a5bf5a6a72f61ba86807a7ff0ab760ab72c114ee`, SHA-1 físico anterior `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`. Modlist publicada 8.8.0, sem nova paridade binária. Este ajuste já consta da tabela do [World Tier pinnacle](../world-tiers/pinnacle.md); a ficha individual delimita a identidade do registry, não nova mecânica de cast.

## Comportamento e targeting
TierAugmentRegistry.getAugments(WorldTier,Target):List seleciona tier exato e target, agrupa no reload e ordena por sort_index (ordem de apresentação, não prioridade de eventos). MONSTERS: ApothMobEvents no FinalizeSpawnEvent usa contexto de tier do jogador após tentativa de invader, aplica augments e demais passos nativos, marca TIER_AUGMENTS_APPLIED e conserva fração de HP. AdventureEvents.applyMissedTierAugments no join servidor pula se flag true; Mob usa jogador mais próximo sem limite (-1), marca se encontrou, conserva fração de HP. Não exige instanceof Monster no fallback. Mobs já ajustados não perdem o ajuste quando jogador troca tier.

## Parâmetros e efeitos
- Tier: pinnacle; target: monsters; sort_index: 300.
- attribute: `apothic_attributes:prot_pierce`; operation/valor: add_value / 20; modifier_id: `apotheosis:pinnacle/prot_pierce`.
Aumenta penetração de proteção em 20 pontos ADD_VALUE, atributo AA faixa 0..34. ALCombatRules.getDamageAfterProtection aplica protection shred primeiro, depois pierce sobre os pontos de proteção; consumidor usa atacante LivingEntity de DamageSource. Fórmula default da fração de dano tomado = 1−min(0.025*protPoints,0.85), após as reduções e gates do host; proteção shred tem teto 0.9 na AA 2.11.0. Não altera armadura persistentemente, nem equivale a ignorar toda proteção ou dano direto. Ver prova exata de proteção no dossiê físico.

## Custos e lifecycle
Ajuste passivo, não habilidade ativada: sem mana, cooldown, carga, projétil, AOE ou consumo de item. Não depende de distância de ataque; seleção de contexto de spawn não é alcance de spell. Persistente no mob; não removido por mudança do tier do jogador.

## Integração
AttributeAugment.apply/remove(ServerLevelAccessor,LivingEntity):void resolve AttributeInstance, ignora se ausente; cria modificador determinístico e addOrReplacePermanentModifier pelo ID, remove pelo mesmo ID. TIER_AUGMENTS_APPLIED evita reaplicação no join, não comprova reconciliação de dados removidos após reload. Authority servidor/provider; NO_MUTATION, fail-closed. Não reaplicar por perk, alterar tier ou duplicar modificadores/attachments.

## Validação
[JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/tier_augments/pinnacle/prot_pierce.json), [TierAugmentRegistry](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/TierAugmentRegistry.java), [AttributeAugment](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/AttributeAugment.java), [evidência diferencial e consumidores](../WORLD-TIERS-8.9.0.md), [dossiê de individualização](../EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md). Reutilização da prova válida de 27 blobs idênticos e consumidores, sem reabrir as fichas dos cinco tiers. STATIC_TECHNICAL_CATALOG_ONLY, hook NOT_VERIFIED, QA NOT_TESTED.

## Contrato da versão declarada 8.8.0

Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. O JSON e seu blob acima também existem na revisão 8.8.0, com os mesmos parâmetros, e a cadeia específica dessa versão está demonstrada. [Evidência de versão e consumidores AA 2.10.1/AE 1.6.2](../EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md#versão-declarada-880--contrato-causal-dos-27-recursos); não transportar cap PROT_SHRED 0.90 nem novos ramos de 8.9.0. Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, sem nova inspeção binária ou QA. NO_MUTATION / fail-closed.
