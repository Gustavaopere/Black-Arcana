# EVIDÊNCIA DE COMPORTAMENTO DE ENTIDADES - 1.0.10 (LOTE 4)

**Artefato:** lexscaves-1.0.10-neoforge+1.21.1.jar (SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c).
**Método:** análise estática SHA-exact por javap -private -verbose -classpath + probe docs/qa/alexscaves_1010_entity_probe.py. Sem mutação.

## Entidades (LOTE 4)
- lexscaves:gingerbread_man (GingerbreadManEntity)
- lexscaves:gloomoth (GloomothEntity)
- lexscaves:gossamer_worm (GossamerWormEntity)
- lexscaves:grottoceratops (GrottoceratopsEntity)
- lexscaves:gum_worm (GumWormEntity/GumWormSegmentEntity)
- lexscaves:gumbeeper (GumbeeperEntity)
- lexscaves:gummy_bear (GummyBearEntity)

## Trace (SHA-256)
- 	race-batch3.txt: 8065f69e8d34a64ceae3429711587b32861aaf6b39e51bd1c604f9515d117e14

## Prova (resumo)
- gingerbread_man: roubo/assento/dança/possessão licowitch/oven spawn; loot condicional.
- gloomoth: voador IDefendsBlocks, come GLOOMOTH_EATS, fromAlembic.
- gossamer_worm: bucketable aquático (GOSSAMER_WORM_BUCKET).
- grottoceratops: DinosaurEntity herbívoro (BlockFoodGoal), ataques/knockback.
- gum_worm: minhoca segmentada candy_cavity, multipart.
- gumbeeper: explosivo candy perseguidor.
- gummy_bear: urso gomoso tameable por doces.

## Limites
- mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; NO_MUTATION.