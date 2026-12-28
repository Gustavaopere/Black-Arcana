# EVIDÊNCIA DE COMPORTAMENTO DE ENTIDADES - 1.0.10 (LOTE 7)

**Artefato:** lexscaves-1.0.10-neoforge+1.21.1.jar (SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c).
**Método:** análise estática SHA-exact por javap -private -verbose -classpath + probe. Sem mutação.

## Entidades (LOTE 7)
- lexscaves:tremorsaurus (TremorsaurusEntity)
- lexscaves:tremorzilla (TremorzillaEntity)
- lexscaves:trilocaris (TrilocarisEntity)
- lexscaves:tripodfish (TripodfishEntity)
- lexscaves:underzealot (UnderzealotEntity)
- lexscaves:vallumraptor (VallumraptorEntity)
- lexscaves:vesper (VesperEntity)
- lexscaves:watcher (WatcherEntity)

## Trace (SHA-256)
- 	race-batch6.txt: ce46d5fb24591ee7b126e996628c9fa2fcf7fefa94daa7c67cb236777b76e13f

## Prova (resumo)
- tremorsaurus: predador primordial (roar/stun, bite/shake).
- tremorzilla: kaiju (beam/breath, swim, destructible), ovo refs.
- trilocaris: arthropod aquático bucketable.
- tripodfish: peixe abissal de fundo.
- underzealot: cultista forlorn (sacrifice/mole/ritual refs).
- vallumraptor: raptor de bando (pack/steal/chest/tame nuggets).
- vesper: morcego voador forlorn.
- watcher: controlador/possessor (possession/ray/underzealot).

## Limites
- mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; NO_MUTATION.