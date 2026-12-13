# Stealth Runic

✅ Contrato técnico estático N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `NO_MUTATION` · `physical_qa=NOT_TESTED`

## 1. Identidade e proveniência

Apprentice's Codex (`apprenticecodex`), entrada 038, versão 1.0.1.1 para Minecraft 1.21.1, NeoForge 21.1.250 e Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. O registro é de item em `registry.ItemRegistry.ITEMS`. Os nomes em inglês vêm de `assets/apprenticecodex/lang/en_us.json`. A leitura funcional em português é editorial.

**Conjunto de armadura.** Reduz a contribuição da armadura à visibilidade quando a entidade já está invisível. A ficha agrupa as quatro posições da classe `StealthRuneArmorItem`. Cada linha identifica um item próprio do registro.

| ID | Nome oficial | Slot | Defesa | Tenacidade | Durabilidade | Base da receita |
|---|---|---|---:|---:|---:|---|
| `apprenticecodex:stealth_rune_armor_head` | Stealth Runic Circlet | HEAD | 1 | 0 | 55 | `minecraft:golden_helmet` |
| `apprenticecodex:stealth_rune_armor_body` | Stealth Runic Talisman | CHEST | 1 | 0 | 80 | `minecraft:golden_chestplate` |
| `apprenticecodex:stealth_rune_armor_leg` | Stealth Runic Bracelet | LEGS | 1 | 0 | 75 | `minecraft:golden_leggings` |
| `apprenticecodex:stealth_rune_armor_foot` | Stealth Runic Anklet | FEET | 1 | 0 | 65 | `minecraft:golden_boots` |

As receitas estão em `data/apprenticecodex/recipe/<caminho do ID>.json`. O tipo `minecraft:smithing_transform` declara uma peça de saída por base, com molde `irons_spellbooks:magic_cloth` e adição `irons_spellbooks:invisibility_elixir`.

## 2. Equipar e ativar

`ArmorItem` fornece a base da peça. `getDefaultAttributeModifiers(ItemStack)` preserva as entradas herdadas e pede os bônus para `EquipmentSlotGroup.bySlot(type.getSlot())`. O portador recebe a contribuição quando a pilha está na posição correspondente e o atributo está disponível. Retirar a peça encerra essa contribuição. `ISpellContainer.create(1,true,true)` abre uma vaga vazia no torso. A presença da vaga não garante a aceitação de um pergaminho. O torso passa pelo filtro de extração de `SpellCalibrationImbueHelper` mediante a tag `apprenticecodex:spellcaster_workbench_extractable` fornecida no JAR. Para inserir, `canPlaceScrollAt` exige alvo suportado, índice válido, magia de pergaminho, permissão `Utils.canImbue` e simulação bem-sucedida com magia removível.

## 3. Efeitos e condições específicas

`StealthRuneArmorVisibilityEvent.onLivingVisibility(LivingEvent.LivingVisibilityEvent)` em LOWEST exige `LivingEntity.isInvisible()`. Em `getArmorSlots` contam-se T posições, E ocupadas e R ocupadas por `StealthRuneArmorItem`. Para T positivo, `c(x) = max(x/T, 0,1)` com divisão real. Para T zero a cobertura retorna zero. Se R > 0 e c(E) > 0, `modifyVisibility` multiplica o valor corrente por `c(E−R) / c(E)`. Quatro peças rúnicas em quatro posições dão fator 0,10. Duas peças comuns e duas rúnicas dão 0,50. A proporção conserva outros multiplicadores. A obtenção de invisibilidade e a decisão de alvo cabem aos respectivos sistemas externos.

## 4. Valores e cálculo

`StealthRuneArmorStats.MATERIAL` e `createProperties(ArmorItem.Type)` definem pilha de uma peça, encantabilidade 22, resistência a recuo do material 0 e durabilidade do tipo multiplicada por 5. A tenacidade na tabela inclui os modificadores próprios da peça. O teste de reparo adicional usa `Ingredient.EMPTY`, sem ingrediente próprio, preservando o teste herdado.

Por peça, `MAX_MANA` recebe +50 por `ADD_VALUE`. `Items.StealthRuneArmor.spellPowerBonusPerPiece` define o bônus de `SPELL_POWER` por `ADD_MULTIPLIED_BASE`, padrão `0.05` em `[0,10]`. Com quatro peças sem outros ajustes, isso soma +200 de capacidade e +20% da base do poder geral. `MagicArmorAttributeHelper.addModifier` omite parcelas configuradas iguais a zero. Mana máxima é capacidade. Usar a armadura não reabastece a reserva automaticamente.

Custo inicial e recorrente de mana para manter esses atributos, nível de cast, recarga própria, projétil, dano direto e área de impacto da equipagem são N/A. A ação é passiva. Cada magia disponibilizada conserva seus próprios requisitos, alvo, custo e processamento pelo Iron's Spells 'n Spellbooks 3.16.4.

## 5. Registro e consumidores

Em `jp.aquafactory.apprenticecodex`, [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) carrega os IDs em `<clinit>` nos offsets JVM 921, 933, 945, 957, na ordem da tabela. `item.armor.StealthRuneArmorItem` monta os valores de `StealthRuneArmorStats.createAttributeModifiers(ArmorItem.Type)` com a configuração de servidor em `ItemsServerConfig` e `MagicArmorServerConfig`. Atributos propostos alimentam o cálculo da entidade. Limites do atributo e outros modificadores podem alterar o total efetivo.

`supportsEnchantment` conserva o aceite herdado e admite `apprenticecodex:wisdom`. `isPrimaryItemFor` inclui encantamentos externos suportados. `isBookEnchantable` exige aprovação da superclasse e que os encantamentos do livro sejam vanilla ou suportados. `WisdomPolicy.isWisdomActiveWhileHeld` retorna falso. `WisdomResolver` também considera tags. Em armadura, cada nível soma uma unidade ao total U de `WisdomExperienceDropEvent`, junto com níveis de Curios e quatro vezes o maior nível válido das mãos. Para XP positivo do abate ou quebra do jogador, com U positivo, o pedido é `ceil(XP × (20 + U) / 20)`. O crédito efetivo depende do evento de drops.

`AttributeEnchantmentResolver.addModifiers` percorre os seis tipos presentes mesmo que a aplicação direta seja mais restrita. Exige nível L positivo e atributo resolvido. `AttributeEnchantmentType` e `Enchantments.*AmountPerLevel` dão os seguintes padrões por nível, configuráveis de 0 a `Double.MAX_VALUE`. `reservoir` soma 20L à mana máxima. Como `ADD_MULTIPLIED_BASE`, `alacrity` dá 0,02L à redução de recarga, `reflux` dá 0,05L à regeneração, `tense` dá 0,04L à redução do tempo de conjuração, `surge` dá 0,02L ao poder geral e `attunement` dá 0,03L ao poder da escola imbuída no índice 0.

## 6. Autoria, persistência e sincronização

`IPresetSpellContainer.initializeSpellContainer(ItemStack)` preserva um contêiner já presente e só inicializa o torso. O componente `irons_spellbooks:spell_container` acompanha a pilha, com uma posição, roda de magias e exigência de equipamento. A seleção pertence ao portador. A confirmação de uso, a magia e seus efeitos pertencem ao fluxo de cast do host. Atributos calculados na consulta e prévias do cliente não demonstram aplicação no servidor.

O ouvinte usa os slots no momento da consulta, sem filtro explícito de lado ou histórico por entidade. Cada peça admite diretamente `alacrity`, `reflux`, `reservoir` e `tense` além de Wisdom. `MagicAttributeModifierHelper.mergeLinearMagicModifiers` soma somente modificadores mágicos lineares compatíveis por atributo, operação e grupo e omite somas nulas.

## 7. Interoperabilidade e Mastery

Uma perk de furtividade poderia considerar a fração de posições rúnicas em `calculateArmorCover`. Reaplicar a razão após `modifyVisibility` reduziria duas vezes a mesma parcela. A decisão é uma hipótese de perk. As APIs, eventos e chamadas descritos demonstram o comportamento do provider. A autoridade da ação permanece no servidor. Black Arcana definiria a política, RPG Skill Tree cuidaria da progressão e Enshrouded da apresentação. Mastery deve contar uma ação aceita por proprietário e sessão. Equipar peças, consultar atributos, atualizar a seleção ou receber pacotes não cria conjurações. Sem validação do ponto de escrita, manter `NO_MUTATION` e falhar de forma fechada.

## 8. Reprodução e pendências

Usar o [roteiro de auditoria](../EXACT-1.0.1.1-N2-SCOPE.md) e os [hashes compartilhados](../EXACT-1.0.1.1-N2-EVIDENCE.json). Executar `javap -classpath apprentice_codex-1.0.1.1-mc1.21.1.jar -c -p -s jp.aquafactory.apprenticecodex.item.armor.StealthRuneArmorItem` e repetir para as classes indicadas. Comparar as entradas de registro e os JSON acima com os métodos da revisão fixa.

- Fontes de apoio da versão publicada em [StealthRuneArmorItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/StealthRuneArmorItem.java), [StealthRuneArmorStats](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/StealthRuneArmorStats.java), [MagicArmorServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/MagicArmorServerConfig.java), [SpellCalibrationImbueHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellCalibrationImbueHelper.java), [StealthRuneArmorVisibilityEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/StealthRuneArmorVisibilityEvent.java), [AttributeEnchantmentType](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/AttributeEnchantmentType.java).
- Intervalos de instruções JVM por método no JAR em `StealthRuneArmorItem.initializeSpellContainer` 0–29, `StealthRuneArmorItem.getDefaultAttributeModifiers` 0–183, `StealthRuneArmorStats.<clinit>` 0–136, `MagicArmorServerConfig.define` 0–163, `StealthRuneArmorVisibilityEvent.calculateArmorCover` 0–98, `StealthRuneArmorVisibilityEvent.onLivingVisibility` 0–48.
- Cenários do autor em [MagicArmorGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/armor/MagicArmorGameTests.java). Execução dos GameTests, configuração efetiva, datapacks e comportamento em partida permanecem `NÃO VERIFICADO`. Comparar entidade visível e invisível, slots vazios, conjuntos mistos e outros ouvintes de visibilidade. Medir separadamente a escolha de alvo.
