# Chromatic

**Dossiê técnico estático — 11/12/2026.** `technical_perk_dossier: 1`; taxonomia `enchantment`; escopo **N2 de identidade e mecânica delimitadas abaixo**. Mutação por perk `NOT_VERIFIED / CONDITIONED`; QA físico `NOT_TESTED`. **+0 spells e +0 novas identidades**: detalha encantamento já pertencente ao inventário do provider.

## Identidade, versão e dados padrão

Provider **Apothic Enchanting**, `mod_id=apothic_enchanting`; registry **`apothic_enchanting:chromatic`**, nome de exibição separado do ID. JAR **`ApothicEnchanting-1.21.1-1.6.2.jar`**, versão 1.6.2/MC 1.21.1/NeoForge; inventário histórico e publicação com SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, SHA-256 **`652406bc2e4c2d8488c93d35d38202390897e0ec6b4bc60b4813ce2fb6ad69f6`**, 5.415.666 bytes, CurseForge **1063926/8797650**. Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`**. Registro/chave em `dev.shadowsoffire.apothic_enchanting.Ench.Enchantments`; efeito **`apothic_enchanting:chromatic`**. [Chaves][keys], [recurso exato][resource].

O recurso `data/apothic_enchanting/enchantment/chromatic.json` tem SHA-256 **`8eaa545923fb74a0c59c0a27183bfc80c09a1c3d5acb2039754465cee7b78bdc`** e bytes iguais entre o JAR consultado e o resource gerado do pin. As âncoras de bytecode abaixo foram conferidas no JAR; não equivalem a executar o modpack ou provar reprodutibilidade integral do build. [Escopo comum](../EXACT-1.6.2-N2-SCOPE.md) · [manifesto de evidência](../EXACT-1.6.2-N2-EVIDENCE.json). Prosa é factual/parafraseada; não importa código, assets ou traduções upstream.

| Campo do JSON padrão | Valor |
|---|---|
| Nível máximo / peso | 1 / 5 |
| Custo mínimo de seleção no nível L | 25+0×(L−1) |
| Custo máximo de seleção | 200+0×(L−1) |
| Anvil cost | 2 |
| Itens suportados / slots declarados | `#c:tools/shear` / `hand` |

Esses custos são metadados de enchanting/anvil, **não mana, dano, cooldown ou débito por proc**. Tags/JSONs e limites efetivos carregados podem mudar por datapack/config; nível máximo padrão não prova um cap universal dos comandos/modifiers. O resource do provider inclui este ID em `minecraft:non_treasure`; isso não garante uma rota Survival nem a rolagem final de um item. [Dados][resource], [tag][non-treasure].

## Trigger, transformação e aleatoriedade

`mixin.IShearableMixin#apoth_handleShearEnchantments` injeta em **IShearable.onSheared, RETURN, cancellable=true, require 1**, e atua só quando o objeto é Sheep e level não é client. Ordem real: **applyExploitation → applyChromatic → applyGrowthSerum**. O player pode ser null; o helper não exige owner, profissão, nível de HP ou jogador específico. Supported_items/hand descrevem a aplicação padrão do enchant; o consumidor procura CHROMATIC no item passado. [Injeção][mixin], [helper][shears].

`enchantments.ShearsEnchantments#applyChromatic(Sheep,ItemStack,List)` faz cópia mutável se a lista ainda não for ArrayList. Para **cada posição da lista cuja stack é #minecraft:wool**, sorteia `sheep.getRandom().nextInt(16)`, resolve DyeColor.byId e mapa das 16 cores vanilla e **substitui por `new ItemStack(woolDaCor)`**. Isso cria **count 1 e dados default**: não preserva count/components da stack de entrada. Ovelha não é tingida; drops não-WOOL ficam intactos. Não adiciona uma segunda stack por cor nem escolhe uma só cor para a lista inteira. [Mapa e substituição][shears].

Cada uma das 16 cores tem 1/16 por posição antes de outros mods, usando RNG da ovelha; sem escala por nível, charge, duração ou cooldown. Se Worker Exploitation ampliou a lista antes, as posições extras também podem receber cores independentes. Não chamar o resultado final de “dobro de unidades de lã” sem considerar essa substituição unitária. Fortune/exploitation e Growth são consumidores distintos da mesma tosquia; seu dano/regrowth não é efeito de Chromatic. [Ordem][mixin].

## Parâmetros e integração

| Eixo | Contrato e limite |
|---|---|
| Alvo / seleção | Uma Sheep na chamada de tosquia; transformação da lista devolvida. Nenhum scan/LOS/range novo. Alcance de interação pertence a IShearable/caller. |
| Resultado | Wool aleatória por stack elegível; count 1 novo; sem duração de buff, mudança permanente de cor da Sheep ou dano próprio. |
| Custo / escala | Max_level1, component Unit; sem recurso/cooldown/durabilidade extra cobrados no helper. Custo normal das shears permanece com o caller. |
| Geometria | Sem projétil, raio, cone, summon, bloco modificado ou hitbox; **N/A** para dano/área ofensiva. |
| Mutabilidade | **B / component e hook interno reais**; não é API pública de loot per-player homologada. Trocar RNG/cores/count por perk **CONDITIONED**; dados globais não são valores isolados por jogador. |
| Deduplicação | Tosquia→Exploitation→Chromatic→Growth→lista terminal. Sem segundo drop/cast/mastery criado pelo observer Black Arcana. |

Assinatura ocupada: randomização de lã gerada por tosquia sem tingir o animal. Uma proposta original precisa diferença funcional além de cor/nome/VFX. Apothic/NeoForge possuem transformação/equipamento; RPG mantém progressão contratada; Black Arcana não replica o pipeline.

## Validação N2 e QA delimitada

Resource JSON exato conferido. No JAR, `ShearsEnchantments#applyChromatic` tem **@72 nextInt16, @88 constructor ItemStack unitário**; IShearableMixin contém a injeção/ordem acima. [Source][shears], [selo](../EXACT-1.6.2-N2-EVIDENCE.json). N2 estático fechado para esse recorte; QA pendente de tosquia real/playernull/dispenser, efeitos de Fortune/Exploitation, stacks WOOL com count/components especiais, sheep modificada e outros mixins. Comportamento de outras entidades shearable não é generalizado a partir deste gate Sheep.

[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L352-L365
[effects]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L261-L315
[non-treasure]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L1-L23
[resource]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/chromatic.json#L1-L23
[mixin]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/IShearableMixin.java#L21-L38
[shears]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/ShearsEnchantments.java#L20-L55
