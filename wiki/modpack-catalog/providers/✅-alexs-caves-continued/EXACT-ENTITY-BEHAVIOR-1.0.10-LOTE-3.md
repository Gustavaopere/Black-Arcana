# EVIDÊNCIA DE COMPORTAMENTO DE ENTIDADES - 1.0.10 (LOTE 3)

**Artefato:** lexscaves-1.0.10-neoforge+1.21.1.jar (SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c).
**Método:** análise estática SHA-exact por javap -private -verbose -classpath + probe docs/qa/alexscaves_1010_entity_probe.py. Sem mutação.

## Entidades (LOTE 3)
- lexscaves:deep_one_knight (DeepOneKnightEntity)
- lexscaves:deep_one_mage (DeepOneMageEntity)
- lexscaves:ferrouslime (FerrouslimeEntity)
- lexscaves:forsaken (ForsakenEntity)
- lexscaves:gammaroach (GammaroachEntity)

## Trace (SHA-256)
- 	race-batch2.txt: 43d8cbe7e45db32d9b2b4ba38f077fde59fce6e7465edd64db085efb6566ff91

## Prova (resumo)
- deep_one_knight: DeepOne com Ortholance/ThrownTrident, melee/bite/scratch, troca barter; loot deep_one_knight.
- deep_one_mage: DeepOne caster (WaterBolt/Wave/UC), animações spell, barter; loot deep_one_mage.
- ferrouslime: slime magnético (merge/split headCount), alvo/ataque, sem gravidade; loot errouslime.
- forsaken: boss underzealot (sonar/leap/grab/possess sonic), darkness/shake; loot orsaken.
- gammaroach: roach irradiado (spray IRRADIATED, pickup/feed spelunkie), loot gammaroach.

## Limites
- mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; NO_MUTATION.