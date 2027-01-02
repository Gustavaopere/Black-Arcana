# Ars Polymorphia - fronteiras de mixin e rede (1.0.4)

Status: EXACT 1.0.4 PHYSICAL/SOURCE-PINNED / RUNTIME COMPATIBILITY FAIL-CLOSED

Fonte exata: Vonr/Ars-Polymorphia@97c0838b5a89645cc60217e8e15e85dfefc75a2c. Artefato físico: ars_polymorphia-1.0.4.jar SHA1 a846a4945c0a0b4cecf171f7d1b352d8a69f43c5.

## Mixins (ars_polymorphia.mixins.json)

-
`required: true`, minVersion 0.8, Java 21, refmap declarado `ars_polymorphia.refmap.json` (arquivo refmap NÃO presente no JAR; ver jar tf).
- Common (3): CraftingLecternTileAccessor, CraftingLecternTileMixin, CraftingTerminalMenuAccessor.
- Client (1): CraftingTerminalScreenMixin.

Alvos diretos (Ars Nouveau internals): CraftingLecternTile.onCraftingMatrixChanged(UUID), CraftingTerminalMenu (slots/tile), CraftingTerminalScreen (init/seleção). Isso torna drift de ABI/mixin material mesmo com ranges declarados compatíveis.

## Rede provider-owned

- Registrar: APNetworking, PROTOCOL_VERSION = "1".
- Payload único: ars_polymorphia:reset_crafting_result (play C2S, StreamCodec.unit / EMPTY_CODEC).
- Handler: server-side only; resolve player real; valida contexto CraftingTerminalMenu; re-resolve via Polymorph API; sem payload de stack/recipe id arbitrário.

Payloads de sync de lista/seleção observados no fluxo (SPacketRecipesList, SPacketPlayerRecipeSync) são de Polymorph, não IDs provider-owned de Ars Polymorphia.

## Fronteiras de autoridade

- Autoridade de matriz/resultado: Ars Nouveau + RecipeManager server-side.
- Autoridade de seleção de conflito: Polymorph (PlayerRecipeData / recipe manager).
- Papel do mod: adaptador; sem estado persistente próprio além de chamadas de seleção Polymorph.

## Riscos / fail-closed

-
`required=true`: qualquer incompatibilidade de mixin quebra carregamento.
- Dep polymorph marcada serverSideOnly=true no neoforge.mods.toml 1.0.4, mas há mixin client e fluxo client de widget; risco de metadata/expectativa de sidedness (não comprovado como falha no host atual).
- Host físico tem polymorph (1.2.0) e polymorph_plus (1.5.1); dep declara polymorph modId — satisfazível pelo polymorph presente; coexistência não auditada em runtime.
- Ars host físico 5.14.0 >= 5.13.4 requerido: compatível por range, mas mixin targets não revalidados por QA física.
- QA física/runtime: NOT_TESTED.
