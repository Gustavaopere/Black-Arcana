# Ars Polymorphia

Status: CATALOGED / EXACT PHYSICAL 1.0.4 / SOURCE-PINNED 97c0838 / ZERO SEMANTIC-MAGIC OWNED ACTIONS / +0 STRICT / RUNTIME QA FAIL-CLOSED

## Identidade física (artefato aplicável)

- JAR físico (MODS_PATH): ars_polymorphia-1.0.4.jar
- modId: ars_polymorphia
- versão: 1.0.4
- Minecraft/loader (decl.): Minecraft `[1.21,1.21.1)` (exclui 1.21.1; host roda 1.21.1 — range NÃO satisfeita, compatibilidade NÃO presumida) / NeoForge `[21.1.228,)`, loader `[4,)`.
- SHA1: a846a4945c0a0b4cecf171f7d1b352d8a69f43c5
- SHA256: 0e5aebd79c186516410174b7a58fb003d496f13385209c0cb4f514bc7b78a05b
- tamanho: 21114 bytes
- Inventário JAR (jar tf): **33 entries totais = 20 file entries + 13 directory entries**. Files (20): 10 class files (`ArsPolymorphia`, `CraftingLecternTileAccessor`, `CraftingLecternTileMixin`, `CraftingTerminalMenuAccessor`, `CraftingTerminalScreenMixin`, `APNetworking`, `APNetworking$ClientMessageHandler` inner class, `PacketResetCraftingResult`, `CraftingTerminalWidget`, `Widgets`) + 7 PNG assets (`ars_polymorphia.png` logo + 6 GUI sprites: selector_button, selector_button_highlighted, output_button, output_button_highlighted, current_output, current_output_highlighted) + 3 metadata files (`ars_polymorphia.mixins.json`, `META-INF/neoforge.mods.toml`, `META-INF/MANIFEST.MF`). `refmap.json` declarado no mixin config (`ars_polymorphia.refmap.json`) mas **ausente do JAR**. Sem `data/`, sem registries de spells/glyphs/rituais/itens/blocos/entidades.

## Divergência modlist x instalação (registrada)

- Modlist oficial (
neoforge-rpg-skilltree PROJECT-INSTRUCTIONS/modlist/modlist.md, consultada nesta sessão): entrada 048 declara instalado ars_polymorphia-1.0.3.jar / 1.0.3, com nota de update 1.0.4 (CurseForge file 9433369, "Dependência Ars Nouveau 5.13.4 e ABI a conferir").
- Instalação física (MODS_PATH.txt -> C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods): contém ars_polymorphia-1.0.4.jar (2026-11-15, 21114 bytes), **sem** ars_polymorphia-1.0.3.jar.
- Contrato estático reancorado no artefato físico 1.0.4. Não afirmar paridade binária 1.0.3==1.0.4. O catálogo anterior 1.0.3 (source e09b6c9) permanece válido como histórico daquela versão.

## Fonte exata (source-pinned)

- Repo: Vonr/Ars-Polymorphia
- Tag/commit: 97c0838b5a89645cc60217e8e15e85dfefc75a2c (tag 1.0.4)
- gradle.properties: mod_version=1.0.4, mod_id=ars_polymorphia, licença GNU LGPL 3.0, MC 1.21.1, NeoForge 21.1.228 ([21.1.228,)), Ars Nouveau 5.13.4.1434 ([5.13.4,)), Polymorph 5995380 / range [1.0.7,).
- META-INF/neoforge.mods.toml (jar/source template): deps required
neoforge [21.1.228,), minecraft [1.21,1.21.1), ars_nouveau [5.13.4,) (AFTER, BOTH), polymorph [1.0.7,) (AFTER, SERVER). Mixin config ars_polymorphia.mixins.json.
- Observação de host físico: pack expõe ars_nouveau-1.21.1-5.14.0.jar e polymorph-neoforge-1.2.0+1.21.1.jar (modId polymorph) e também polymorph_plus-neoforge-1.5.1-1.21.1.jar (polymorph_plus). A dependência declarada é polymorph; a presença de polymorph_plus é coexistência observada, não prova de alias de modId/API. Apesar de versões de deps/modloader observadas no host, o range Minecraft declarado `[1.21,1.21.1)` exclui 1.21.1; portanto compatibilidade Minecraft/runtime NÃO presumida.

## Superfície provider-owned (inventário fechado)

Sem registries/provider-owned objects de magia: nenhum spell/glyph/ritual/escola/recurso de mana/entidade/bloco/item/data asset de gameplay. Superfície direta exata:

- 1 classe de entrypoint: ArsPolymorphia (@Mod("ars_polymorphia"), dist = Dist.DEDICATED_SERVER).
- 1 classe de networking: APNetworking (registrar versão 1, play-to-server `PacketResetCraftingResult`).
- 1 payload serverbound: ars_polymorphia:reset_crafting_result (unit codec/stream, sem stack/recipe id arbitrário do cliente).
- 1 handler: `PacketResetCraftingResult#handle` (server-side).
- 4 mixins/accessors (3 common + 1 client),
required=true, Java 21:
  - CraftingLecternTileAccessor (invoker invokeOnCraftingMatrixChanged(UUID))
  - CraftingLecternTileMixin (@Inject HEAD em onCraftingMatrixChanged(UUID), cancellable)
  - CraftingTerminalMenuAccessor (accessors getCraftingResultSlot(), getTe())
  - CraftingTerminalScreenMixin (client, @Inject init/RETURN; hooks de seleção)
- 6 texturas GUI (botão/seletor/highlight) — assets visuais, sem mecânica própria.

Diferença 1.0.4 vs 1.0.3 (source/bytecode): 1.0.4 remove StorageTerminalMenuAccessor (presente em 1.0.3) e adiciona serverSideOnly na dep polymorph + OnDatapackSyncEvent de teste (guardado por FMLEnvironment.production == false). O footprint de resolver de crafting e payload permanece semanticamente equivalente (adapter de seleção de receita).

## Disposição semântica

- provider-owned semantic magic identities: **0**
- ações mágicas/combate/perk-relevantes próprias independentes: **0** (adapter de resolução de conflito de receita no terminal de crafting do Ars Nouveau)
- strict semantic delta: **+0**
- universo fechado: ZERO_SEMANTIC_CRAFTING_CONFLICT_BRIDGE (nenhum objeto independente elegível para ficha Nível 2 de magia/perk; superfície é bridge técnico).

Ars Nouveau possui o terminal/crafting substrate. Polymorph possui o estado de seleção de receitas conflitantes. Ars Polymorphia apenas adapta resolução/seleção player-scoped; não cria identidade de spell, domínio, mana, Corruption, Strain, Arcane Danger, nem segundo resolver autoritativo.

## Contrato técnico de interoperabilidade (nível 2 do bridge)

- **Ativação:** mixin server-side em CraftingLecternTile.onCraftingMatrixChanged(UUID) (HEAD, cancellable) quando recipe manager é RecipeManager; client GUI hooks em CraftingTerminalScreen.init e seleção de widget.
- **Entrada:** UUID do player + crafting matrix do CraftingLecternTile (Ars) + estado de seleção Polymorph do player.
- **Comportamento:** enumera RecipeHolder<CraftingRecipe> válidos para o container; filtra resultados vazios; preserva seleção existente se ainda válida; sincroniza SPacketRecipesList/SPacketPlayerRecipeSync (Polymorph) ao player; seleciona currentRecipe (primeiro ou selecionado) e invoca refresh Ars. No reset serverbound: re-resolve receita válida via Polymorph contra matriz atual, seleciona no PlayerRecipeData, invoca invokeOnCraftingMatrixChanged, faz broadcast de mudanças.
- **Autoridade:** resolução server-side por recipe manager + Polymorph API; payload do cliente não carrega output/recipe arbitrário. Sem trust no cliente para efeito final.
- **Condições/bordas:** no-op quando sem player/contexto/menu Ars; no-op quando currentRecipe == null; no-op em resolução de reset vazia; guard level.isClientSide/!isClientSide conforme lado.
- **Risco de integração:** mixins
required=true em alvos Ars Nouveau internos (CraftingLecternTile, CraftingTerminalMenu, CraftingTerminalScreen) => drift de ABI/mixin é risco real; ranges permissivos não provam compatibilidade runtime. serverSideOnly em dep polymorph na metadata 1.0.4 conflita conceitualmente com mixin client declarado (mas mixin config é carregada normalmente) — classificar como risco de metadata/runtime, não como prova de falha.
- **NO_MUTATION / fail-closed:** Black Arcana não deve criar segundo resolver, não deve espelhar estado Polymorph, não deve tratar GUI/packet como autoridade de settlement, não deve converter bridge em provider de domínio mágico.

## QA/runtime

- Runtime QA físico: **NOT_TESTED / FAIL-CLOSED** (sem boot dedicado/cliente, sem teste multiplayer, sem teste de conflito real de receita, sem reload/reconnect).
- Hooks mutadores de gameplay Black Arcana: **N/A (NO_MUTATION catalog only)**.
- Compatibilidade Minecraft declarada por metadata vs host físico: **NÃO satisfeita/não presumida** porque `minecraft [1.21,1.21.1)` exclui 1.21.1 (host 1.21.1). Demais deps/modloader observados não comprovam compatibilidade runtime real.

## Evidências

- [EXACT-1.0.4-PHYSICAL-ARTIFACT-AUDIT.md](EXACT-1.0.4-PHYSICAL-ARTIFACT-AUDIT.md)
- [CRAFTING-RESOLUTION.md](CRAFTING-RESOLUTION.md)
- [MIXIN-NETWORK-BOUNDARIES.md](MIXIN-NETWORK-BOUNDARIES.md)
- [../../meta/PHASE2BM-ARS-POLYMORPHIA-CHECKPOINT.md](../../meta/PHASE2BM-ARS-POLYMORPHIA-CHECKPOINT.md) (histórico 1.0.3)
- [../../meta/PROVENANCE-DELTA-PHASE2BM-ARS-POLYMORPHIA.md](../../meta/PROVENANCE-DELTA-PHASE2BM-ARS-POLYMORPHIA.md) (histórico 1.0.3)
