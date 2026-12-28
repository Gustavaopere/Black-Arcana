# EVIDÊNCIA DE COMPORTAMENTO DE ENTIDADES - 1.0.10 (LOTE 2)

**Artefato:** lexscaves-1.0.10-neoforge+1.21.1.jar (SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c).
**Método:** análise estática SHA-exact por javap -private -verbose -classpath + probe docs/qa/alexscaves_1010_entity_probe.py (digest/trace). Sem mutação de JAR/modpack.

## Entidades (LOTE 2)
- lexscaves:atlatitan (AtlatitanEntity)
- lexscaves:candicorn (CandicornEntity)
- lexscaves:caramel_cube (CaramelCubeEntity)
- lexscaves:corrodent (CorrodentEntity)
- lexscaves:deep_one (DeepOneEntity)

## Traces (SHA-256)
- 	race-atlatitan.txt: 8cf675b990a9b896376bf7a33c32727c9fffe6d026a964980c1c8f64a76d61b6
- 	race-batch1.txt: 7ae88785a6dde29e4f871f7448e370b8b3144e1178ffff195e8b49b0abfcfb16

## Prova (resumo)
- atlatitan: DinosaurEntity grande (neck/head multipart), LUXTRUCTOSAURUS_PREDICT, STOMP/CHEST/TAIL_ATTACK; atributos 400/0.2/8/2/8; loot tlatitan.
- candicorn: Animal candy montável/carregável (Caramel/charge), animações ATTACK/CHARGE; loot candicorn.
- caramel_cube: Slime-like candy, split/merge por tamanho, loot caramel_cube.
- corrodent: Monster roedor tunneler (burrow/chew), luz/afraid checks, loot corrodent.
- deep_one: DeepOneBaseEntity (barter/reputation/summon por concha), ações TRADE/THROW/ATTACK; loot deep_one.

## Limites
- mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; NO_MUTATION.
- Contrato estático Nível 2: concluído para as 5 fichas correspondentes.