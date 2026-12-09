# Pinnacle Armor Pierce — apotheosis:pinnacle/armor_pierce

## Identidade
Recurso independente de TierAugment `tier_augments/pinnacle/armor_pierce.json`, tipo `apotheosis:attribute`, revisão 8.9.0 `7dd7cec26830074f1745529eb8f1f533092733d0`, blob `a26f9a4f0c25fe8efd70b7f790cb32e4a18fdab5`, SHA-1 físico anterior `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`. Modlist publicada 8.8.0, sem nova paridade binária. Este ajuste já consta da tabela do [World Tier pinnacle](../world-tiers/pinnacle.md); a ficha individual delimita a identidade do registry, não nova mecânica de cast.

## Comportamento e targeting
TierAugmentRegistry.getAugments(WorldTier,Target):List seleciona tier exato e target, agrupa no reload e ordena por sort_index (ordem de apresentação, não prioridade de eventos). MONSTERS: ApothMobEvents no FinalizeSpawnEvent usa contexto de tier do jogador após tentativa de invader, aplica augments e demais passos nativos, marca TIER_AUGMENTS_APPLIED e conserva fração de HP. AdventureEvents.applyMissedTierAugments no join servidor pula se flag true; Mob usa jogador mais próximo sem limite (-1), marca se encontrou, conserva fração de HP. Não exige instanceof Monster no fallback. Mobs já ajustados não perdem o ajuste quando jogador troca tier.

## Parâmetros e efeitos
- Tier: pinnacle; target: monsters; sort_index: 200.
- attribute: `apothic_attributes:armor_pierce`; operation/valor: add_value / 25; modifier_id: `apotheosis:pinnacle/armor_pierce`.
Aumenta penetração de armadura em 25 pontos ADD_VALUE, atributo AA faixa 0..1000. ALCombatRules.getDamageAfterArmor lê LivingEntity responsável de DamageSource.getEntity; r=min(0.02*T,0.6) default; A1=A*(1−S*(1−r)) para S>0.001, senão A. P>0.001 → A2=A1−P*(1−r). A2<=0: D*(1+0.015*(-A2)); A2>0: D*a/(a+A2), a=10 se D<20, senão 10+(D−20)/2, antes de demais etapas; encantamento e config podem alterar. Não é dano fixo adicional, nem prot_pierce.

## Custos e lifecycle
Ajuste passivo, não habilidade ativada: sem mana, cooldown, carga, projétil, AOE ou consumo de item. Não depende de distância de ataque; seleção de contexto de spawn não é alcance de spell. Persistente no mob; não removido por mudança do tier do jogador.

## Integração
AttributeAugment.apply/remove(ServerLevelAccessor,LivingEntity):void resolve AttributeInstance, ignora se ausente; cria modificador determinístico e addOrReplacePermanentModifier pelo ID, remove pelo mesmo ID. TIER_AUGMENTS_APPLIED evita reaplicação no join, não comprova reconciliação de dados removidos após reload. Authority servidor/provider; NO_MUTATION, fail-closed. Não reaplicar por perk, alterar tier ou duplicar modificadores/attachments.

## Validação
[JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/tier_augments/pinnacle/armor_pierce.json), [TierAugmentRegistry](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/TierAugmentRegistry.java), [AttributeAugment](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/AttributeAugment.java), [evidência diferencial e consumidores](../WORLD-TIERS-8.9.0.md), [dossiê de individualização](../EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md). Reutilização da prova válida de 27 blobs idênticos e consumidores, sem reabrir as fichas dos cinco tiers. STATIC_TECHNICAL_CATALOG_ONLY, hook NOT_VERIFIED, QA NOT_TESTED.

## Contrato da versão declarada 8.8.0

Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. O JSON e seu blob acima também existem na revisão 8.8.0, com os mesmos parâmetros, e a cadeia específica dessa versão está demonstrada. [Evidência de versão e consumidores AA 2.10.1/AE 1.6.2](../EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md#versão-declarada-880--contrato-causal-dos-27-recursos); não transportar cap PROT_SHRED 0.90 nem novos ramos de 8.9.0. Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, sem nova inspeção binária ou QA. NO_MUTATION / fail-closed.
