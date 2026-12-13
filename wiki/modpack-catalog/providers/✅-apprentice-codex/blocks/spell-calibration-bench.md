# Spell Calibration Bench

**`apprenticecodex:spell_calibration_bench`** · bloco e item · ItemRegistry e BlockRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`block.apprenticecodex.spell_calibration_bench`). Interpretação funcional em português — instala ajustes e troca pergaminhos ou magias gravadas no próprio equipamento.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

A receita de fabricação em grade `data/apprenticecodex/recipe/spell_calibration_bench.json` produz 1 por operação. Padrão `ACI/SSS/F F` com A = `minecraft:amethyst_shard`, C = `irons_spellbooks:magic_cloth`, F = `#minecraft:wooden_fences`, I = `irons_spellbooks:scroll`, S = `#minecraft:wooden_slabs`.

`SpellCalibrationBench.useWithoutItem` abre o menu no servidor. Slot 0 recebe uma unidade que implemente `SpellCalibrationAdjustmentTarget` ou seja visível a `SpellCalibrationImbueHelper.isVisibleImbueTarget` (recipiente passível de inscrição por `Utils.canImbue`, inclusive após preparar cópia, excluindo `ArcaneAnvilImbueBlockItem`). Slots 1–3 reservam ajustes e 4–13 pergaminhos, uma unidade por posição. O shift-click prioriza ajuste compatível, depois equipamento, depois Scroll, com exceção do Mithril Freecast Staff para este último.

### Ajustes

O índice local deve estar entre 0 e `getCalibrationAdjustmentSlotCount(alvo) − 1`. `CalibrationAdjustmentProfile.canPlace` admite retirada por pilha vazia e usa a primeira regra que aceite o candidato. Compara as demais posições contra conflitos da regra e grupos exclusivos. As políticas admitem repetição, unicidade de regra ou de chave. `setAdjustment` envia cópia unitária para `trySetCalibrationAdjustment`. A implementação padrão revalida, grava e chama `onCalibrationAdjustmentsChanged` apenas no sucesso. O menu não usa o retorno dessa tentativa como confirmação.

`CalibrationAdjustmentStorage` usa `CUSTOM_DATA.ApprenticeCodexCalibrationAdjustments.Slots` com Slot e Item. Prefere o formato canônico, lê o legado se ausente e migra o conjunto ao escrever, removendo o legado. Se a pilha canônica não desserializar tenta recriar pelo ID registrado diferente de ar, com possível perda de componentes. Os limites de posições ativas, os perfis e bônus pertencem a cada equipamento.

### Inscrição e extração

`getEnabledScrollSlotCount` consulta a implementação do alvo. Há caminhos de armazenamento próprios para Shooting Star Mantle, Fullauto Rapidcast Spellrifle, Multipurpose Staffrifle, Elemental Bow, Quickcast Scroll Cartridge, Scrollcaster Gauntlet, Chargecast Catalystbook, Revolvercast Staff, Autocast Amulet, Satellite Followcast Amulet, vassouras e as armaduras que `EndgameArmorCalibration` trata como depósito. Mithril Freecast Staff retorna zero. Nos demais casos vale a capacidade do `ISpellContainer` visível. Ao trocar o alvo, `refreshTargetCalibration` trata migração do arco, escola e seleção dos itens aplicáveis, recipientes legados e inicialização de amuletos.

- Inserir exige índice habilitado, `Scroll` com magia no índice 0 e caminho de persistência. `evaluateScrollAt` delega diretamente a `StoredSpellCalibrationImbueTarget` quando armazena pergaminhos. O contrato padrão rejeita magia vazia, `none`, magia não aceita ou slot indisponível. `ACCEPTED_USABLE` e `ACCEPTED_CURRENTLY_UNUSABLE` permitem inserir. O segundo sinaliza que a condição atual de uso falha.
- Para inscrição em recipiente, `isSupportedTarget` bloqueia `UniqueItem` e `ArcaneAnvilImbueBlockItem`, prepara cópia e exige capacidade positiva. A seleção inclui itens restritos, famílias AbstractSpellGunItem, AbstractImbuedMagicWeaponItem, AbstractImbueShieldItem e AbstractOffhandMagicItem, Magi Agent Suit, Chromatic Magia Dress, Alchemists Flask ou `#apprenticecodex:spellcaster_workbench_extractable` (enchanted_circlet, enchantress_robe, soulcollector_robe, chromatic_magia_dress_coat, stealth_rune_armor_body, mana_force_blade e spell_reaper_scythe). Passam armas AbstractSpellGunItem, alvos com magia removível ou com inscrição possível. Para restritos a sondagem percorre magias habilitadas, do mínimo ao máximo de cada uma. O menu exige ainda `hasOperationalImbueTarget`, com ramos para peças com slot das duas armaduras, três escudos, armas e alvos sem ajuste.
- `canPlaceScrollAt` exige permissão específica ou `Utils.canImbue` e testa em cópia se a magia poderá ser removida. `applySpellAt` remove o conteúdo do índice na cópia mutável, tenta adicionar a nova magia com o mesmo nível e só publica via `ISpellContainer.set` no sucesso. `removeScrollAt` requer `canRemoveWorkbenchSpell` para restritos ou `SpellData.canRemove` nos demais. Recria pergaminho com a mesma magia e nível e grava remoção bem-sucedida. A alteração ou limpeza de magia predefinida é lembrada pelos alvos compatíveis. A prévia bloqueada não é uma saída.
- `mayPickup` permite recuperar conteúdo mesmo de índice desativado em alvo com ajustes. Na via de inscrição simples exige índice habilitado. A extração de Scroll por ServerPlayer fora do depósito solicita o avanço `EXTRACT_SPELLCASTER_GUN_SCROLL`. A bancada não cobra XP nem consome catalisador adicional. O menu sincroniza slots e ao fechar devolve a pilha modificada ao jogador no servidor. Não há inventário persistente da bancada.

Dano, alvo vivo, nível de magia, mana, recarga, duração de status e projétil próprios são N/A nesta operação de inventário.

## Interoperabilidade

As interfaces de perfil e inscrição são extensões reais. Uma perk de slots precisaria conciliar limite do menu, armazenamento e consumidores de cada item. Evitar Mastery por alternância reversível, prévia, avanço ou abertura. Confirmar mudança persistida e eventual uso separadamente. Black Arcana define a política de Mastery, RPG Skill Tree controla a progressão e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [SpellCalibrationBenchMenu](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spellcalibrationbench/SpellCalibrationBenchMenu.java) · `setAdjustment(int, ItemStack)` · 42 → `trySetCalibrationAdjustment`.
- [SpellCalibrationBenchMenu](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spellcalibrationbench/SpellCalibrationBenchMenu.java) · `canPlaceScrollAt(int, ItemStack)` · 32 → `evaluateScrollAt`, 35 → `canInsert`.
- [SpellCalibrationBenchMenu](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spellcalibrationbench/SpellCalibrationBenchMenu.java) · `setScroll(int, ItemStack)` · 418 → `removeScrollAt`, 441 → `setScrollAt`.
- [SpellCalibrationImbueHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellCalibrationImbueHelper.java) · `applySpellAt(ItemStack, int, SpellData)` · 50 → `removeSpellAtIndex`, 68 → `addSpellAtIndex`, 86 → `set`.
- [CalibrationAdjustmentStorage](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/CalibrationAdjustmentStorage.java) · `set(ItemStack, int, int, ItemStack, HolderLookup$Provider)` · 37 → `writeCanonical`, 41 → `removeLegacy`.

Cenários em `CalibrationImbueGameTests`, `CalibrationAdjustmentRulesGameTests` e `LegacyCalibrationMigrationGameTests`. Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Testar migração, regra exclusiva, remoção bloqueada, magia inserível mas inutilizável, sincronização e troca rápida.
