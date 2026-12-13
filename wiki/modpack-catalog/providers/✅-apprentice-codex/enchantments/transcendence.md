# Transcendence

**Encantamento** · `apprenticecodex:transcendence` · `Registries.ENCHANTMENT` · ✅ contrato técnico estático concluído (N2)

O nome oficial em inglês vem de `enchantment.apprenticecodex.transcendence` em `assets/apprenticecodex/lang/en_us.json`. **Interpretação funcional** — Eleva em um o nível de uso de uma magia de pergaminho armazenado em equipamento compatível.

Apprentice's Codex #038 (`apprenticecodex`) 1.0.1.1 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Obtenção e limites declarados

`data/apprenticecodex/enchantment/transcendence.json` usa `#apprenticecodex:transcendence_enchantable` para `supported_items` e `primary_items`, com grupo de equipamento `hand`. A tag `data/apprenticecodex/tags/item/transcendence_enchantable.json` abrange 13 ID(s) de `apprenticecodex` após resolver referências locais.

- `shooting_star_mantle`, `quickcast_scroll_cartridge`, `autocast_amulet`, `satellite_followcast_amulet`, `archivists_grimoire`, `multipurpose_staffrifle`, `fullauto_rapidcast_spellrifle`
- `scrollcaster_gauntlet`, `chargecast_catalystbook`, `revolvercast_staff`, `elemental_bow`, `floatmount_broom`, `hoverride_broom`

Nível normal `L = 1…1`, peso 1, custo de bigorna declarado 8. A janela de seleção vai de `25 + 8 × (L − 1)` a `75 + 8 × (L − 1)`. Esses parâmetros orientam a oferta e a combinação. O pagamento real de XP e materiais depende da operação que as concluir. Sem grupo de exclusão próprio.

Em `data/minecraft/tags/enchantment/` o JAR declara `treasure`, `on_random_loot`, `tradeable`. Datapacks e regras do item podem alterar a seleção. Nenhum resultado de sorteio é garantido.

`enchantment.Enchantments.TRANSCENDENCE` identifica a entrada. O leitor `Enchantments.getLevel(ItemStack, ResourceKey<Enchantment>) → int` usa `EnchantmentHelper.getEnchantmentsForCrafting` no offset 14 e o nível do holder correspondente no 71. Pilha nula, vazia ou sem a chave dá zero. O nível fica nos componentes do item. O teto do JSON regula obtenção normal. A interpretação de níveis forçados cabe ao consumidor.

## Ativação e autoridade

Em `enchantment.TranscendenceHelper.resolveScrollSpellLevel(ItemStack, int)`, a pilha fonte precisa implementar `TranscendenceTarget` e conter o encantamento com L > 0. O teste ocorre no equipamento que fornece o pergaminho. Um nível forçado em item alheio ao marcador não basta. `resolveScrollSpellData(ItemStack, SpellData)` devolve EMPTY para registro vazio ou magia nula.

## Cálculo, consumidores e resultado

O nível solicitado é o original quando a condição falha e `original + 1` quando passa (offsets 14–25), inclusive para inscrições antigas III. O auxiliar não limita ao máximo ordinário da magia. O novo SpellData preserva magia e trava. A entrada deve ser o nível guardado, pois reaplicar o auxiliar sobre um valor corrigido acumularia aumentos.

- `item.chargecastcatalystbook.ChargecastCatalystbook`, `ScrollcasterGauntlet` e `RevolvercastStaff` resolvem dados dos espaços de calibração. `MultipurposeStaffrifle`, `FullautoRapidcastSpellrifle` e `ElementalBowModeManager.ResolvedDefinition.resolveSpellLevel` usam o nível corrigido no perfil.
- Nos Curios, `QuickcastScrollCartridge`, `AutocastAmulet`, `SatelliteFollowcastAmulet` e `ArchivistsGrimoire` usam os dados derivados. `ShootingStarMantleEvents` e `entity.broom.BroomSpellSelectionEvents` oferecem seleções com o ajuste. Na vassoura montada a correção incide nos pergaminhos, excluindo Call Broom.
- Por exemplo, `ChargecastCatalystbook.resolveScrollSpellData` alimenta a seleção antes de `AbstractSpell.getLevelFor(int, LivingEntity)`. Em Iron's Spells ’n Spellbooks 3.16.4 (#342, SHA-1 `6a3758ab1861176cebe5fb0b3b536a0b3f678213`), o método (6–64) considera Curios, publica `ModifySpellLevelEvent` e devolve o nível do evento. A seleção pode ser recusada nas verificações de cast do equipamento. Mana, recarga e efeitos dependem da magia e do nível consumido. N/A para débito ou ataque independente deste auxiliar.

## Estado e autoria

O dono da ação continua sendo o usuário da seleção ou o portador acionado pelo equipamento. A correção é transitória. Mantém o pergaminho original, sem gravar o bônus na pilha nem enviar um pacote de nível próprio. A prévia também pode consultar o mesmo cálculo.

## Interoperabilidade e Mastery

O evento de nível é API real mais ampla que o auxiliar. Uma perk de bônus para pergaminhos teria de distinguir o nível salvo do já ajustado. Mastery deveria usar o cast aceito e deduplicar prévia, seleção e recast da mesma ação. A regra nativa pertence ao provider. Uma perk exigiria política do Black Arcana, progressão no RPG Skill Tree e apresentação no Enshrouded. Hipótese sem integração mutadora homologada.

## Auditoria e pendências

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Hashes e evidências](../EXACT-1.0.1.1-N2-EVIDENCE.json)

Conferência estática por `javap -c -p -s` nos métodos indicados sob `jp.aquafactory.apprenticecodex` e leitura dos recursos do JAR. Fontes da revisão 1.0.1.1 e cenários do autor para conferência — [Enchantments](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/Enchantments.java) · [TranscendenceHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/TranscendenceHelper.java) · [TranscendenceTarget](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/enchantment/TranscendenceTarget.java) · [ChargecastCatalystbook](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/chargecastcatalystbook/ChargecastCatalystbook.java) · [BroomSpellSelectionEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/entity/broom/BroomSpellSelectionEvents.java) · [StoredScrollCastingGameTests](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/gametest/spell/casting/StoredScrollCastingGameTests.java).

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.enchantment.TranscendenceHelper` · SHA-256 da classe `6208f9fc40cdcba771718e9ffbc0bb99766fff299ebfcdbb51b6471d984b5423`. SHA-256 do JSON `739a6b2f011e852138a948bd4a9f3f1f3e8a0fc48db6587f4a013cf099934fec`.

**NÃO VERIFICADO** em execução. GameTests do autor sem execução nesta auditoria. Em servidor dedicado com o cliente do pacote, conferir nível salvo e efetivo no teto, com L forçado III, Curios e tentativa recusada por mana.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
