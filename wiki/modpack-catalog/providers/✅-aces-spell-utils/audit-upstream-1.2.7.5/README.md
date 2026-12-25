# Ace's Spell Utils 1.2.7.5: material upstream não certificado

Esta pasta fica fora da contagem de fichas. A versão registrada na modlist é a **1.2.7.2** (`aces_spell_utils-1.2.7.2-1.21.1.jar`), com 118/118 contratos estáticos certificados. Nenhuma evidência no repositório demonstra a instalação da 1.2.7.5.

## Por que o fechamento 1.2.7.5 foi retirado

1. O fechamento atribuía ao JAR 1.2.7.5 o SHA-256 e o ID de arquivo do JAR 1.2.7.2.
2. O manifesto repetia os hashes da 1.2.7.2 em todos os 242 caminhos comuns. Recalculados sobre `AceTheEldritchKing/Aces_Spell_Utils@df7f5d4ad3caa152b63975b453dcc687782a0d7d`, 20 não conferem:

- `build.gradle`
- `gradle.properties`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/AcesSpellUtils.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/entity/mobs/GenericBossEntity.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/armor/ExtendedGeoArmorItem.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/curios/ExampleImbueCurioItem.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/curios/ExamplePassiveAbilitySpellbook.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/curios/ExamplePresetCurioItem.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/misc/ExampleLootBagItem.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/staves/ExampleImbueStaffItem.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/weapons/ExampleAPMagicSwordItem.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/weapons/ExampleAPSwordItem.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/items/example/items/weapons/ExampleGunItem.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/network/TriggerImpactFramePacket.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ExampleItemRegistry.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/spells/AbstractSummonSpell.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/utils/ASUtils.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/utils/AcesSpellUtilsConfig.java`
- `src/main/java/net/acetheeldritchking/aces_spell_utils/utils/boss_music/BossMusicManager.java`
- `src/main/resources/data/aces_spell_utils/tags/irons_spellbooks/spells/slash_like_spell.json`

O manifesto foi mantido sem alteração, apenas como registro. Não o use como evidência.

## O que há aqui

Quatro fichas sem certificado (`config/impact-frame-toggle.md`, `systems/advanced-teleport-spell.md`, `systems/extended-abstract-spell.md`, `systems/merchant-trade-utils.md`). Seus links apontam para o branch `main`, que é móvel.

## Se a 1.2.7.5 for confirmada como instalada

Registrar o JAR (SHA-256, ID, tamanho), gerar manifesto novo, reauditar as fichas afetadas pelos 20 arquivos modificados e certificar as quatro novas antes de mover qualquer uma de volta.
