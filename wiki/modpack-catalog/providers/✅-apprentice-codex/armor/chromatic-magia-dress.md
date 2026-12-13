# Chromatic Magia Dress

✅ Contrato técnico estático N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `NO_MUTATION` · `physical_qa=NOT_TESTED`

## 1. Identidade e proveniência

Apprentice's Codex (`apprenticecodex`), entrada 038, versão 1.0.1.1 para Minecraft 1.21.1, NeoForge 21.1.250 e Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. O registro é de item em `registry.ItemRegistry.ITEMS`. Os nomes em inglês vêm de `assets/apprenticecodex/lang/en_us.json`. A leitura funcional em português é editorial.

**Conjunto de armadura.** Converte o histórico de escolas de cada peça em poder mágico, com um filtro de conjuração diferente por posição. A ficha agrupa as quatro posições da classe `ChromaticMagiaDressItem`. Cada linha identifica um item próprio do registro.

| ID | Nome oficial | Slot | Defesa | Tenacidade | Durabilidade | Base da receita |
|---|---|---|---:|---:|---:|---|
| `apprenticecodex:chromatic_magia_dress_hat` | Chromatic Magia Dress Hat | HEAD | 2 | 1 | 407 | `#irons_spellbooks:wizard_base_helmet` |
| `apprenticecodex:chromatic_magia_dress_coat` | Chromatic Magia Dress Coat | CHEST | 7 | 1 | 592 | `#irons_spellbooks:wizard_base_chestplate` |
| `apprenticecodex:chromatic_magia_dress_leggings` | Chromatic Magia Dress Leggings | LEGS | 6 | 1 | 555 | `#irons_spellbooks:wizard_base_leggings` |
| `apprenticecodex:chromatic_magia_dress_boots` | Chromatic Magia Dress Boots | FEET | 2 | 1 | 481 | `#irons_spellbooks:wizard_base_boots` |

As receitas estão em `data/apprenticecodex/recipe/<caminho do ID>.json`. O tipo `minecraft:smithing_transform` declara uma peça de saída por base, com molde `irons_spellbooks:arcane_rune` e adição `irons_spellbooks:mithril_scrap`.

## 2. Equipar e ativar

`ArmorItem` fornece a base da peça. `getDefaultAttributeModifiers(ItemStack)` preserva as entradas herdadas e pede os bônus para `EquipmentSlotGroup.bySlot(type.getSlot())`. O portador recebe a contribuição quando a pilha está na posição correspondente e o atributo está disponível. Retirar a peça encerra essa contribuição. `ISpellContainer.create(1,true,true)` abre uma vaga vazia no torso. A presença da vaga não garante a aceitação de um pergaminho. O torso passa pelo filtro de extração de `SpellCalibrationImbueHelper` mediante a inclusão da classe em `isAllowedExtractionItem`. Para inserir, `canPlaceScrollAt` exige alvo suportado, índice válido, magia de pergaminho, permissão `Utils.canImbue` e simulação bem-sucedida com magia removível.

## 3. Efeitos e condições específicas

`ChromaticMagiaDressCastEvent.onSpellCast(SpellOnCastEvent)` em LOWEST consulta jogador de servidor, `MagicData` e magia pelo ID. `recordCast` descarta dono sem dados, magia nula ou `none` e recast já ativo. Para cada peça equipada, `shouldRecord` testa o tipo. Chapéu registra `LONG`, casaco registra a ativação inicial quando `getRecastCount(nível,jogador) > 0`, calças registram `CONTINUOUS` e botas registram `INSTANT`. Uma ativação elegível pode alimentar o casaco e outra peça. Não se exige dano aceito.

`ChromaticMagiaDressHistory.append(ItemStack,SchoolType)` adiciona a escola identificável ao fim de `CUSTOM_DATA.ChromaticMagiaDressSchoolHistory`. Elimina as entradas mais antigas até restarem 20 por pilha. `readSchools` ignora IDs inválidos ou ausentes do registro. `addHistorySpellPowerModifiers` soma, por ocorrência resolvida, `Items.ChromaticMagiaDress.schoolSpellPowerBonusPerHistory` de `ChromaticMagiaDressServerConfig`, padrão 0,01, faixa 0–10, por `ADD_MULTIPLIED_BASE` na escola. Vinte ocorrências iguais dão +0,20 da base naquela peça no padrão. O corte acontece ao gravar.

## 4. Valores e cálculo

`ChromaticMagiaDressStats.MATERIAL` e `createProperties(ArmorItem.Type)` definem pilha de uma peça, encantabilidade 22, resistência a recuo do material 0 e durabilidade do tipo multiplicada por 37. A tenacidade na tabela inclui os modificadores próprios da peça. O teste de reparo adicional usa `irons_spellbooks:mithril_scrap`, preservando o teste herdado. A propriedade `fireResistant` protege o item caído.

Por peça, `MAX_MANA` recebe +125 por `ADD_VALUE`. `Items.ChromaticMagiaDress.spellPowerBonusPerPiece` define o bônus de `SPELL_POWER` por `ADD_MULTIPLIED_BASE`, padrão `0.10` em `[0,10]`. Com quatro peças sem outros ajustes, isso soma +500 de capacidade e +40% da base do poder geral. `MagicArmorAttributeHelper.addModifier` omite parcelas configuradas iguais a zero. Mana máxima é capacidade. Usar a armadura não reabastece a reserva automaticamente.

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

Em `jp.aquafactory.apprenticecodex`, [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) carrega os IDs em `<clinit>` nos offsets JVM 969, 981, 993, 1005, na ordem da tabela. `item.armor.ChromaticMagiaDressItem` monta os valores de `ChromaticMagiaDressStats.createAttributeModifiers(ArmorItem.Type)` com a configuração de servidor em `ItemsServerConfig` e `MagicArmorServerConfig`. Atributos propostos alimentam o cálculo da entidade. Limites do atributo e outros modificadores podem alterar o total efetivo.

`MagicTools.resolveSchoolPowerAttribute` consulta o atributo pelo `SchoolTypeAccessor`, depois o mapa de equivalências e finalmente o ID da escola acrescido de `_spell_power` no mesmo namespace. Sem atributo resolvido, a parcela correspondente é omitida.

`supportsEnchantment` conserva o aceite herdado e admite `apprenticecodex:wisdom`. `isPrimaryItemFor` inclui encantamentos externos suportados. `isBookEnchantable` exige aprovação da superclasse e que os encantamentos do livro sejam vanilla ou suportados. `WisdomPolicy.isWisdomActiveWhileHeld` retorna falso. `WisdomResolver` também considera tags. Em armadura, cada nível soma uma unidade ao total U de `WisdomExperienceDropEvent`, junto com níveis de Curios e quatro vezes o maior nível válido das mãos. Para XP positivo do abate ou quebra do jogador, com U positivo, o pedido é `ceil(XP × (20 + U) / 20)`. O crédito efetivo depende do evento de drops.

## 6. Autoria, persistência e sincronização

`IPresetSpellContainer.initializeSpellContainer(ItemStack)` preserva um contêiner já presente e só inicializa o torso. O componente `irons_spellbooks:spell_container` acompanha a pilha, com uma posição, roda de magias e exigência de equipamento. A seleção pertence ao portador. A confirmação de uso, a magia e seus efeitos pertencem ao fluxo de cast do host. Atributos calculados na consulta e prévias do cliente não demonstram aplicação no servidor.

O histórico acompanha a peça. A deduplicação contínua fica em memória. `shouldRecordContinuousCast` só a aplica com conjuração contínua ativa coincidente em ID, nível, origem e slot. A chave inclui também UUID do jogador e sessão, nula localmente. A última chave local expira no `PlayerTickEvent.Post` se a conjuração cessa ou muda. `RemoteOwnerCastRunner` alimenta `recordRemoteOwnerCast` ou `recordRemoteOwnerContinuousCast` para o proprietário, com a condição anterior de recast. Sessões remotas contínuas usam conjunto de chaves e `clearRemoteOwnerContinuousCast`. Logout e troca de dimensão limpam os dois mapas, preservando o histórico na pilha.

`CalibrationAdjustmentStorage` lê `CUSTOM_DATA.ApprenticeCodexCalibrationAdjustments.Slots` com pares `Slot` e `Item`, normaliza a quantidade para um, aceita o ID conhecido se a leitura integral falhar e remove a raiz vazia ao escrever. `EndgameArmorScrollStorage` guarda uma cópia individual separada em `CUSTOM_DATA.ApprenticeCodexEndgameArmorScroll.Item`. Tirar o pergaminho limpa essa raiz. Tirar apenas o ajuste pode deixar o conteúdo inativo. O armazenamento independente existe só fora do torso. `SpellCalibrationImbueTarget.evaluateCalibrationImbue` exige magia válida, diferente de nula, `EMPTY` ou `none`, e posição disponível.

Com o ajuste, `EndgameArmorSpellSelectionEvents.onSpellSelection` em prioridade HIGH percorre cabeça, pernas e pés. Lê a magia válida no índice 0 do pergaminho e propõe a opção de índice 0 em `apprenticecodex_scrollwoven_head`, `apprenticecodex_scrollwoven_legs` ou `apprenticecodex_scrollwoven_feet`. `SpellSelectionStackResolver.resolveSelectionStack` devolve a peça daquele slot. Mudança de equipamento envolvendo esse tipo de armazenamento envia `EquipmentChangedPacket` ao `ServerPlayer`. Oferecer uma opção não consome o pergaminho nem prova início de conjuração.

## 7. Interoperabilidade e Mastery

Uma perk poderia graduar a parcela por ocorrência no consumo do histórico. Alterar a janela também afetaria o descarte na gravação. Para Mastery, correlacionar dono, magia e sessão antes do laço das peças e distinguir invocação inicial de recast. A decisão é uma hipótese de perk. As APIs, eventos e chamadas descritos demonstram o comportamento do provider. A autoridade da ação permanece no servidor. Black Arcana definiria a política, RPG Skill Tree cuidaria da progressão e Enshrouded da apresentação. Mastery deve contar uma ação aceita por proprietário e sessão. Equipar peças, consultar atributos, atualizar a seleção ou receber pacotes não cria conjurações. Sem validação do ponto de escrita, manter `NO_MUTATION` e falhar de forma fechada.

## 8. Reprodução e pendências

Usar o [roteiro de auditoria](../EXACT-1.0.1.1-N2-SCOPE.md) e os [hashes compartilhados](../EXACT-1.0.1.1-N2-EVIDENCE.json). Executar `javap -classpath apprentice_codex-1.0.1.1-mc1.21.1.jar -c -p -s jp.aquafactory.apprenticecodex.item.armor.ChromaticMagiaDressItem` e repetir para as classes indicadas. Comparar as entradas de registro e os JSON acima com os métodos da revisão fixa.

- Fontes de apoio da versão publicada em [ChromaticMagiaDressItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/ChromaticMagiaDressItem.java), [ChromaticMagiaDressStats](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/ChromaticMagiaDressStats.java), [MagicArmorServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/MagicArmorServerConfig.java), [SpellCalibrationImbueHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellCalibrationImbueHelper.java), [ChromaticMagiaDressCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/ChromaticMagiaDressCastEvent.java), [ChromaticMagiaDressHistory](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/ChromaticMagiaDressHistory.java), [ChromaticMagiaDressServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ChromaticMagiaDressServerConfig.java), [RemoteOwnerCastRunner](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/remoteownercast/RemoteOwnerCastRunner.java), [EndgameArmorCalibration](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EndgameArmorCalibration.java), [EndgameArmorSpellSelectionEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EndgameArmorSpellSelectionEvents.java), [EndgameArmorExplosionKnockbackEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/armor/EndgameArmorExplosionKnockbackEvent.java), [EndgameArmorCreateCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/create/EndgameArmorCreateCompat.java).
- Intervalos de instruções JVM por método no JAR em `ChromaticMagiaDressItem.initializeSpellContainer` 0–29, `ChromaticMagiaDressItem.getDefaultAttributeModifiers` 0–163, `ChromaticMagiaDressStats.<clinit>` 0–108, `MagicArmorServerConfig.define` 0–163, `ChromaticMagiaDressCastEvent.recordCast` 0–135, `ChromaticMagiaDressCastEvent.shouldRecord` 0–112, `ChromaticMagiaDressHistory.append` 0–73, `ChromaticMagiaDressItem.addHistorySpellPowerModifiers` 0–97, `EndgameArmorCalibration.addAttributeModifiers` 0–454, `EndgameArmorSpellSelectionEvents.onSpellSelection` 0–90.
- Cenários do autor em [MagicArmorGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/armor/MagicArmorGameTests.java), [ScrollwovenArmorGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/armor/calibration/ScrollwovenArmorGameTests.java), [ArmorExplosionKnockbackGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/equipment/armor/calibration/ArmorExplosionKnockbackGameTests.java). Execução dos GameTests, configuração efetiva, datapacks e comportamento em partida permanecem `NÃO VERIFICADO`. Conferir 21 registros, mudança de dono, duas sessões remotas, conjuração contínua sem sessão coincidente e atualização de atributos após mudança de escola. Validar também a troca de ajustes com pergaminho armazenado e a soma das resistências ao recuo.
