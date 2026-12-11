# Rarity Override Bracelet

**✅ Contrato técnico estático delimitado — fonte pinada e categoria condicionada a Curios.**

## Identidade e proveniência

Apothic Compats 0.2.4.2, Minecraft 1.21.1/NeoForge 21.1.250/Java 21; JAR apothic_compats-0.2.4.2.jar, CF 8483936, SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75; source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4. Registry rarity_override, codec apotheosis:rarity_override; categoria apothic_compats:bracelet. ID regular apothic_compats:apothic_compats/bracelet, ID Ancient ancientreforging:apothic_compats/bracelet. [JSON regular](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/rarity_override/apothic_compats/bracelet.json) blob 466d217e268b711de473dc82d5b22243fa4f1a22; [JSON Ancient](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/ancientreforging/rarity_override/apothic_compats/bracelet.json) blob c7ba82de7d426ad60b3efbdca95ba6ee1cedcd9d. [Evidência](EVIDENCE-RARITY-OVERRIDES-0.2.4.2.md).

## Ativação, condições e targeting

RarityOverrideProvider.generate → addOverride/addAncientOverride. Regular exige ausência de Ancient Reforging; variante Ancient presença, sem gate Curios explícito em ambas. ModLootCategories.registerLootCategories(IEventBus) registra apothic_compats:bracelet somente com curios carregado: tag curios:bracelet OR item instanceof ICurio, grupo BRACELET, prioridade 1000. LootCategory.forItem usa override de data map antes do primeiro predicado válido. Não equivale a slot disponível nem exclusividade. RarityOverrideRegistry.validateItem exige categoria não-NONE idêntica à derivada da chave. Risco de categoria ausente sem Curios. Curios 9.6.1+1.21.1 tem piso NeoForge 21.1.265 no source; modlist declara 21.1.250. Ancient Reforging ausente. Não afirmar carregamento efetivo.

## Efeitos, parâmetros e custos

Substitui lista stock de regras da categoria/raridade. Ordem: STAT obrigatórias, STAT extra condicional, sockets. Uncommon 1 + 50%, sockets 0–1; rare 2 + 15%, sockets 1–1; epic 2 + 50%, sockets 1–2; mythic 3, sockets 2–2; Ancient (variante condicionada) 3 + 10%, sockets 2–3. Common mantém regras stock. ChancedLootRule compara nextFloat <= chance; SocketLootRule sorteia inteiro inclusivo e somente eleva valor existente, clamp 0..16. AffixLootRule usa WeightedRandom com elegibilidade por tipo, categoria, raridade e compatibilidade, tier/luck; pool vazio ou peso total zero não aplica. Nível nextFloat, upgrade ignora <=0, conserva máximo existente e clamp 0..2. Tentativas não garantem afixos distintos/sucesso; sockets não equivalem a gemas. N/A dano, cura, targeting vivo, AOE, cast, mana, charges, cooldown e custo próprios.

## Grafo, estado, interoperabilidade

Host 8.8.0 e825cd9dcb9a6fff5e163659812ff32390e343a6: RarityOverrideRegistry.getOverride(LootCategory), LootRarity.getRules(LootCategory), LootController.createLootItem(ItemStack,LootCategory,LootRarity,GenContext), LootRule.execute(ItemStack,LootRarity,GenContext), AffixLootRule, ChancedLootRule, SocketLootRule, ItemAffixes.Builder.upgrade, SocketHelper.setSockets. Assinaturas/blobs e fórmulas em [evidência](EVIDENCE-RARITY-OVERRIDES-0.2.4.2.md). Host grava raridade, AFFIXES e SOCKETS no ItemStack; perfil recarregável sem estado, owner/caster, persistência ou rede próprios. Duplicata de categoria substitui registro no mapa e gera warning; prioridade externa não demonstrada. Candidatos conceituais: categoria, tentativas, chance e sockets; não duplicar pipeline nem presumir hook.

## Validação

JSONs regular e Ancient recuperados diretamente; comparar os blobs e git show nos SHAs fixados. Sem paridade binária SHA-256, config efetiva, ordem de datapacks, launch ou QA. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
