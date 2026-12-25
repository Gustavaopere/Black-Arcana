# Earth Leggings Heavy — `ars_elemental:earth_leggings_heavy`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Peça de pernas da escola earth e peso heavy. Atua na pilha equipada e nas partes compatíveis.

## Gatilho e fluxo nativo

`ModItems.<clinit>` cria `ArmorSet$Heavy`, com registro @69. `HeavyArmorE.getDefaultAttributeModifiers` em pernas usa `ArmorSet.resistanceMap` e aplica em ADD_VALUE defesa air +25, defesa earth +50 e poder earth +0,5. `ElementalArmor` pede mana máxima +100, regeneração +4 e desconto da escola +0,15. `IElementalArmor.applyItemModifiers` @1–21 acrescenta 0,5 de amplificação por parte aceita. [Resolução de custos e dano](../HOST-CONSUMERS.md).

## Parâmetros e condições

`AAMaterials` registra `heavy_earth`. Proteção 7, tenacidade 4, resistência a empurrão 0.1, encantabilidade 30, durabilidade base 15 × 50 = 750. `ArsNouveauRegistry.addPerkSlots` registra grade 1/2/3. A contribuição no `DamageEventHandler.elementalDamageReduction` vale 1,5 antes do piso da soma quando a fonte bate com a escola. Quatro peças correspondentes do peso dão P=6 antes dos bônus, com efeitos de conjunto e veto por bypass descritos no contrato compartilhado. A defesa de magia por atributo segue o fator 2 elevado a −R/100. N/A ataque, raio, projétil ou cooldown da peça.

`data/ars_elemental/recipe/earth_leggings_heavy.json` · `sauce:armor_upgrade`. Centro `ars_nouveau:battlemage_leggings`, pedestais `ars_elemental:mark_of_mastery` + `minecraft:netherite_ingot` + 2 × `ars_nouveau:earth_essence`. Source de fabricação `7000`.

## Estado e interoperabilidade

`ElementalArmorRecipe.matches` de Sauce verifica o tier do centro igual a tier exigido menos um, padrão 3 − 1. `assemble` transporta o patch de componentes do centro e reinicia dano. O portador recebe os atributos enquanto equipado. Conservar `ARMOR_PERKS`, autoria de magia e valor efetivo de dano após os eventos. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar a peça isolada ao conjunto, desconto em parte multiescola, equipamentos com mesmo slot, troca e relog.
