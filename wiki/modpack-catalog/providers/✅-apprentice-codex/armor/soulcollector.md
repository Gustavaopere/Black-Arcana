# Soulcollector

✅ Contrato técnico estático N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `NO_MUTATION` · `physical_qa=NOT_TESTED`

## 1. Identidade e proveniência

Apprentice's Codex (`apprenticecodex`), entrada 038, versão 1.0.1.1 para Minecraft 1.21.1, NeoForge 21.1.250 e Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. O registro é de item em `registry.ItemRegistry.ITEMS`. Os nomes em inglês vêm de `assets/apprenticecodex/lang/en_us.json`. A leitura funcional em português é editorial.

**Conjunto de armadura.** Concede mana e poder ao portador e pode ampliar a proficiência mágica registrada por Lodestone. A ficha agrupa as quatro posições da classe `SoulcollectorRobeItem`. Cada linha identifica um item próprio do registro.

| ID | Nome oficial | Slot | Defesa | Tenacidade | Durabilidade | Base da receita |
|---|---|---|---:|---:|---:|---|
| `apprenticecodex:soulcollector_hat` | Soulcollector's Hat | HEAD | 2 | 0 | 209 | `malum:soul_hunter_cloak` |
| `apprenticecodex:soulcollector_robe` | Soulcollector's Robe | CHEST | 4 | 0 | 304 | `malum:soul_hunter_robe` |
| `apprenticecodex:soulcollector_leggings` | Soulcollector's Leggings | LEGS | 3 | 0 | 285 | `malum:soul_hunter_leggings` |
| `apprenticecodex:soulcollector_boots` | Soulcollector's Boots | FEET | 1 | 0 | 247 | `malum:soul_hunter_boots` |

As receitas estão em `data/apprenticecodex/recipe/malum/spirit_infusion/<caminho do ID>.json`. O tipo `malum:spirit_infusion` exige Malum, uma peça base, 8 `apprenticecodex:crystalline_arcane_shard`, 2 `irons_spellbooks:magic_cloth`, 4 `malum:refined_soulstone` e 16 espíritos de cada tipo `malum:arcane` e `malum:wicked`.

## 2. Equipar e ativar

`ArmorItem` fornece a base da peça. `getDefaultAttributeModifiers(ItemStack)` preserva as entradas herdadas e pede os bônus para `EquipmentSlotGroup.bySlot(type.getSlot())`. O portador recebe a contribuição quando a pilha está na posição correspondente e o atributo está disponível. Retirar a peça encerra essa contribuição. `ISpellContainer.create(1,true,true)` abre uma vaga vazia no torso. A presença da vaga não garante a aceitação de um pergaminho. O torso passa pelo filtro de extração de `SpellCalibrationImbueHelper` mediante a tag `apprenticecodex:spellcaster_workbench_extractable` fornecida no JAR. Para inserir, `canPlaceScrollAt` exige alvo suportado, índice válido, magia de pergaminho, permissão `Utils.canImbue` e simulação bem-sucedida com magia removível.

## 3. Efeitos e condições específicas

`SoulcollectorRobeStats.addConfiguredModifiers` consulta `BuiltInRegistries.ATTRIBUTE.getOptional` para `lodestone:magic_proficiency`. Com o registro presente, cada peça pede mais `Items.SoulcollectorRobe.magicProficiencyBonusPerPiece`, padrão 0,15 na faixa 0–10, via `ADD_MULTIPLIED_BASE`. As quatro somam 0,60 da base dessa proficiência. Na ausência do atributo, apenas essa parcela é omitida. O Iron's ainda recebe os modificadores gerais da peça. Não há conversão automática de proficiência em dano fixo nem exigência das quatro peças.

## 4. Valores e cálculo

`SoulcollectorRobeStats.MATERIAL` e `createProperties(ArmorItem.Type)` definem pilha de uma peça, encantabilidade 22, resistência a recuo do material 0 e durabilidade do tipo multiplicada por 19. A tenacidade na tabela inclui os modificadores próprios da peça. O teste de reparo adicional usa `irons_spellbooks:magic_cloth`, preservando o teste herdado.

Por peça, `MAX_MANA` recebe +75 por `ADD_VALUE`. `Items.SoulcollectorRobe.spellPowerBonusPerPiece` define o bônus de `SPELL_POWER` por `ADD_MULTIPLIED_BASE`, padrão `0.10` em `[0,10]`. Com quatro peças sem outros ajustes, isso soma +300 de capacidade e +40% da base do poder geral. `MagicArmorAttributeHelper.addModifier` omite parcelas configuradas iguais a zero. Mana máxima é capacidade. Usar a armadura não reabastece a reserva automaticamente.

Custo inicial e recorrente de mana para manter esses atributos, nível de cast, recarga própria, projétil, dano direto e área de impacto da equipagem são N/A. A ação é passiva. Cada magia disponibilizada conserva seus próprios requisitos, alvo, custo e processamento pelo Iron's Spells 'n Spellbooks 3.16.4.

## 5. Registro e consumidores

Em `jp.aquafactory.apprenticecodex`, [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) carrega os IDs em `<clinit>` nos offsets JVM 873, 885, 897, 909, na ordem da tabela. `item.armor.SoulcollectorRobeItem` monta os valores de `SoulcollectorRobeStats.createAttributeModifiers(ArmorItem.Type)` com a configuração de servidor em `ItemsServerConfig` e `MagicArmorServerConfig`. Atributos propostos alimentam o cálculo da entidade. Limites do atributo e outros modificadores podem alterar o total efetivo.

`supportsEnchantment` conserva o aceite herdado e admite `apprenticecodex:wisdom`. `isPrimaryItemFor` inclui encantamentos externos suportados. `isBookEnchantable` exige aprovação da superclasse e que os encantamentos do livro sejam vanilla ou suportados. `WisdomPolicy.isWisdomActiveWhileHeld` retorna falso. `WisdomResolver` também considera tags. Em armadura, cada nível soma uma unidade ao total U de `WisdomExperienceDropEvent`, junto com níveis de Curios e quatro vezes o maior nível válido das mãos. Para XP positivo do abate ou quebra do jogador, com U positivo, o pedido é `ceil(XP × (20 + U) / 20)`. O crédito efetivo depende do evento de drops.

## 6. Autoria, persistência e sincronização

`IPresetSpellContainer.initializeSpellContainer(ItemStack)` preserva um contêiner já presente e só inicializa o torso. O componente `irons_spellbooks:spell_container` acompanha a pilha, com uma posição, roda de magias e exigência de equipamento. A seleção pertence ao portador. A confirmação de uso, a magia e seus efeitos pertencem ao fluxo de cast do host. Atributos calculados na consulta e prévias do cliente não demonstram aplicação no servidor.

`CreativeTabRegistry` condiciona a oferta do conjunto a Malum. `ItemRegistry` mantém os IDs independentemente dessa verificação. Malum 1.8.2 e Lodestone 1.8.2 constam da lista. A receita de infusão só declara o ID do resultado. O espaço no torso decorre da inicialização do contêiner pelo item.

## 7. Interoperabilidade e Mastery

Uma perk poderia observar a proficiência opcional na montagem da lista e graduar apenas essa parcela. Verificar o registro e o atributo efetivamente presente na entidade antes de inferir ganho de poder. A decisão é uma hipótese de perk. As APIs, eventos e chamadas descritos demonstram o comportamento do provider. A autoridade da ação permanece no servidor. Black Arcana definiria a política, RPG Skill Tree cuidaria da progressão e Enshrouded da apresentação. Mastery deve contar uma ação aceita por proprietário e sessão. Equipar peças, consultar atributos, atualizar a seleção ou receber pacotes não cria conjurações. Sem validação do ponto de escrita, manter `NO_MUTATION` e falhar de forma fechada.

## 8. Reprodução e pendências

Usar o [roteiro de auditoria](../EXACT-1.0.1.1-N2-SCOPE.md) e os [hashes compartilhados](../EXACT-1.0.1.1-N2-EVIDENCE.json). Executar `javap -classpath apprentice_codex-1.0.1.1-mc1.21.1.jar -c -p -s jp.aquafactory.apprenticecodex.item.armor.SoulcollectorRobeItem` e repetir para as classes indicadas. Comparar as entradas de registro e os JSON acima com os métodos da revisão fixa.

- Fontes de apoio da versão publicada em [SoulcollectorRobeItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/SoulcollectorRobeItem.java), [SoulcollectorRobeStats](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/SoulcollectorRobeStats.java), [MagicArmorServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/MagicArmorServerConfig.java), [SpellCalibrationImbueHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellCalibrationImbueHelper.java), [CreativeTabRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/CreativeTabRegistry.java).
- Intervalos de instruções JVM por método no JAR em `SoulcollectorRobeItem.initializeSpellContainer` 0–27, `SoulcollectorRobeItem.getDefaultAttributeModifiers` 0–135, `SoulcollectorRobeStats.<clinit>` 0–92, `MagicArmorServerConfig.define` 0–163, `SoulcollectorRobeStats.addConfiguredModifiers` 0–86.
- Cenários do autor em [MagicArmorGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/armor/MagicArmorGameTests.java). Execução dos GameTests, configuração efetiva, datapacks e comportamento em partida permanecem `NÃO VERIFICADO`. Comparar as quatro infusões, pilha recém-criada, torso imbuído e portadores com e sem o atributo externo.
