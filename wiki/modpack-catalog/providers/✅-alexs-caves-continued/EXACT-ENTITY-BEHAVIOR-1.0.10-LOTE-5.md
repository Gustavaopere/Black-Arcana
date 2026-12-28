# EVIDÊNCIA DE COMPORTAMENTO DE ENTIDADES - 1.0.10 (LOTE 5)

**Artefato:** lexscaves-1.0.10-neoforge+1.21.1.jar (SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c).
**Método:** análise estática SHA-exact por javap -private -verbose -classpath + probe. Sem mutação.

## Entidades (LOTE 5)
- lexscaves:hullbreaker (HullbreakerEntity)
- lexscaves:lanternfish (LanternfishEntity)
- lexscaves:licowitch (LicowitchEntity)
- lexscaves:luxtructosaurus (LuxtructosaurusEntity)
- lexscaves:magnetron (MagnetronEntity)
- lexscaves:mine_guardian (MineGuardianEntity)
- lexscaves:notor (NotorEntity)
- lexscaves:nucleeper (NucleeperEntity)

## Trace (SHA-256)
- 	race-batch4.txt: 812f21616f5d06aa90929b8e240b01ea48b93a48f30ae395f0b45981d4a1975f

## Prova (resumo)
- hullbreaker: predador abissal grande (submarino/lantern/interest), land/charge/bite.
- lanternfish: peixe escolar abissal.
- licowitch: bruxa candy (spells, conversão/torre), interage com gingerbread.
- luxtructosaurus: boss primordial (stomp/jump/fire/roar), high stats.
- magnetron: montagem magnética multipart (galena/heart of iron refs).
- mine_guardian: guardian de mina (anchor/scan/explode behavior).
- notor: scanner voador holográfico (magnetic caves).
- nucleeper: creeper irradiado (explode/irradiate/charged).

## Limites
- mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; NO_MUTATION.