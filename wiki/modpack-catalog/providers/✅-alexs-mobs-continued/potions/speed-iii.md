# Speed III

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** Poção própria que fornece o efeito vanilla de velocidade; não é um novo MobEffect, feitiço ou cast.

## 1. Identidade e proveniência

Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry `minecraft:potion`, ID `alexsmobs:speed_iii`. JAR publisher `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist publicada registra 2.1.13; esta prova é exclusivamente do publisher 2.3.0, coincidente com fingerprint físico histórico.

`com.github.alexthe666.alexsmobs.effect.AMEffectRegistry`, classfile SHA-256 `9a0b1e6f0dcc2f3df9599371b035878725721ccea51f7c329392181236ef805f`. <clinit>()V @429–443: POTION_DEF_REG, string speed_iii, invokedynamic #24, register, SPEED_III_POTION. Factory lambda$static$24()Potion. Code SHA-256 do <clinit> `70334408ea0ab9c9fd120832e3719660a35e94c64103139fea597f1bf701c137`.

## 2. Aquisição e custo

`registerBrewingRecipes0(PotionBrewing.Builder)V` @420–461 cria ProperBrewingRecipe com input Items.POTION contendo Potions.STRONG_SWIFTNESS; ingrediente Ingredient.of(AMItemRegistry.GAZELLE_HORN); output Items.POTION contendo SPEED_III_POTION. A receita é adicionada ao builder (addBrewing). Não é receita de mesa de crafting, não é efeito concedido automaticamente ao obter o chifre.

`createPotion(Holder)ItemStack` usa PotionContents.createItemStack(Items.POTION, holder); overload Supplier resolve BuiltInRegistries.POTION.wrapAsHolder. `ProperBrewingRecipe.isInput(ItemStack)Z` exige stack não nulo, isSameItem e isSameItemSameComponents com o input armazenado. Não presumir que poção splash/lingering ou variante de duração passa pelo mesmo comparador. Custo de ingrediente, combustível, tempo de brewing, consumo e distribuição do output são do host; não há mana/cooldown próprios.

## 3. Efeito, targeting e parâmetros

Factory @0–27 constrói array de uma MobEffectInstance com MobEffects.MOVEMENT_SPEED, duration=2200, amplifier=2 (nível visual III). `potion(String,MobEffectInstance[])Potion` delega ao construtor Potion(array); parâmetro String não é usado no corpo. Duração nominal 110 segundos a 20 TPS, não duração real garantida sob lag/efeitos concorrentes. O alvo/forma de entrega depende do item e do host; não existe AOE, seleção de alvo ou callback de movimento autônomo do provider nessa factory. Não afirmar multiplicador de velocidade ou velocidade final antes de fechar atributo/effect do host exato.

## 4. Estado e integração

Identidade da poção e dados declarativos são do provider; PotionContents, consumo, combinação de efeitos, variantes, lifecycle e atributos são host-native. Parâmetros observáveis para futuras perks: seleção de poção, duração e amplifier fornecidos pela factory, input/ingrediente/output da rota. Não duplicar receita, custo, aplicação ou atributos. Sem hook mutador homologado; NO_MUTATION / fail-closed.

## 5. Evidência e lacuna

[Auditoria](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; independent.json e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27, recalculados. Code SHA-256: factory bfd71ef5b97b96dd656a3346d1344ce3b57b271db0db0cfd833b313adfab1545; registerBrewingRecipes0 a623cdb03fbf485290c4f8aa1219f164fe02e3f948d7030bfc3bd28f4b8a6e8e; potion b1155a1b9e7746e2900edf11226ac4568421f711c527db67705bd3f2f2023262; ProperBrewingRecipe.isInput a5bb4018a6072364371c92318659fbcf8cca9c118c70935e4bb0ad24731ead18.

Lacunas materiais: ID do ingrediente via registry factory, contrato host do efeito de velocidade e correspondência do publisher 2.1.13 selecionado pela modlist. Não promover certificado antes de fechar essas lacunas. As outras 14 variantes de Potion são agregadas nas seis fichas de MobEffect próprias, como produtores com duração/amplifier, sem duplicação de identidade de efeito.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
