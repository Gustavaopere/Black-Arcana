# Speed III

**✅ Contrato técnico estático N2 certificado — publisher primário 2.1.13.** Poção própria que fornece o efeito vanilla de velocidade; não é um novo MobEffect, feitiço ou cast.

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

static_technical_contract=COMPLETE_PERK_READY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Complemento causal primário 2.1.13 — 06/12/2026 (ainda parcial)

Publisher primário documentado pela modlist: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Prova histórica 2.3.0 preservada separadamente; não representa nova verificação física.

AMEffectRegistry primário SHA-256 caa7c7ec0234e7f7321fdaf5bdfc557498a434662d5fccf2ed5dfe15b5bac6f1, <clinit> Code 70334408ea0ab9c9fd120832e3719660a35e94c64103139fea597f1bf701c137, factory lambda$static$24()Potion Code bfd71ef5b97b96dd656a3346d1344ce3b57b271db0db0cfd833b313adfab1545, MobEffects.MOVEMENT_SPEED 2200 ticks amp2. registerBrewingRecipes0 Code a623cdb03fbf485290c4f8aa1219f164fe02e3f948d7030bfc3bd28f4b8a6e8e @420–461 confirma STRONG_SWIFTNESS + Ingredient.of(GAZELLE_HORN) -> SPEED_III_POTION. AMItemRegistry.<clinit> Code 4dc3e8f5633bf7c1ec4651822f3b62b73a3594673826389a10c6f9239a855eb4 @778–789 vincula string gazelle_horn ao campo GAZELLE_HORN; bootstrap #105. ProperBrewingRecipe SHA-256 ef891795731e8295920d28916e6c8549e5031f20c9432211f6220388a5429426, ctor Code 54caa8d4f77c59f552cba0d8996c90b9b35859bfadc4162afecec22916be3f80 passa ingrediente de item, ingrediente e saída ao BrewingRecipe e retém template; isInput Code 44b6776a250c5311b2f707419b344514cc9d1885ce6be7d4b8caef13d81ec99c @0–33 rejeita null, exige isSameItem e isSameItemSameComponents. addBrewing Code b7daa650a02ed012da94adcbb79d5d005fc7e65bf681510c1c03ffdf2d5f17d7 chama PotionBrewing.Builder.addRecipe(IBrewingRecipe). Confirmado em 2.1.13, não mera transferência do publisher novo.

Fronteira host NeoForge 21.1.250: [dossiê de brewing do host](../../✅-alexs-caves-continued/EXACT-POTION-REGISTRY-BREWING-1.0.10.md), prova genérica de BrewingRecipe.getOutput: isInput + isIngredient(Ingredient.test) -> cópia de saída ou EMPTY; BrewingRecipeRegistry exige frasco não vazio count1 e ingrediente não vazio, escolhe primeira saída não vazia. BrewingStandBlockEntity: fuel=20 por blaze powder, fuel-- ao iniciar ciclo, brewTime=400; até três frascos, evento de tentativa pode cancelar, ingrediente consumido uma vez pelo ciclo, restos tratados pelo host. Não alegar reembolso em cancelamento, nem disponibilidade normal sem dados do pack. Reaproveitamento apenas de host, não de código ou parâmetros de outro provider.

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.

Lacuna residual: janela exata de registro de MOVEMENT_SPEED vanilla e modifier associado ainda não retida; efeitos efetivos não certificados. PARTIAL / NO_MUTATION.

## Fechamento N2 por evidência residual — 06/12/2026

Publisher primário 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; sem nova confirmação física.

**identity:** alexsmobs:speed_iii, registry POTION; AMEffectRegistry 2.1.13 SHA-256 caa7c7ec0234e7f7321fdaf5bdfc557498a434662d5fccf2ed5dfe15b5bac6f1, <clinit> @429–443, factory $24 Code bfd71ef5b97b96dd656a3346d1344ce3b57b271db0db0cfd833b313adfab1545. Uma poção própria, efeito vanilla minecraft:speed.

**behavior:** Factory fornece MobEffects.MOVEMENT_SPEED, 2200 ticks, amp2. Host MobEffects.<clinit> Code 9a80a4e242dd9ce9a7522771c169b4ce8c1486aed1a8ea4d1b1b7a10ddf3793b @0–34 registra speed BENEFICIAL cor3402751 e modifier minecraft:effect.speed de MOVEMENT_SPEED, base 0.20000000298023224d ADD_MULTIPLIED_TOTAL. MobEffect.AttributeTemplate.create sem curva escala base*(amp+1); AttributeInstance.calculateValue multiplica fatores (1+amount) após aditivos/multiplicadores de base. Fator isolado 1.6000000089406967, não velocidade absoluta ou efeito garantido.

**parameters:** 2200 ticks=110s nominais a 20 TPS, amp2 (III), amount nominal 0.6000000089406967d. Attributes.<clinit> Code 123b66eb8aeaa324076acefa5df822b5cdc6afca8c06e3b9537f56821e0c8763 @562–590 registra PercentageAttribute generic.movement_speed, args default0.7, min0, max1024, scale1000, syncable true. Não confundir escala de apresentação/default registry com velocidade do Player. O contrato prova modifier e composição, não limite efetivo sob subclass/transformações/config concorrente.

**targeting:** Poção padrão Items.POTION; payload único MobEffectInstance. Nenhuma seleção ou área própria; portador da entrega host. Duração/amplifier fornecidos, aplicação/combinação host; não garantir splash/lingering com mesma duração. Fronteiras host de consumo e brewing já provadas no dossiê compartilhado NeoForge 21.1.250.

**costs:** STRONG_SWIFTNESS + alexsmobs:gazelle_horn → SPEED_III_POTION; registerBrewingRecipes0 Code a623cdb03fbf485290c4f8aa1219f164fe02e3f948d7030bfc3bd28f4b8a6e8e @420–461; ProperBrewingRecipe.isInput exige mesmo item e componentes. Ingrediente por ciclo, fuel e 400 ticks seguem host documentado acima; não mana/cooldown próprio.

**integration:** MobEffects class SHA-256 b807b3b49d22d6a390477a08e46c8682ba36e335863b3824b0373c622977463e; Attributes class efb890ebb672cf92ae5c6eceaf33af530de1278c8cb1afb8f3bb9a62e756eefa. Reutilização host do relatório final-consumers.json SHA-256 a03b06df24e8f4a8d196349b5e963eb809024a429da8de1b4d52bc725e5a47cd: MobEffect.AttributeTemplate.create Code b43553f6582db0a33bcbe7642ae08de27adb4dfe35d1f04bfaf2f4be00916ada; AttributeInstance.calculateValue 5501cb230450ff3e46b08c64dc26553474911cdbaf31188316a9ee80cb1f9e35. Modifier, duração, amp e receita observáveis; não duplicar aplicação nem custos. NO_MUTATION.

CI 47713944491 no HEAD c479365f481684eea3c1b025b5ea512a9613e926: jobs 146285763329 e 146285763590 SUCCESS; artifact 16015359633 ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61, residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; artifact 16016359009 ZIP SHA-256 19df3e951319902eb9b37b3952c069d6f0aa358aa57e5135aa55c6f549465f82, host-residual.json SHA-256 b1018baea1c466ad700fa2ef55177c405458ff6007af5ad2b38c37406ef6b7a6. ZIP e JSON recalculados. Reproduzir docs/qa/alexsmobs_230_differential.py --residual-output ou --host-residual-output com os pins registrados no workflow existente. Evidência anterior primária old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee.

As lacunas históricas de versão e consumidores acima são superadas neste escopo estático. Não homologar hooks/QA ou universo integral.
