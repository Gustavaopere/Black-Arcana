# EVIDÊNCIA DE COMPORTAMENTO DE ENTIDADES - 1.0.10 (LOTE 6)

**Artefato:** lexscaves-1.0.10-neoforge+1.21.1.jar (SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c).
**Método:** análise estática SHA-exact por javap -private -verbose -classpath + probe. Sem mutação.

## Entidades (LOTE 6)
- lexscaves:radgill (RadgillEntity)
- lexscaves:raycat (RaycatEntity)
- lexscaves:relicheirus (RelicheirusEntity)
- lexscaves:sea_pig (SeaPigEntity)
- lexscaves:subterranodon (SubterranodonEntity)
- lexscaves:sweetish_fish (SweetishFishEntity)
- lexscaves:teletor (TeletorEntity)

## Trace (SHA-256)
- 	race-batch5.txt: 117dedd47db2d5a7a880ac793c36e54c64d5946e15c3db3030be60b58c63e3c6

## Prova (resumo)
- radgill: peixe tóxico (schooling, rad resistance tags).
- raycat: gato absorvedor de radiação (tame/interact radgill, irradiated).
- relicheirus: dino herbívoro (peck/push/tree).
- sea_pig: animal abissal passivo (digest/mucus refs).
- subterranodon: dino voador montável.
- sweetish_fish: peixe candy de cardume.
- teletor: flutuante magnético (controla itens/armas de ferro).

## Limites
- mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; NO_MUTATION.