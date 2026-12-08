# Frontier Max Eterna — apotheosis:frontier/max_eterna

## Identidade
Recurso independente de TierAugment `tier_augments/frontier/max_eterna.json`, tipo `apotheosis:attribute`, revisão 8.9.0 `7dd7cec26830074f1745529eb8f1f533092733d0`, blob `57bc6b00c1c8fd5d790d5dbaa29c6012ee405f9a`, SHA-1 físico anterior `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`. Modlist publicada 8.8.0, sem nova paridade binária. Este ajuste já consta da tabela do [World Tier frontier](../world-tiers/frontier.md); a ficha individual delimita a identidade do registry, não nova mecânica de cast.

## Comportamento e targeting
TierAugmentRegistry.getAugments(WorldTier,Target):List seleciona tier exato e target, agrupa no reload e ordena por sort_index (ordem de apresentação, não prioridade de eventos). PLAYERS: WorldTier.setTier(Player,WorldTier):void remove ajustes do tier antigo, aplica os do novo para ServerPlayer, marca TIER_AUGMENTS_APPLIED e sincroniza. Mesmo tier fora de tutorial retorna. AdventureEvents.applyMissedTierAugments no join servidor aplica se flag false e marca true. Desbloqueio por advancement e gates do payload no contrato World Tier; não são consumo. Comando administrativo tem caminho próprio.

## Parâmetros e efeitos
- Tier: frontier; target: players; sort_index: 90.
- attribute: `apothic_enchanting:max_eterna`; operation/valor: add_value / -55; modifier_id: `apotheosis:frontier/max_eterna`.
ModLoadedCondition exige apothic_enchanting. Base MAX_ETERNA 100, faixa [0,100]; ADD_VALUE -55 dá teto isolado 45. EnchantmentTableStats.eterna(Player)=min(Eterna da mesa, atributo agregado); tableEterna() bruto não muda. ApothEnchantmentMenu.slotsChanged usa piso 1.5 apenas para custo, infusão consulta Eterna pessoal sem piso; Raven valida inteiro no intervalo [0,max]. Consumidores AE 1.6.2/1.6.4 com blobs iguais comprovados no dossiê. Não é Eterna garantida, custo de mana ou tier acumulativo.

## Custos e lifecycle
Ajuste passivo, não habilidade ativada: sem mana, cooldown, carga, projétil, AOE ou consumo de item. Não depende de distância de ataque; seleção de contexto de spawn não é alcance de spell. Removido na troca nativa de tier; não acumular níveis anteriores.

## Integração
AttributeAugment.apply/remove(ServerLevelAccessor,LivingEntity):void resolve AttributeInstance, ignora se ausente; cria modificador determinístico e addOrReplacePermanentModifier pelo ID, remove pelo mesmo ID. TIER_AUGMENTS_APPLIED evita reaplicação no join, não comprova reconciliação de dados removidos após reload. Authority servidor/provider; NO_MUTATION, fail-closed. Não reaplicar por perk, alterar tier ou duplicar modificadores/attachments.

## Validação
[JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/tier_augments/frontier/max_eterna.json), [TierAugmentRegistry](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/TierAugmentRegistry.java), [AttributeAugment](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/AttributeAugment.java), [evidência diferencial e consumidores](../WORLD-TIERS-8.9.0.md), [dossiê de individualização](../EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md). Reutilização da prova válida de 27 blobs idênticos e consumidores, sem reabrir as fichas dos cinco tiers. STATIC_TECHNICAL_CATALOG_ONLY, hook NOT_VERIFIED, QA NOT_TESTED.

## Contrato da versão declarada 8.8.0

Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. O JSON e seu blob acima também existem na revisão 8.8.0, com os mesmos parâmetros, e a cadeia específica dessa versão está demonstrada. [Evidência de versão e consumidores AA 2.10.1/AE 1.6.2](../EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md#versão-declarada-880--contrato-causal-dos-27-recursos); não transportar cap PROT_SHRED 0.90 nem novos ramos de 8.9.0. Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, sem nova inspeção binária ou QA. NO_MUTATION / fail-closed.
