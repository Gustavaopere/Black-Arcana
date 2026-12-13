# Enchantress

✅ Contrato técnico estático N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `NO_MUTATION` · `physical_qa=NOT_TESTED`

## 1. Identidade e proveniência

Apprentice's Codex (`apprenticecodex`), entrada 038, versão 1.0.1.1 para Minecraft 1.21.1, NeoForge 21.1.250 e Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. O registro é de item em `registry.ItemRegistry.ITEMS`. Os nomes em inglês vêm de `assets/apprenticecodex/lang/en_us.json`. A leitura funcional em português é editorial.

**Conjunto de armadura.** A escola imbuída no torso recebe poder adicional. As peças também declaram um bônus para a terceira oferta de encantamento, condicionado à composição do pack. A ficha agrupa as quatro posições da classe `EnchantressRobeItem`. Cada linha identifica um item próprio do registro.

| ID | Nome oficial | Slot | Defesa | Tenacidade | Durabilidade | Base da receita |
|---|---|---|---:|---:|---:|---|
| `apprenticecodex:enchantress_hat` | Enchantress's Hat | HEAD | 1 | 0 | 363 | `irons_spellbooks:pumpkin_helmet` |
| `apprenticecodex:enchantress_robe` | Enchantress's Robe | CHEST | 3 | 0 | 528 | `irons_spellbooks:pumpkin_chestplate` |
| `apprenticecodex:enchantress_leggings` | Enchantress's Leggings | LEGS | 2 | 0 | 495 | `irons_spellbooks:pumpkin_leggings` |
| `apprenticecodex:enchantress_boots` | Enchantress's Boots | FEET | 1 | 0 | 429 | `irons_spellbooks:pumpkin_boots` |

As receitas estão em `data/apprenticecodex/recipe/<caminho do ID>.json`. O tipo `minecraft:smithing_transform` declara uma peça de saída por base, com molde `irons_spellbooks:hogskin` e adição `minecraft:gold_ingot`.

## 2. Equipar e ativar

`ArmorItem` fornece a base da peça. `getDefaultAttributeModifiers(ItemStack)` preserva as entradas herdadas e pede os bônus para `EquipmentSlotGroup.bySlot(type.getSlot())`. O portador recebe a contribuição quando a pilha está na posição correspondente e o atributo está disponível. Retirar a peça encerra essa contribuição. `ISpellContainer.create(1,true,true)` abre uma vaga vazia no torso. A presença da vaga não garante a aceitação de um pergaminho. O torso passa pelo filtro de extração de `SpellCalibrationImbueHelper` mediante a tag `apprenticecodex:spellcaster_workbench_extractable` fornecida no JAR. Para inserir, `canPlaceScrollAt` exige alvo suportado, índice válido, magia de pergaminho, permissão `Utils.canImbue` e simulação bem-sucedida com magia removível.

## 3. Efeitos e condições específicas

`EnchantressRobeItem.addImbuedSchoolSpellPowerModifier` lê o índice 0 do torso por `MagicTools.getImbuedSpellSchool`. Havendo magia e atributo resolvido, soma 0,05 por `ADD_MULTIPLIED_BASE` àquela escola, independentemente do nível da magia. A peça vazia mantém o bônus geral.

Cada posição soma +5 `ADD_VALUE` em `apprenticecodex:max_enchantment_table_level`. `ApprenticeAttributeRegistry` declara base 0 e faixa 0–2048. **Apotheosis 8.8.0 consta da modlist 030.** `EnchantressEnchantingTableBonusHelper.isFeatureDisabled` testa `apotheosis` carregado e então suprime a alteração da mesa e o avanço associado. Permanecem os atributos da roupa.

Sem esse bloqueio, `EnchantressEnchantmentLevelSetEvent.onEnchantmentLevelSet(EnchantmentLevelSetEvent)` em LOWEST exige índice 2 e nível positivo. Busca em AABB do bloco inflada em 8 blocos os jogadores em `EnchantmentMenu` a distância quadrática ≤64 do centro. Cada jogador contribui com `max(0,(int)round(Σ modificadores))` dos quatro slots, somente do ID indicado, operação `ADD_VALUE` e grupo aplicável, ou zero se o registro estiver indisponível. É leitura direta das pilhas. O maior bônus positivo é somado ao nível proposto, até +20 apenas com este traje. O menu usado para inferir autoria pode pertencer a outro jogador próximo.

## 4. Valores e cálculo

`EnchantressRobeStats.MATERIAL` e `createProperties(ArmorItem.Type)` definem pilha de uma peça, encantabilidade 22, resistência a recuo do material 0 e durabilidade do tipo multiplicada por 33. A tenacidade na tabela inclui os modificadores próprios da peça. O teste de reparo adicional usa `irons_spellbooks:hogskin`, preservando o teste herdado.

Por peça, `MAX_MANA` recebe +75 por `ADD_VALUE`. `Items.EnchantressRobe.spellPowerBonusPerPiece` define o bônus de `SPELL_POWER` por `ADD_MULTIPLIED_BASE`, padrão `0.10` em `[0,10]`. Com quatro peças sem outros ajustes, isso soma +300 de capacidade e +40% da base do poder geral. `MagicArmorAttributeHelper.addModifier` omite parcelas configuradas iguais a zero. Mana máxima é capacidade. Usar a armadura não reabastece a reserva automaticamente.

Custo inicial e recorrente de mana para manter esses atributos, nível de cast, recarga própria, projétil, dano direto e área de impacto da equipagem são N/A. A ação é passiva. Cada magia disponibilizada conserva seus próprios requisitos, alvo, custo e processamento pelo Iron's Spells 'n Spellbooks 3.16.4.

## 5. Registro e consumidores

Em `jp.aquafactory.apprenticecodex`, [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) carrega os IDs em `<clinit>` nos offsets JVM 825, 837, 849, 861, na ordem da tabela. `item.armor.EnchantressRobeItem` monta os valores de `EnchantressRobeStats.createAttributeModifiers(ArmorItem.Type)` com a configuração de servidor em `ItemsServerConfig` e `MagicArmorServerConfig`. Atributos propostos alimentam o cálculo da entidade. Limites do atributo e outros modificadores podem alterar o total efetivo.

`MagicTools.resolveSchoolPowerAttribute` consulta o atributo pelo `SchoolTypeAccessor`, depois o mapa de equivalências e finalmente o ID da escola acrescido de `_spell_power` no mesmo namespace. Sem atributo resolvido, a parcela correspondente é omitida.

`supportsEnchantment` conserva o aceite herdado e admite `apprenticecodex:wisdom`. `isPrimaryItemFor` inclui encantamentos externos suportados. `isBookEnchantable` exige aprovação da superclasse e que os encantamentos do livro sejam vanilla ou suportados. `WisdomPolicy.isWisdomActiveWhileHeld` retorna falso. `WisdomResolver` também considera tags. Em armadura, cada nível soma uma unidade ao total U de `WisdomExperienceDropEvent`, junto com níveis de Curios e quatro vezes o maior nível válido das mãos. Para XP positivo do abate ou quebra do jogador, com U positivo, o pedido é `ceil(XP × (20 + U) / 20)`. O crédito efetivo depende do evento de drops.

## 6. Autoria, persistência e sincronização

`IPresetSpellContainer.initializeSpellContainer(ItemStack)` preserva um contêiner já presente e só inicializa o torso. O componente `irons_spellbooks:spell_container` acompanha a pilha, com uma posição, roda de magias e exigência de equipamento. A seleção pertence ao portador. A confirmação de uso, a magia e seus efeitos pertencem ao fluxo de cast do host. Atributos calculados na consulta e prévias do cliente não demonstram aplicação no servidor.

`EnchantmentMenuMixin` captura o custo antes de `clickMenuButton`. Se a chamada devolve sucesso para servidor, botão 2, custo anterior ≥50 e recurso habilitado, pede `AdvancementTools.ENCHANT_MAX_LEVEL`. O mixin opcional `EasyMagicModEnchantmentMenuMixin` na saída de `updateLevelsAndClues` soma o bônus do próprio usuário ao custo positivo da linha 2 e tenta refazer a prévia via reflexão. Falha reflexiva preserva a pista anterior. O evento de nível não faz verificação explícita de lado. A cobrança de XP e o resultado dependem do menu.

## 7. Interoperabilidade e Mastery

Uma perk poderia modular o bônus escolar lido no torso. Usar o nível proposto na mesa para premiar o jogador mais próximo confundiria autoria, especialmente com menus simultâneos. A decisão é uma hipótese de perk. As APIs, eventos e chamadas descritos demonstram o comportamento do provider. A autoridade da ação permanece no servidor. Black Arcana definiria a política, RPG Skill Tree cuidaria da progressão e Enshrouded da apresentação. Mastery deve contar uma ação aceita por proprietário e sessão. Equipar peças, consultar atributos, atualizar a seleção ou receber pacotes não cria conjurações. Sem validação do ponto de escrita, manter `NO_MUTATION` e falhar de forma fechada.

## 8. Reprodução e pendências

Usar o [roteiro de auditoria](../EXACT-1.0.1.1-N2-SCOPE.md) e os [hashes compartilhados](../EXACT-1.0.1.1-N2-EVIDENCE.json). Executar `javap -classpath apprentice_codex-1.0.1.1-mc1.21.1.jar -c -p -s jp.aquafactory.apprenticecodex.item.armor.EnchantressRobeItem` e repetir para as classes indicadas. Comparar as entradas de registro e os JSON acima com os métodos da revisão fixa.

- Fontes de apoio da versão publicada em [EnchantressRobeItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EnchantressRobeItem.java), [EnchantressRobeStats](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EnchantressRobeStats.java), [MagicArmorServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/MagicArmorServerConfig.java), [SpellCalibrationImbueHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellCalibrationImbueHelper.java), [EnchantressEnchantingTableBonusHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EnchantressEnchantingTableBonusHelper.java), [EnchantressEnchantmentLevelSetEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EnchantressEnchantmentLevelSetEvent.java), [EnchantmentMenuMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/EnchantmentMenuMixin.java), [EasyMagicModEnchantmentMenuMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/EasyMagicModEnchantmentMenuMixin.java).
- Intervalos de instruções JVM por método no JAR em `EnchantressRobeItem.initializeSpellContainer` 0–29, `EnchantressRobeItem.getDefaultAttributeModifiers` 0–138, `EnchantressRobeStats.<clinit>` 0–155, `MagicArmorServerConfig.define` 0–163, `EnchantressRobeItem.addImbuedSchoolSpellPowerModifier` 0–57, `EnchantressEnchantingTableBonusHelper.getBonusForPlayer` 0–231, `EnchantressEnchantmentLevelSetEvent.onEnchantmentLevelSet` 0–49.
- Cenários do autor em [MagicArmorGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/armor/MagicArmorGameTests.java). Execução dos GameTests, configuração efetiva, datapacks e comportamento em partida permanecem `NÃO VERIFICADO`. Comparar o torso sem magia e com escolas distintas. Verificar a supressão por Apotheosis e, em ambiente separado, o caso de dois usuários próximos ao atingir nível 50.
