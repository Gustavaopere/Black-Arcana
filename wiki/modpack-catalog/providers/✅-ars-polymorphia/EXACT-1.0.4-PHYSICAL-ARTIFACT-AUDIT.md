# Ars Polymorphia - auditoria exata do artefato físico 1.0.4

Status: EXACT PHYSICAL JAR AUDITED / SOURCE-PINNED 97c0838 / ZERO SEMANTIC-MAGIC OWNED ACTIONS

## Artefato

- Caminho (MODS_PATH): C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_polymorphia-1.0.4.jar
- SHA1: a846a4945c0a0b4cecf171f7d1b352d8a69f43c5
- SHA256: 0e5aebd79c186516410174b7a58fb003d496f13385209c0cb4f514bc7b78a05b
- Bytes: 21114
- Data do arquivo: 2026-11-15 19:32:27 -0300

## Inventário estrutural (jar tf)

Total: 20 entries (files).
- 10 classes: ArsPolymorphia, CraftingLecternTileAccessor, CraftingLecternTileMixin, CraftingTerminalMenuAccessor, CraftingTerminalScreenMixin, APNetworking, APNetworking\, PacketResetCraftingResult, CraftingTerminalWidget, Widgets.
- 7 PNG assets: ars_polymorphia.png (logo) + 6 GUI sprites (selector_button*, output_button*, current_output* with highlighted variants).
- 3 metadata: ars_polymorphia.mixins.json, META-INF/neoforge.mods.toml, META-INF/MANIFEST.MF.
- No refmap.json present in JAR (declared in mixin config as ars_polymorphia.refmap.json but absent from jar tf inventory).
- Inventário (jar tf): 33 entries total = 20 file entries + 13 directory entries. Files (20): 10 class files (ArsPolymorphia, CraftingLecternTileAccessor, CraftingLecternTileMixin, CraftingTerminalMenuAccessor, CraftingTerminalScreenMixin, APNetworking, APNetworking$ClientMessageHandler inner class, PacketResetCraftingResult, CraftingTerminalWidget, Widgets), 7 PNG assets (ars_polymorphia.png + 6 GUI sprites: selector_button, selector_button_highlighted, output_button, output_button_highlighted, current_output, current_output_highlighted), 3 metadata files (ars_polymorphia.mixins.json, META-INF/neoforge.mods.toml, META-INF/MANIFEST.MF).

Sem diretório data/. Sem registries JSON de spells/glyphs/rituals. Sem classes de item/bloco/entidade/efeito/spell.

## Metadata (neoforge.mods.toml)

- modId=ars_polymorphia, version=1.0.4, displayName=Ars Polymorphia, licença GNU LGPL 3.0.
- deps:
neoforge [21.1.228,) required; minecraft [1.21,1.21.1) required (excludes 1.21.1; host runs 1.21.1 — range not satisfied) (excludes 1.21.1; host runs 1.21.1 — range not satisfied); ars_nouveau [5.13.4,) required AFTER BOTH; polymorph [1.0.7,) required AFTER SERVER (serverSideOnly=true).
- mixin: [[mixins]] config="ars_polymorphia.mixins.json".

## Mixin config

-
required: true, minVersion: 0.8, package: dev.qther.ars_polymorphia.mixin, compatibilityLevel: JAVA_21,
refmap (declared in mixin config): ars_polymorphia.refmap.json (NOTE: no refmap.json file present in the JAR).
- mixins (common): CraftingLecternTileAccessor, CraftingLecternTileMixin, CraftingTerminalMenuAccessor.
- client: CraftingTerminalScreenMixin.
- defaultRequire: 1.

## Evidência de bytecode (javap)

- ArsPolymorphia: @Mod("ars_polymorphia"); construtor registra APNetworking.register(IEventBus); onDatapackSyncEvent guardado por !FMLEnvironment.production injeta 2 receitas de teste (ars_nouveau:novice_spell_book a partir de bookshelves / planks+book) via PolymorphApi.getInstance().getRecipeManager() e CraftingLecternTile.getRecipeManager(); não registra items/blocks/entities/effects/spells.
- APNetworking: PROTOCOL_VERSION="1";
registerPayloads registra play-to-server ResetCraftingResultPacket.TYPE (codec/stream UNIT_CODEC); handler ServerMessageHandler#handle obtém ServerPlayer e delega para ResetCraftingResultPacket#handle.
- ResetCraftingResultPacket: TYPE = ars_polymorphia:reset_crafting_result; handle: exige sender.containerMenu instanceof CraftingTerminalMenu, obtém lectern tile/matrix/level, resolve receita via PolymorphApi.common().getRecipeManager().getPlayerRecipe(menu, RecipeType.CRAFTING, matrix, level, sender), seleciona no PlayerRecipeData, chama invokeOnCraftingMatrixChanged, faz currentRecipe = holder.value(), broadcast; no-op em falhas.
- CraftingLecternTileMixin: @Inject HEAD cancellable em onCraftingMatrixChanged(UUID); re-resolve receitas de crafting válidas do CraftingLecternTile pelo RecipeManager, preserva seleção Polymorph válida, sincroniza SPacketRecipesList/SPacketPlayerRecipeSync, atualiza currentRecipe/slot; cancela método original quando aplicável.
- CraftingTerminalScreenMixin: client; @Inject em init (RETURN) cria RecipesWidget.create((CraftingTerminalScreen)(Object)this) e envia PacketResetCraftingResult.INSTANCE ao servidor (PacketDistributor.sendToServer). Sem hooks nomeados além do mixin.
- Accessors: apenas invoker/accessor para refresh Ars e acesso ao slot/tile.

## Diferença observada vs 1.0.3

- 1.0.3 (fonte e09b6c9, doc anterior): tinha StorageTerminalMenuAccessor (common) e dep polymorph sem serverSideOnly; sem OnDatapackSyncEvent de teste visível no contrato 1.0.3 documentado.
- 1.0.4 (este jar): remove StorageTerminalMenuAccessor; adiciona serverSideOnly=true na dep polymorph; adiciona listener de sync de datapack guardado por !FMLEnvironment.production.
- Sem mudança de universo semântico: continua bridge de resolução de conflito de crafting (0 ações mágicas próprias).

## Conclusão

Universo de objetos mágicos/perk-relevantes próprios independentes: **0**. Superfície é adapter técnico bridge (crafting recipe conflict) com contrato estático documentável; runtime QA permanece fail-closed.
