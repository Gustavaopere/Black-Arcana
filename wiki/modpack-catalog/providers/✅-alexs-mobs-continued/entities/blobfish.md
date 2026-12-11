# Blobfish

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Registry `alexsmobs:blobfish` em AMEntityRegistry.<clinit> @491–502, bootstrap222, Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`; classe SHA-256 `1d1de79f7bdbc9478785dc18e6c358ca6caf67f56d559c1b496a804e010a36d1`. Não transportar 2.3.0.

## Contrato causal observado e lacunas

Raiz de sobrevivência e transformação por item: `mobInteract` Code `91a52edada9a23d3d55833e6b0a6591aa5bcf413bd71ca13ca8d5c5273b21a8d` @0–34 exige SLIME_BALL, vivo e !isSlimed, seta Slimed=true; @35–222 partículas (limiar 6+nextInt(3) recalculado no laço); @225–240 shrink1 sem gate creative explícito e sidedSuccess. Outros casos delegam Bucketable.bucketMobPickup e WaterAnimal.mobInteract. `handleAirSupply(I)V` Code `192696ce8d632960a9617ddbc589df9bc1a2dca905e8bc5523ec1ed2515ba40a`: vivo, !inWaterOrBubble e !isSlimed → setAirSupply(input-1); se chega exatamente -20, reseta0 e solicita hurt(drown, nextInt(2)==0 ?1f:0f), bool ignorado. Caso contrário setAirSupply(2000). Slimed altera diretamente o gate respiratório, não mera cosmética. `tick` Code `fc5a53c4c9cf10ce91fcf50c8cc833daec72dbeef94af9f98d637396ea3b88c8` contém atualização de squish/rotação; não inferir buff de movimento pelo nome. Restam atributos, estados SynchedEntityData/NBT/bucket, relação de depressurização/escala, travel e origem do parâmetro de ar host.

## Evidência e integração

CI [48680423449](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48680423449) SUCCESS, HEAD `11dce62daffdcdb210a1906dcee08f57b0ecacd6`, [artifact 16471829135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48680423449/artifacts/16471829135), ZIP SHA-256 `902199bc41f758d148fda6eee137dfc68565cb6f65db63d5fabb84654a8b8eb4`, JSON SHA-256 `fcbd1ba70b7b758633398515c22613d773b73c19a6bc1c23435cd6edbf291dd9`, grupo remaining_pickup_and_disposition. Ambos hashes recalculados e fingerprint 2.1.13 conferido. Reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD indicado. Host artifact 16472351598, ZIP `ac0326c3b66a22abffc22dd6d0859ac0287c6d3c46a01798a2c3e0691657e157`, JSON `b2908f63eef7b84c586f2d9c32212cbbd3db4722592ebbdcd8775154a9a08625` idêntico ao JSON host anterior.

PARTIAL; NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Provider/host controlam os efeitos e settlement; não reexecutar consumo, criação ou dano. Sem certificado novo nesta ficha. Universo integral aberto.
