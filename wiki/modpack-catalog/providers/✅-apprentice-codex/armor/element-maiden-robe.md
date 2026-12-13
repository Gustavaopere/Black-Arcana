# Maiden of the Elements

✅ Contrato técnico estático N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `NO_MUTATION` · `physical_qa=NOT_TESTED`

## 1. Identidade e proveniência

Apprentice's Codex (`apprenticecodex`), entrada 038, versão 1.0.1.1 para Minecraft 1.21.1, NeoForge 21.1.250 e Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. O registro é de item em `registry.ItemRegistry.ITEMS`. Os nomes em inglês vêm de `assets/apprenticecodex/lang/en_us.json`. A leitura funcional em português é editorial.

**Conjunto de armadura.** Distribui poder conforme as escolas do grimório equipado. O traje completo habilita a verificação especial da magia do torso. A ficha agrupa as quatro posições da classe `ElementMaidenRobeItem`. Cada linha identifica um item próprio do registro.

| ID | Nome oficial | Slot | Defesa | Tenacidade | Durabilidade | Base da receita |
|---|---|---|---:|---:|---:|---|
| `apprenticecodex:element_maiden_robe_ribbon` | Maiden of the Elements Ribbon | HEAD | 2 | 0 | 407 | `#irons_spellbooks:wizard_base_helmet` |
| `apprenticecodex:element_maiden_robe_robe` | Maiden of the Elements Robe | CHEST | 6 | 0 | 592 | `#irons_spellbooks:wizard_base_chestplate` |
| `apprenticecodex:element_maiden_robe_leggings` | Maiden of the Elements Hakama | LEGS | 5 | 0 | 555 | `#irons_spellbooks:wizard_base_leggings` |
| `apprenticecodex:element_maiden_robe_boots` | Maiden of the Elements Sandals | FEET | 2 | 0 | 481 | `#irons_spellbooks:wizard_base_boots` |

As receitas estão em `data/apprenticecodex/recipe/<caminho do ID>.json`. O tipo `minecraft:smithing_transform` declara uma peça de saída por base, com molde `irons_spellbooks:protection_rune` e adição `apprenticecodex:mithril_weave_offcuts`.

## 2. Equipar e ativar

`ArmorItem` fornece a base da peça. `getDefaultAttributeModifiers(ItemStack)` preserva as entradas herdadas e pede os bônus para `EquipmentSlotGroup.bySlot(type.getSlot())`. O portador recebe a contribuição quando a pilha está na posição correspondente e o atributo está disponível. Retirar a peça encerra essa contribuição. `ISpellContainer.createImbuedContainer` instala `apprenticecodex:divine_possession` no índice 0. O JSON fixa nível 1 e `locked=true`. `UniqueItem` impede a substituição normal por `Utils.canImbue` e `SpellCalibrationImbueHelper.isBlockedCalibrationTarget`.

## 3. Efeitos e condições específicas

`ElementMaidenRobeSchoolPowerBonusEvents.refresh(Player)` só age no servidor. Remove modificadores legados e procura peças em peito, cabeça, pernas e pés. Para cada peça entrega o mesmo mapa. Define `f(x) = floor(max(0,x) × 100) / 100` e `B = f(Items.ElementMaidenRobe.schoolSpellPowerBonus)`, padrão 0,20, faixa 0–10. B zero, grimório ausente, capacidade T ≤ 0 ou nenhuma escola válida geram mapa vazio.

`Utils.getPlayerSpellbookStack` consulta Curios. `resolveSpellbookDistribution` lê as 9 colunas visíveis de `ArchivistsGrimoire`, o contêiner da capacidade do jogador em `EnderGrimoire` ou os T = `getMaxSpellCount()` espaços de um `ISpellbook` com contêiner. Cada magia não vazia com escola conta uma vez, sem ponderar nível. As `max(0,T−Σ contagens)` vagas dividem-se igualmente, inclusive frações, entre as escolas empatadas na maior contagem. A cada escola com peso final w cabe `f(B × w/T)` em `ADD_MULTIPLIED_BASE`. Resolve-se cada atributo, descartam-se parcelas nulas e somam-se coincidências após arredondar. Com dois feitiços da escola A, um de B e uma vaga, T=4 dá 0,15 e 0,05 por peça no padrão.

O torso `UniqueItem` é épico como o restante e traz [Divine Possession](../holy/divine-possession.md) de nível 1 bloqueada. `DivinePossession.canBeCastedBy` exige as quatro posições com instâncias de `ElementMaidenRobeItem` antes das validações do Iron's. Sem traje completo, falha. Se aceita, a magia instantânea pede no próprio conjurador o efeito de amplificador 0 durante `400 + round(200 × poder / 100)` ticks. A recarga declarada é de 300 s. A ficha da magia cobre mana, regras do host e poder resultante. Nenhuma verificação de conjunto restringe o mapa de bônus por peça.

## 4. Valores e cálculo

`ElementMaidenRobeStats.MATERIAL` e `createProperties(ArmorItem.Type)` definem pilha de uma peça, encantabilidade 22, resistência a recuo do material 0 e durabilidade do tipo multiplicada por 37. A tenacidade na tabela inclui os modificadores próprios da peça. O teste de reparo adicional usa `irons_spellbooks:mithril_scrap`, preservando o teste herdado. A propriedade `fireResistant` protege o item caído.

Por peça, `MAX_MANA` recebe +125 por `ADD_VALUE`. `Items.ElementMaidenRobe.spellPowerBonus` define o bônus de `SPELL_POWER` por `ADD_MULTIPLIED_BASE`, padrão `0.10` em `[0,10]`. Com quatro peças sem outros ajustes, isso soma +500 de capacidade e +40% da base do poder geral. `MagicArmorAttributeHelper.addModifier` omite parcelas configuradas iguais a zero. Mana máxima é capacidade. Usar a armadura não reabastece a reserva automaticamente.

Custo inicial e recorrente de mana para manter esses atributos, nível de cast, recarga própria, projétil, dano direto e área de impacto da equipagem são N/A. A ação é passiva. Cada magia disponibilizada conserva seus próprios requisitos, alvo, custo e processamento pelo Iron's Spells 'n Spellbooks 3.16.4.

### Ajustes da peça

`EndgameArmorCalibration.createProfile(ArmorItem.Type,boolean)` declara três posições por peça na `spell_calibration_bench`. Vale uma unidade por posição e uma ocorrência por regra, exceto a runa de mana repetível. A validação de entrada pertence ao perfil. `addAttributeModifiers` percorre as posições salvas e aplica os efeitos de cada item reconhecido. `MagicArmorAttributeHelper.mergeTooltipEquivalentModifiers` soma entradas de mesma chave de atributo, operação linear e grupo de slot, descarta somas zero e preserva outras operações. Os IDs dos modificadores agrupados podem mudar.

| Insumo no perfil | Resultado pedido pela peça equipada |
|---|---|
| `irons_spellbooks:arcane_rune`, campo `MANA_RUNE` | +25 de mana máxima por posição, até +75 |
| `irons_spellbooks:protection_rune` | +0,05 da base de `SPELL_RESIST` |
| `apprenticecodex:shock_absorption_plate` | +0,10 de resistência ao recuo |
| `apprenticecodex:blast_reactive_plate` | +0,25 de resistência ao recuo de explosão |
| `apprenticecodex:wind_accumulation_weave` | −0,20 da mesma resistência de explosão em valor absoluto |
| `apprenticecodex:anti_gravity_weave` | −0,10 da base de `GRAVITY` |
| `apprenticecodex:soul_covered_plate` | com Malum, +3 em `malum:soul_ward_capacity` e +0,15 da base de `malum:soul_ward_recovery_rate` |
| `apprenticecodex:soul_augmented_weave` | com Malum, +0,15 da base de `lodestone:magic_proficiency` |
| `minecraft:leather_boots` | só pés, `canWalkOnPowderedSnow` permite andar na neve fofa |
| `create:goggles` | só cabeça e com Create, `EndgameArmorCreateCompat.register` inclui o teste em `GogglesItem.addIsWearingPredicate` |
| `apprenticecodex:scrollwoven_parchment` | só cabeça, pernas ou pés, libera um pergaminho por peça |

Create 6.0.10, Malum 1.8.2 e Lodestone 1.8.2 constam da lista. Para os insumos de alma, o perfil depende de Malum e a aplicação consulta cada atributo opcional separadamente. A resistência negativa tem uma segunda etapa. `EndgameArmorExplosionKnockbackEvent.onExplosionKnockback(ExplosionKnockbackEvent)` exige alvo vivo com tecido de vento em armadura e atributo disponível. Calcula `r = (base + Σ ADD_VALUE) × (1 + Σ ADD_MULTIPLIED_BASE) × Π(1 + ADD_MULTIPLIED_TOTAL)` antes do limite vanilla. Apenas se `r < 0` multiplica o vetor de recuo já presente por `1 − r`, uma vez para a entidade. O ouvinte não filtra o lado explicitamente.

## 5. Registro e consumidores

Em `jp.aquafactory.apprenticecodex`, [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) carrega os IDs em `<clinit>` nos offsets JVM 1017, 1029, 1041, 1053, na ordem da tabela. `item.armor.ElementMaidenRobeItem` monta os valores de `ElementMaidenRobeStats.createAttributeModifiers(ArmorItem.Type)` com a configuração de servidor em `ItemsServerConfig` e `MagicArmorServerConfig`. Atributos propostos alimentam o cálculo da entidade. Limites do atributo e outros modificadores podem alterar o total efetivo.

`MagicTools.resolveSchoolPowerAttribute` consulta o atributo pelo `SchoolTypeAccessor`, depois o mapa de equivalências e finalmente o ID da escola acrescido de `_spell_power` no mesmo namespace. Sem atributo resolvido, a parcela correspondente é omitida.

`supportsEnchantment` conserva o aceite herdado e admite `apprenticecodex:wisdom`. `isPrimaryItemFor` inclui encantamentos externos suportados. `isBookEnchantable` exige aprovação da superclasse e que os encantamentos do livro sejam vanilla ou suportados. `WisdomPolicy.isWisdomActiveWhileHeld` retorna falso. `WisdomResolver` também considera tags. Em armadura, cada nível soma uma unidade ao total U de `WisdomExperienceDropEvent`, junto com níveis de Curios e quatro vezes o maior nível válido das mãos. Para XP positivo do abate ou quebra do jogador, com U positivo, o pedido é `ceil(XP × (20 + U) / 20)`. O crédito efetivo depende do evento de drops.

`AttributeEnchantmentResolver.addModifiers` percorre os seis tipos presentes mesmo que a aplicação direta seja mais restrita. Exige nível L positivo e atributo resolvido. `AttributeEnchantmentType` e `Enchantments.*AmountPerLevel` dão os seguintes padrões por nível, configuráveis de 0 a `Double.MAX_VALUE`. `reservoir` soma 20L à mana máxima. Como `ADD_MULTIPLIED_BASE`, `alacrity` dá 0,02L à redução de recarga, `reflux` dá 0,05L à regeneração, `tense` dá 0,04L à redução do tempo de conjuração, `surge` dá 0,02L ao poder geral e `attunement` dá 0,03L ao poder da escola imbuída no índice 0.

## 6. Autoria, persistência e sincronização

`IPresetSpellContainer.initializeSpellContainer(ItemStack)` preserva um contêiner já presente e só inicializa o torso. O componente `irons_spellbooks:spell_container` acompanha a pilha, com uma posição, roda de magias e exigência de equipamento. A seleção pertence ao portador. A confirmação de uso, a magia e seus efeitos pertencem ao fluxo de cast do host. Atributos calculados na consulta e prévias do cliente não demonstram aplicação no servidor.

`syncArmorBonuses` persiste em `CUSTOM_DATA.ElementMaidenRobeSpellbookSchoolPowerBonuses` pares `Attribute` e `Amount` positivos por registro, ordenados por ID. Limpa pilhas do traje fora do conjunto ativo no inventário, armadura e mão secundária, substitui slots alterados por cópias e chama `broadcastChanges`. O recálculo ocorre na troca de armadura ou da peça, no `CurioChangeEvent` do grimório, login, renascimento, troca de dimensão e carga ou recarga da configuração SERVER do mod. `ClientChangeArchivistsGrimoireRowPacket` e `EnderGrimoireInscriptionMenu` também chamam `refresh`. Uma pilha fora desse alcance pode conter um mapa anterior. Só o torso acrescenta diretamente `surge` e `attunement` a Wisdom e chama o resolvedor de encantamentos.

`CalibrationAdjustmentStorage` lê `CUSTOM_DATA.ApprenticeCodexCalibrationAdjustments.Slots` com pares `Slot` e `Item`, normaliza a quantidade para um, aceita o ID conhecido se a leitura integral falhar e remove a raiz vazia ao escrever. `EndgameArmorScrollStorage` guarda uma cópia individual separada em `CUSTOM_DATA.ApprenticeCodexEndgameArmorScroll.Item`. Tirar o pergaminho limpa essa raiz. Tirar apenas o ajuste pode deixar o conteúdo inativo. O armazenamento independente existe só fora do torso. `SpellCalibrationImbueTarget.evaluateCalibrationImbue` exige magia válida, diferente de nula, `EMPTY` ou `none`, e posição disponível.

Com o ajuste, `EndgameArmorSpellSelectionEvents.onSpellSelection` em prioridade HIGH percorre cabeça, pernas e pés. Lê a magia válida no índice 0 do pergaminho e propõe a opção de índice 0 em `apprenticecodex_scrollwoven_head`, `apprenticecodex_scrollwoven_legs` ou `apprenticecodex_scrollwoven_feet`. `SpellSelectionStackResolver.resolveSelectionStack` devolve a peça daquele slot. Mudança de equipamento envolvendo esse tipo de armazenamento envia `EquipmentChangedPacket` ao `ServerPlayer`. Oferecer uma opção não consome o pergaminho nem prova início de conjuração.

## 7. Interoperabilidade e Mastery

Uma perk poderia mudar o orçamento escolar antes de `distributeEmptySlots`. A fração é aplicada em cada peça, portanto repetir o valor agregado do traje por peça multiplicaria o bônus. Correlacionar Mastery à conjuração aceita de Divine Possession. A decisão é uma hipótese de perk. As APIs, eventos e chamadas descritos demonstram o comportamento do provider. A autoridade da ação permanece no servidor. Black Arcana definiria a política, RPG Skill Tree cuidaria da progressão e Enshrouded da apresentação. Mastery deve contar uma ação aceita por proprietário e sessão. Equipar peças, consultar atributos, atualizar a seleção ou receber pacotes não cria conjurações. Sem validação do ponto de escrita, manter `NO_MUTATION` e falhar de forma fechada.

## 8. Reprodução e pendências

Usar o [roteiro de auditoria](../EXACT-1.0.1.1-N2-SCOPE.md) e os [hashes compartilhados](../EXACT-1.0.1.1-N2-EVIDENCE.json). Executar `javap -classpath apprentice_codex-1.0.1.1-mc1.21.1.jar -c -p -s jp.aquafactory.apprenticecodex.item.armor.ElementMaidenRobeItem` e repetir para as classes indicadas. Comparar as entradas de registro e os JSON acima com os métodos da revisão fixa.

- Fontes de apoio da versão publicada em [ElementMaidenRobeItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/ElementMaidenRobeItem.java), [ElementMaidenRobeStats](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/ElementMaidenRobeStats.java), [MagicArmorServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/MagicArmorServerConfig.java), [SpellCalibrationImbueHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellCalibrationImbueHelper.java), [ElementMaidenRobeSchoolPowerBonusEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/ElementMaidenRobeSchoolPowerBonusEvents.java), [DivinePossession](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/divinepossession/DivinePossession.java), [AttributeEnchantmentType](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/AttributeEnchantmentType.java), [EndgameArmorCalibration](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EndgameArmorCalibration.java), [EndgameArmorSpellSelectionEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EndgameArmorSpellSelectionEvents.java), [EndgameArmorExplosionKnockbackEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EndgameArmorExplosionKnockbackEvent.java), [EndgameArmorCreateCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/create/EndgameArmorCreateCompat.java).
- Intervalos de instruções JVM por método no JAR em `ElementMaidenRobeItem.initializeSpellContainer` 0–34, `ElementMaidenRobeItem.getDefaultAttributeModifiers` 0–169, `ElementMaidenRobeStats.<clinit>` 0–107, `MagicArmorServerConfig.define` 0–163, `ElementMaidenRobeSchoolPowerBonusEvents.refresh` 0–110, `ElementMaidenRobeSchoolPowerBonusEvents.distributeEmptySlots` 0–248, `ElementMaidenRobeSchoolPowerBonusEvents.resolveSchoolPowerBonuses` 0–160, `ElementMaidenRobeSchoolPowerBonusEvents.syncArmorBonuses` 0–170, `EndgameArmorCalibration.addAttributeModifiers` 0–454, `EndgameArmorSpellSelectionEvents.onSpellSelection` 0–90.
- Cenários do autor em [ElementMaidenRobeGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/armor/ElementMaidenRobeGameTests.java), [ScrollwovenArmorGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/armor/calibration/ScrollwovenArmorGameTests.java), [ArmorExplosionKnockbackGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/armor/calibration/ArmorExplosionKnockbackGameTests.java). Execução dos GameTests, configuração efetiva, datapacks e comportamento em partida permanecem `NÃO VERIFICADO`. Testar empate, livro vazio, troca de linha, retirada e transferência de uma peça e recusa da magia com três peças. Validar também a troca de ajustes com pergaminho armazenado e a soma das resistências ao recuo.
