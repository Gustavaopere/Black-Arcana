# Apprentice Mage

✅ Contrato técnico estático N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `NO_MUTATION` · `physical_qa=NOT_TESTED`

## 1. Identidade e proveniência

Apprentice's Codex (`apprenticecodex`), entrada 038, versão 1.0.1.1 para Minecraft 1.21.1, NeoForge 21.1.250 e Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. O registro é de item em `registry.ItemRegistry.ITEMS`. Os nomes em inglês vêm de `assets/apprenticecodex/lang/en_us.json`. A leitura funcional em português é editorial.

**Conjunto de armadura.** Aumenta a reserva de mana e o poder geral. O torso fornece um espaço para magia. A ficha agrupa as quatro posições da classe `ApprenticeMageRobeItem`. Cada linha identifica um item próprio do registro.

| ID | Nome oficial | Slot | Defesa | Tenacidade | Durabilidade | Base da receita |
|---|---|---|---:|---:|---:|---|
| `apprenticecodex:apprentice_mage_scarf` | Apprentice Mage's Scarf | HEAD | 2 | 0 | 264 | `irons_spellbooks:wandering_magician_helmet` |
| `apprenticecodex:apprentice_mage_torso` | Apprentice Mage's Robe | CHEST | 5 | 0 | 384 | `irons_spellbooks:wandering_magician_chestplate` |
| `apprenticecodex:apprentice_mage_leggings` | Apprentice Mage's Leggings | LEGS | 3 | 0 | 360 | `irons_spellbooks:wandering_magician_leggings` |
| `apprenticecodex:apprentice_mage_boots` | Apprentice Mage's Boots | FEET | 1 | 0 | 312 | `irons_spellbooks:wandering_magician_boots` |

As receitas estão em `data/apprenticecodex/recipe/<caminho do ID>.json`. O tipo `minecraft:smithing_transform` declara uma peça de saída por base, com molde `irons_spellbooks:magic_cloth` e adição `minecraft:iron_ingot`.

## 2. Equipar e ativar

`ArmorItem` fornece a base da peça. `getDefaultAttributeModifiers(ItemStack)` preserva as entradas herdadas e pede os bônus para `EquipmentSlotGroup.bySlot(type.getSlot())`. O portador recebe a contribuição quando a pilha está na posição correspondente e o atributo está disponível. Retirar a peça encerra essa contribuição. `ISpellContainer.create(1,true,true)` abre uma vaga vazia no torso. A presença da vaga não garante a aceitação de um pergaminho.

## 3. Efeitos e condições específicas

Os quatro tipos usam a mesma lista `DEFAULT_ATTRIBUTE_BONUSES`. Uma peça já fornece o bônus dela. A classe não exige conjunto completo nem aplica um bônus separado à escola do feitiço imbuído. O efeito do torso é permitir seleção após o preenchimento do espaço.

## 4. Valores e cálculo

`ApprenticeMageRobeStats.MATERIAL` e `createProperties(ArmorItem.Type)` definem pilha de uma peça, encantabilidade 22, resistência a recuo do material 0 e durabilidade do tipo multiplicada por 24. A tenacidade na tabela inclui os modificadores próprios da peça. O teste de reparo adicional usa `irons_spellbooks:arcane_essence`, preservando o teste herdado.

Por peça, `MAX_MANA` recebe +50 por `ADD_VALUE`. `Items.ApprenticeMageRobe.spellPowerBonusPerPiece` define o bônus de `SPELL_POWER` por `ADD_MULTIPLIED_BASE`, padrão `0.05` em `[0,10]`. Com quatro peças sem outros ajustes, isso soma +200 de capacidade e +20% da base do poder geral. `MagicArmorAttributeHelper.addModifier` omite parcelas configuradas iguais a zero. Mana máxima é capacidade. Usar a armadura não reabastece a reserva automaticamente.

Custo inicial e recorrente de mana para manter esses atributos, nível de cast, recarga própria, projétil, dano direto e área de impacto da equipagem são N/A. A ação é passiva. Cada magia disponibilizada conserva seus próprios requisitos, alvo, custo e processamento pelo Iron's Spells 'n Spellbooks 3.16.4.

## 5. Registro e consumidores

Em `jp.aquafactory.apprenticecodex`, [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) carrega os IDs em `<clinit>` nos offsets JVM 777, 789, 801, 813, na ordem da tabela. `item.armor.ApprenticeMageRobeItem` monta os valores de `ApprenticeMageRobeStats.createAttributeModifiers(ArmorItem.Type)` com a configuração de servidor em `ItemsServerConfig` e `MagicArmorServerConfig`. Atributos propostos alimentam o cálculo da entidade. Limites do atributo e outros modificadores podem alterar o total efetivo.

## 6. Autoria, persistência e sincronização

`IPresetSpellContainer.initializeSpellContainer(ItemStack)` preserva um contêiner já presente e só inicializa o torso. O componente `irons_spellbooks:spell_container` acompanha a pilha, com uma posição, roda de magias e exigência de equipamento. A seleção pertence ao portador. A confirmação de uso, a magia e seus efeitos pertencem ao fluxo de cast do host. Atributos calculados na consulta e prévias do cliente não demonstram aplicação no servidor.

O torso fica fora do `spellcaster_workbench_extractable` distribuído e não é uma classe autorizada diretamente por `SpellCalibrationImbueHelper.isAllowedExtractionItem`. Assim, ter espaço para imbuir no Iron's não basta para a extração nessa bancada. A lista de bloqueio do Iron's e alterações de tags podem mudar a disponibilidade.

## 7. Interoperabilidade e Mastery

O retorno de `getDefaultAttributeModifiers` permite observar quanto poder e mana uma peça propõe ao equipamento. Uma perk poderia limitar a parcela global pela progressão, com impacto em todas as escolas. A decisão é uma hipótese de perk. As APIs, eventos e chamadas descritos demonstram o comportamento do provider. A autoridade da ação permanece no servidor. Black Arcana definiria a política, RPG Skill Tree cuidaria da progressão e Enshrouded da apresentação. Mastery deve contar uma ação aceita por proprietário e sessão. Equipar peças, consultar atributos, atualizar a seleção ou receber pacotes não cria conjurações. Sem validação do ponto de escrita, manter `NO_MUTATION` e falhar de forma fechada.

## 8. Reprodução e pendências

Usar o [roteiro de auditoria](../EXACT-1.0.1.1-N2-SCOPE.md) e os [hashes compartilhados](../EXACT-1.0.1.1-N2-EVIDENCE.json). Executar `javap -classpath apprentice_codex-1.0.1.1-mc1.21.1.jar -c -p -s jp.aquafactory.apprenticecodex.item.armor.ApprenticeMageRobeItem` e repetir para as classes indicadas. Comparar as entradas de registro e os JSON acima com os métodos da revisão fixa.

- Fontes de apoio da versão publicada em [ApprenticeMageRobeItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/ApprenticeMageRobeItem.java), [ApprenticeMageRobeStats](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/ApprenticeMageRobeStats.java), [MagicArmorServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/MagicArmorServerConfig.java), [SpellCalibrationImbueHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellCalibrationImbueHelper.java).
- Intervalos de instruções JVM por método no JAR em `ApprenticeMageRobeItem.initializeSpellContainer` 0–32, `ApprenticeMageRobeItem.getDefaultAttributeModifiers` 0–140, `ApprenticeMageRobeStats.<clinit>` 0–136, `MagicArmorServerConfig.define` 0–163.
- Cenários do autor em [MagicArmorGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/armor/MagicArmorGameTests.java). Execução dos GameTests, configuração efetiva, datapacks e comportamento em partida permanecem `NÃO VERIFICADO`. Comparar zero, uma e quatro peças, torso vazio e preenchido, remoção, recarga de configuração e reentrada.
