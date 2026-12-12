# Growth Serum

**Dossiê técnico estático — 11/12/2026.** `technical_perk_dossier: 1`; taxonomia `enchantment`; escopo **N2 de identidade e mecânica delimitadas abaixo**. Mutação por perk `NOT_VERIFIED / CONDITIONED`; QA físico `NOT_TESTED`. **+0 spells e +0 novas identidades**: detalha encantamento já pertencente ao inventário do provider.

## Identidade, versão e dados padrão

Provider **Apothic Enchanting**, `mod_id=apothic_enchanting`; registry **`apothic_enchanting:growth_serum`**, nome de exibição separado do ID. JAR **`ApothicEnchanting-1.21.1-1.6.2.jar`**, versão 1.6.2/MC 1.21.1/NeoForge; inventário histórico e publicação com SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, SHA-256 **`652406bc2e4c2d8488c93d35d38202390897e0ec6b4bc60b4813ce2fb6ad69f6`**, 5.415.666 bytes, CurseForge **1063926/8797650**. Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`**. Registro/chave em `dev.shadowsoffire.apothic_enchanting.Ench.Enchantments`; efeito **`apothic_enchanting:growth_serum`**. [Chaves][keys], [recurso exato][resource].

O recurso `data/apothic_enchanting/enchantment/growth_serum.json` tem SHA-256 **`2bd4bfee87c9216b91fd50a8dc0aa89a978b1cf88cea3eb42b1b61118c38bb52`** e bytes iguais entre o JAR consultado e o resource gerado do pin. As âncoras de bytecode abaixo foram conferidas no JAR; não equivalem a executar o modpack ou provar reprodutibilidade integral do build. [Escopo comum](../EXACT-1.6.2-N2-SCOPE.md) · [manifesto de evidência](../EXACT-1.6.2-N2-EVIDENCE.json). Prosa é factual/parafraseada; não importa código, assets ou traduções upstream.

| Campo do JSON padrão | Valor |
|---|---|
| Nível máximo / peso | 1 / 1 |
| Custo mínimo de seleção no nível L | 40+0×(L−1) |
| Custo máximo de seleção | 200+0×(L−1) |
| Anvil cost | 10 |
| Itens suportados / slots declarados | `#c:tools/shear` / `hand` |

Esses custos são metadados de enchanting/anvil, **não mana, dano, cooldown ou débito por proc**. Tags/JSONs e limites efetivos carregados podem mudar por datapack/config; nível máximo padrão não prova um cap universal dos comandos/modifiers. O resource do provider inclui este ID em `minecraft:non_treasure`; isso não garante uma rota Survival nem a rolagem final de um item. [Dados][resource], [tag][non-treasure].

## Trigger e resultado efetivo

`mixin.IShearableMixin#apoth_handleShearEnchantments` injeta no **RETURN de IShearable.onSheared**, cancellable true/require 1, exclusivamente para **Sheep no servidor**. Depois de processar Worker Exploitation e Chromatic na lista de drops, chama `enchantments.ShearsEnchantments#applyGrowthSerum(Sheep,ItemStack)`. Não é evento de crescimento de planta, bebê ou tick de cooldown. Não exige player não nulo, owner ou comida no helper. [Caller][mixin], [método][growth].

`applyGrowthSerum` busca `EnchantmentHelper.getHighestLevel(shears,GROWTH_SERUM)`; se existe Pair e **`sheep.getRandom().nextFloat()<=pair.first`**, chama **`sheep.setSheared(false)`**. O valor padrão é **0.5**, portanto 50% nominal de regrowth imediato, com comparação inclusiva literal. O segundo campo do Pair (nível) não participa de multiplicação nem de duração. O component usa **Codec.floatRange(.001,1)**; é limite de representação do dado, não um timer e não uma garantia de cinquenta usos alternados. [Effect type][effects], [consumidor][growth].

O resultado é mudar o flag de tosquia para false na mesma Sheep. **Não adiciona uma nova lista de lã nem tosquia novamente**; a lista já produzida pelo caller permanece a mesma desta etapa. Pode permitir futura tosquia do animal sem esperar a rota normal de regrowth, mas frequência/eligibilidade futura pertencem ao host e à interação efetiva. Sem heal, dano, mudança de cor ou entidade nova próprios. Chromatic altera drops antes; dano de Worker Exploitation não pertence a Growth Serum.

## Matriz de parâmetros e integração

| Eixo | Contrato e limite |
|---|---|
| Nível / chance | Max_level padrão 1, dado float .5; codec .001..1. RNG da própria Sheep, um teste por chamada elegível; sem clamp adicional ou scaling por nível no helper. |
| Target / alcance / LOS | Sheep da chamada, self da operação de regrowth; sem scan, área ou alcance próprio. Range de interação/seleção **N/A local**. |
| Tempo / recurso | Imediato após onSheared; sem duração de MobEffect, mana/HP/item ou cooldown extra no helper. Desgaste normal das shears e futura tosquia continuam no caller. |
| Geometria / dano | Nenhum projétil, raio, cone, summon ou transformação de bloco; sem dano/heal/DamageSource próprios. **N/A** para essas escalas. |
| Hook de perk | **B / component e injeção reais identificados**, não API pública de setter de regrowth per-player homologada. Alterar probabilidade/destino **CONDITIONED**; não chamar setSheared novamente via observer. |
| Lifecycle / causalidade | Tosquia aceita→drop transformations→teste Growth→flag. Sem cast UUID ou ledger de procs; save/merge de flag é Sheep/host-owned, não cópia Black Arcana. |

Assinatura ocupada: chance de restaurar imediatamente a lã de uma ovelha após tosquia, mantendo aquela lista de drops. Outro nome/cor/VFX não basta para rito ou magia nova. Apothic/NeoForge/Sheep mantêm o efeito e interação; RPG possui progressão contratada e Black Arcana seu runtime.

## Validação N2 e QA delimitada

JSON exato e corpo no JAR: `ShearsEnchantments#applyGrowthSerum` **@16 RNG nextFloat/@37 setSheared(false)**; caller server/Sheep no mixin, executado depois de Exploitation/Chromatic. [Âncoras](../EXACT-1.6.2-N2-EVIDENCE.json), [source][mixin]. N2 fecha o dado, gate e mudança de flag observados. QA físico separado: tosquia vanilla/modded/dispenser/playernull, efeito em cada hand, retorno da tosquia sem drops, Fortune/Exploitation/Chromatic juntos, spam de interação e persistência/save. Não generaliza regrowth para todas as entidades IShearable ou para crops.

[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L352-L365
[effects]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L261-L315
[non-treasure]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L1-L23
[resource]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/growth_serum.json#L1-L24
[mixin]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/IShearableMixin.java#L21-L38
[growth]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/ShearsEnchantments.java#L68-L73
