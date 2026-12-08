# Banana Slug Slime

**Estado:** ⚠️ PARTIAL — identidade e superfície funcional exatas; contrato N2 ainda não certificado.

## Identidade, comportamento e escopo

Registro bloco/item `alexsmobs:banana_slug_slime_block`, AMBlockRegistry.<clinit>()V @367–378 registerBlockAndItem. Receita 3×3 banana_slug_slime → 1 bloco; shapeless 1 bloco → 9 slime. BlockBananaSlugSlime extends HalfTransparentBlock. Declara entityInside(BlockState,Level,BlockPos,Entity)V, getCollisionShape, isSlimeBlock, isStickyBlock, canStickTo, onPlace, neighborChanged, tryAbsorbWater(Level,BlockPos)V, removeWaterBreadthFirstSearch(Level,BlockPos)Z e campos MAXIMUM_BLOCKS_DRAINED/MAX_FLUID_SPREAD. Dossiê relata drenagem de água e Crystallized Mucus; isso não demonstra parâmetros do runtime. Relevante como mecanismo ambiental/mobilidade e mudança de mundo independente, não magia/cast. Faltam valores dos limites, efeitos de colisão, seleção BFS, custos, condições de água/blocos e persistência. Não inferir quantidade ou resultado final de drenagem; fronteiras candidatas entityInside/tryAbsorbWater/removeWaterBreadthFirstSearch.

## Evidência e próxima validação

Artefato histórico exato [CI 36949047824](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824), HEAD `59cb7ffaba397a84f64d047be4b51096e5a392e7`, artifact 11202548934, ZIP SHA-256 `e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d` recalculado; `javap-all-item-bytecode.txt` SHA-256 `16261dfe7463a42a9c3d98cdecbca16fb3129cf46db8b3198e006c760f500a07`, `javap-all-block-signatures.txt` SHA-256 `fbcb13e86a4efb7829c2909f413acc5fa288e6574994493e993968b663453330`, `javap-semantic-seams.txt` SHA-256 `d823c5f5820255f63afd81478f89a403b2016e7945a06de32d4d6ea868e18609`, `recipes-json.txt` SHA-256 `311985e03f41e5d5c2b3a01629f2d09c25e32f88c9e245b54b420bca355a64e3`, todos recalculados. Publisher 2.1.13, Minecraft 1.21.1 NeoForge, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Proveniência: [auditoria exata](../EXACT-2.1.13-ARTIFACT-AUDIT.md); não inferir igualdade física atual.

Apenas o recorte acima está comprovado; não se presume parâmetros ausentes, efeito efetivamente aceito, hook mutador, QA físico ou universo fechado. Provider mantém autoridade. `NO_MUTATION`, `NOT_VERIFIED`, `NOT_TESTED`.
