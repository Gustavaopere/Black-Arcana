# Apotheosis 8.9.0 — limites de atributos e fronteiras causais

Fonte oficial 7dd7cec26830074f1745529eb8f1f533092733d0; [identidade física anterior](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Modlist #030, blob 333c985699cd54cf0a7b622ff4d531f144507d73, declara 8.8.0. Nenhuma releitura binária ou execução física nova.

## Lacuna material

Os limites vanilla 30/20 precedem a ampliação global 200/100. A alteração ocorre sem afixo; justifica uma raiz semântica independente, [Armor Attribute Caps](mechanics/armor-attribute-caps.md). Recorte 252→253; uma certificação de fonte, cinco fichas de afixos complementadas, certificados anteriores preservados.

| Fonte fixada | Blob Git SHA-1 | Evidência |
|---|---|---|
| [Apotheosis.java 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/Apotheosis.java) | 5019054fee83fa44e2dcd602f283bddadecb1cca | Construtor, maxValue 200D/100D |
| [Apotheosis.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/Apotheosis.java) | a91bf132ea7508dea46ab3885513daeb171bf003 | Mesmas duas chamadas |
| [ClampedEntityAttribute](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/ClampedEntityAttribute.java) | 206a8b179d2be30ea00e1b078cd07cd21055d8cd | clamp, NaN |
| [EntityAttributeInstance](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributeInstance.java) | 6103949c72d3f530744439ae80522474525567fe | Operações, cache, NBT |
| [EntityAttributes](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/attribute/EntityAttributes.java) | 4d07dec63df6136d1bedad19706efde5abacfd15 | Defaults 0/0/30, 0/0/20 |
| [ALCombatRules 2.11.0](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/d596c092adff85c00207145d2a7a6b679e7f1275/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java) | a80c270603d127ce4cbb69918328eee593a201e9 | Consumidor, bypass, expressão custom |

Espelho host Yarn decompilado é referência 1.21.1, não prova de equivalência binária ao NeoForge físico. Reprodução: git rev-parse REV:PATH e leitura do corpo dos métodos indicados. Cálculos analíticos: clamp(42,0,200)=42, clamp(250,0,200)=200; resistência default T=30 ou 100 é 0,6. Sem QA.

## Triagem causal de rotas compartilhadas

Árvore oficial GET /repos/Shadows-of-Fire/Apotheosis/git/trees/7dd7cec26830074f1745529eb8f1f533092733d0?recursive=1, truncated=false. Corpos relidos; não contar cada callback como objeto.

| Classe (blob) | Delimitação |
|---|---|
| AttributeInstanceMixin (b0abbcb26a06516ab64c7ad2793c74d1e6318878) | setDirty HEAD incrementa contador int; cache dos toggles de botas. |
| EnchantmentHelperMixin (b3d9613fa0ab66d744747357aaacaf4bdb3a7cfe) | Soma bônus de proteção em armadura/corpo e de dano na ferramenta; dispatch de post attack e durabilidade das gemas/afixos. |
| ItemStackMixin (4b91ab4dee42d052c77d728d49ef16cd5a30b41e) | useOn RETURN sem consumo e evento não cancelado, gems primeiro, primeiro afixo não nulo depois; Malice server inventoryTick remove marker após aplicar; Festive flag propagada na cópia. |
| DamageSourceMixin (a7659e22cba80026e0fba4ce104f70ed0292eb4e) | Set de tags por instância; is(TagKey) pode retornar true sem expansão do grafo de tags. |
| SmithingMenuMixin (4de80f0a6016901c9eaabb86a9488d3fedb9410d) | onTake HEAD chama ReactiveSmithingRecipe.onCraft quando receita selecionada desse tipo; socketing/withdrawal. |
| AnyHolderSetMixin (5200b287574084fe3cbd622399e4f1d5adf194df) | canSerializeIn HEAD true, serialização. |
| GoldToolsHaveFortuneModuleMixin (1d6e195783c4b89602baed7118be08aef495baec) | Cancela tooltip Quark e retorna tag original; não modifica Fortune. |
| EntityMixin (bca9944fed26e7b3ff3db23af8ae6f571e683b5a) | Cor visual de nome substitui branco. |
| GLMProviderMixin (29a2f4690e2a6f4cf2417f4eaae4ac9757dfe9d4) | LinkedHashMap do datagen. |
| GameStagesCompat (57d4163754f9738b220daed734e50892f934283a) | Sem mod ou set vazio retorna true; Inner.hasStage retorna false e getStages vazio. Não inferir integração funcional; callsites ainda a delimitar. |
| CuriosCompat (bb1dfbd8797d320793c972fdab3315258f899973) | DeferredHelper registrado vazio; slot/grupo/categoria CHARM comentados. |
| ApothicEnchantingCompat (7a176720408b7fd4c279439cc75c996e6e17e93f) | Serializer de infusão condicional; max via EnchHooks ou vanilla. |
| AdventureTwilightCompat (4302a93f64eca0087ad7d55662677efe05fad97b) | Três codecs condicionais e Redcap com marker apoth.treasure_goblin perde goals e recebe fuga de Player (6,1,1.25). Host ausente da modlist, 10 fichas seguem parciais. |
| BlacklistModifier (f9bf6778cc873573049ba07d9a3681c820169507) | Phase.ADD e bioma não blacklisted adicionam feature UNDERGROUND_STRUCTURES. Componente de worldgen. |

Classes sob src/main/java/dev/shadowsoffire/apotheosis/ na revisão fixada; mixin/, compat/ (curios, enchanting, twilight) e gen/. Escopo ainda aberto: cotejar ExtraGemBonusRegistry, recursos worldgen e demais fronteiras com fichas existentes. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
