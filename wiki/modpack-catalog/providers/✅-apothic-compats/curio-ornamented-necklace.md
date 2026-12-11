# Ornamented Necklace

**✅ Contrato técnico estático delimitado — source pinado e SHA-1 da release; condicionado a Curios/config.**

## Identidade e proveniência
Registry minecraft:item, ID apothic_compats:ornamented_necklace. Apothic Compats 0.2.4.2, Minecraft 1.21.1 / NeoForge / Java 21; JAR apothic_compats-0.2.4.2.jar, CF 8483936, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75; source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4. Sem SHA-256/paridade binária. Modlist declara Curios 9.6.1+1.21.1, Apotheosis 8.8.0 e NeoForge 21.1.250; piso Curios 21.1.265 no source, comportamento condicionado a carregamento compatível. [Evidência](EVIDENCE-CURIOS-9.6.1.md).

## Ativação, efeitos, targeting
Comp.register(IEventBus) exige curios carregado e Curios.enableCustomCurios (default true). ModCurioItem extends Item implements ICurioItem, stack máximo 1; canEquipFromUse(SlotContext,ItemStack) retorna true. Tag curios:necklace, referência opcional; slot não definido pelo addon; depende de slots do host/pack. RightClickItem do host consulta capability e inventário, slots ativos e válidos, equipa cópia no vazio e shrink count exceto creative, ou tenta troca se nenhum vazio. Sem efeito de combate/status/atributo intrínseco: equip/unequip/tick e modifiers usam default host; som de equip nativo, drop rule DEFAULT. Afixos/gems são efeitos do conteúdo aplicado.

## Parâmetros, custos, aquisição
Loot ID apothic_compats:curios/ornamented_necklace, stack1, peso20/quality5 nos cinco tiers conforme gerador, condição curios carregado; JSON não testa enableCustomCurios. Peso relativo, não chance fixa. Sem mana, CD, charges ou dano próprio. Equip move stack nativa (creative não reduz count no ramo vazio); não gera cast.

## Grafo, estado, interoperabilidade
[src/generated/resources/data/apothic_compats/affix_loot_entries/curios/ornamented_necklace.json](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affix_loot_entries/curios/ornamented_necklace.json) (blob `cbc6d71cc6eb991f9e33e492adaca666c3d3dd4b`); [src/generated/resources/data/curios/tags/item/necklace.json](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/curios/tags/item/necklace.json) (blob `324a9ea93ea6679ca76781097db4141b0d8b8a3d`); tag assignment confirmado em TagProvider; Comp, Config, ModCurioItem e CuriosProvider em [evidência](EVIDENCE-CURIOS-9.6.1.md). ModLootCategories usa tag OU item instanceof ICurio; não confundir ICurioItem com capability; grupo slot necklace, prioridade1000. Override e primeira categoria válida pertencem ao host; não presumir categoria única/slot disponível. Persistência de stack/equipamento sob Curios/Apotheosis, sem NBT próprio. Candidatos conceituais: slot group, elegibilidade, pool weight; não alterar registry ou duplicar equip/loot.

## Validação
JSON individual e blob cbc6d71cc6eb991f9e33e492adaca666c3d3dd4b recuperados, source pinado do item/geradores/consumidores 8.8.0/9.6.1; git show dos caminhos. Sem prova de binário instalado, overrides, launch ou QA. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
