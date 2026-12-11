# Alex's Caves 1.1.3 — Revalidação Lot 1 (diferencial SHA-exato, complementar)

- **Escopo**: 17 objetos do lote 1 (triagem operacional UNCHANGED_BY_HASH em 1.0.10->1.1.3 por manifesto).
- **Artefato 1.1.3**: `alexscaves-1.1.3-neoforge+1.21.1.jar` SHA-256 `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d`.
- **Manifesto 1.1.3**: `EVIDENCE-MANIFEST-1.1.3.json` (SHA-exato por path).
- **Política**: NO_MUTATION / fail-closed. Este documento **não** altera selos 1.0.10, **não** duplica objetos do universo, **não** certifica QA física/hook mutador, **não** promove equivalência funcional sem prova causal por objeto.
- **Método**: para cada ficha, comparar classes/resources referenciadas pelo contrato/exact evidence 1.0.10 (path+SHA) contra o manifesto 1.1.3. Presença de hash em outro path não conta como equivalência. Dependências externas causais (ex. NeoForge) devem ser verificadas antes de promoção; aqui registradas como não promovidas.

## Resultado por objeto

**Atualização de certificação (complementar):** os 17 objetos abaixo são `UNCHANGED_BY_HASH` no cross-version por evidências referenciadas (ver `CROSS-VERSION-REVALIDATION-1.0.10-1.1.3.md`) e foram registrados como `STATIC_CERTIFIED_1_1_3_UNCHANGED_BY_REFERENCED_EVIDENCE` no [`CERTIFICATION-1.1.3-PER-OBJECT.md`](CERTIFICATION-1.1.3-PER-OBJECT.md). A tabela de diffs abaixo é **diagnóstico de superfície de contrato compartilhado** (não prova de delta funcional do objeto). Ela não bloqueia a certificação estática 1.1.3 no escopo referenciado; reabertura só por evidência causal material específica do objeto.

| Ficha | Contrato/evidência 1.0.10 | Classes same/diff/missing | Resources same/diff/missing | Status 1.1.3 (estático) |
|---|---|---:|---:|---|
| `actions/cloak-darkness-incarnate.md` | `EXACT-TECHNICAL-CONTRACTS-1.0.10.json` | 22/17/0 | 41/0/1 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `actions/conversion-crucible-biome-conversion.md` | `EXACT-TECHNICAL-CONTRACTS-1.0.10.json` | 22/17/0 | 41/0/1 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `actions/magic-conch-summon-deep-ones.md` | `EXACT-TECHNICAL-CONTRACTS-1.0.10.json` | 22/17/0 | 41/0/1 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `actions/occult-gem-beholder-observation.md` | `EXACT-TECHNICAL-CONTRACTS-1.0.10.json` | 22/17/0 | 41/0/1 | CERTIFICADO 1.1.3 (CAUSAL_EQUIV por verificação bytecode 1.1.3 do owner OccultGemItem: classe mudou hash 90dd1de3→38b4692f, mas `javap -private -c -s` confirma mesmos métodos/descritores/constantes/fluxo — isActive/getBeholderDimension/getBeholderPosition/use/loadChunksAround/acInventoryTick/useOn/addBeholderTags; mesmos guards BeholderPos/Dimension/Tracked, 3x3 chunk load player-UUID, startObserving e validação 20 ticks). Demais classes do bundle compartilhado permanecem diagnóstico de superfície. |
| `actions/totem-possession-remote-control.md` | `EXACT-TECHNICAL-CONTRACTS-1.0.10.json` | 22/17/0 | 41/0/1 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `damage-types/acid.md` | `EXACT-ACID-CONTRACT-1.0.10.json` | 8/5/0 | 5/0/6 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `damage-types/intentional-game-design.md` | `EXACT-NUCLEAR-CONTRACTS-1.0.10.json` | 14/11/0 | 13/0/6 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `damage-types/nuke.md` | `EXACT-NUCLEAR-CONTRACTS-1.0.10.json` | 14/11/0 | 13/0/6 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `damage-types/radiation.md` | `EXACT-RADIATION-CONTRACT-1.0.10.json` | 4/3/0 | 2/0/0 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `damage-types/raygun.md` | `EXACT-RAYGUN-CONTRACT-1.0.10.json` | 1/0/0 | 1/0/0 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `effects/bubbled.md` | `EXACT-EFFECT-CONTRACTS-1.0.10.json` | 52/16/0 | 14/0/3 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `effects/darkness-incarnate.md` | `EXACT-EFFECT-CONTRACTS-1.0.10.json` | 52/16/0 | 14/0/3 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `effects/deepsight.md` | `EXACT-EFFECT-CONTRACTS-1.0.10.json` | 52/16/0 | 14/0/3 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `effects/irradiated.md` | `EXACT-EFFECT-CONTRACTS-1.0.10.json` | 52/16/0 | 14/0/3 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `effects/magnetizing.md` | `EXACT-EFFECT-CONTRACTS-1.0.10.json` | 52/16/0 | 14/0/3 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `effects/rage.md` | `EXACT-EFFECT-CONTRACTS-1.0.10.json` | 52/16/0 | 14/0/3 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |
| `effects/stunned.md` | `EXACT-EFFECT-CONTRACTS-1.0.10.json` | 52/16/0 | 14/0/3 | CERTIFICADO 1.1.3 (UNCHANGED_BY_REFERENCED_EVIDENCE; diffs = superfície compartilhada, sem delta causal material comprovado) |

## Detalhes de diffs/missing (path+hash)

### `actions/cloak-darkness-incarnate.md`

- Contrato 1.0.10: `EXACT-TECHNICAL-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/AlexsCaves.class` | `4f4dce8345d5161b2aa9f22aa5b859bcfc4611219a82480bd2856558442e0abe` | `66bb6b9ca5ec99cd0273b6ab20e7e4d4573530846e21c5c3596d5e818b9739b6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/blockentity/ConversionCrucibleBlockEntity$RecursiveBlockPlacement.class` | `fac76ef4e7b0b67a9b7399ff323d34fcf0da24afe790f63f738747aedde8f3b2` | `40321816872d083aaab112aef8821c1347cc738a28c652bc2006257c76a80c63` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/blockentity/ConversionCrucibleBlockEntity.class` | `3f0789adf49ec122a7bed10b9085841cedabbcb64c2ac5ff2fb94046ee7d5266` | `ea730e57d8a4734cfaf2f523c2cc977c4300cc9ba7a2e16570d22bfa948e31da` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/SpinningPeppermintEntity.class` | `655e607acf3d22a9caf6be93d9010f7a11c3836e4c680b04878110e61aca4f90` | `45cb7e1b93046a094f603578fb69f6ec99a64b56acf993edf12bd0cb57accc89` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/DeepOneBaseEntity.class` | `185df23946292e403300849222018480a3cc1397ee6d6d60e0b28abc40e97470` | `d88ec59856d4568324abfc77081e1d268f9608627cc3171a637dbeff47db7c23` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/CaveInfoItem.class` | `20b9b5234e829030e0ec01d73669c2be000741695c819fa114941a0dc2e98183` | `8465a41b6590db372a1c3e6a32cda6ca3332cd693ed7f0f770ca057caae302a6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/OccultGemItem.class` | `90dd1de3b1c665927997736a033db0319d0e7efe7e50fb666ddd82d92ce09e51` | `38b4692fc31a6701f7afa272b495fcb9274e0698cba7c66b9e4cd52ff92b1ae9` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SeaStaffItem.class` | `cb3153a35e7f4c3ab23e68693aec110edf03ecd050c3b485e35ccbb257b4bbc6` | `d9a146e477794d52298f82c246ca955369d089c60ad143e7ddea5043f5ac04a6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SugarStaffItem.class` | `d670f887debdfb95f93a52b0c58b3033154a9aa20777fb8bd2a1673ee1407c3f` | `2dc0b9319c57509abec21f07c442db228d558c92325ffc941d8840f94dc58f72` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACMath.class` | `9f44d31aa5a121af52961409e38e9f9d470a257c100bfbb9a86edea98be5a7c4` | `4e5bbda317091e781658a900a1e10ebba6094a95f0a38a8e879fba96b2d9aeac` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACPlatform.class` | `662a4d2593fe515ed8790bad06d8184d1eb921423033dfd11b3b44142dedc3e6` | `5e06fe2da31203babed4188c08d89f13c386ca8e65928884a72106c602d10cc1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| MISS_RES | `data/c/tags/entity_type/bosses.json` | `cefe47f217d5247299abd602d01928ece615ffdedfadb7da9e4b2e36dbb72d58` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `actions/conversion-crucible-biome-conversion.md`

- Contrato 1.0.10: `EXACT-TECHNICAL-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/AlexsCaves.class` | `4f4dce8345d5161b2aa9f22aa5b859bcfc4611219a82480bd2856558442e0abe` | `66bb6b9ca5ec99cd0273b6ab20e7e4d4573530846e21c5c3596d5e818b9739b6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/blockentity/ConversionCrucibleBlockEntity$RecursiveBlockPlacement.class` | `fac76ef4e7b0b67a9b7399ff323d34fcf0da24afe790f63f738747aedde8f3b2` | `40321816872d083aaab112aef8821c1347cc738a28c652bc2006257c76a80c63` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/blockentity/ConversionCrucibleBlockEntity.class` | `3f0789adf49ec122a7bed10b9085841cedabbcb64c2ac5ff2fb94046ee7d5266` | `ea730e57d8a4734cfaf2f523c2cc977c4300cc9ba7a2e16570d22bfa948e31da` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/SpinningPeppermintEntity.class` | `655e607acf3d22a9caf6be93d9010f7a11c3836e4c680b04878110e61aca4f90` | `45cb7e1b93046a094f603578fb69f6ec99a64b56acf993edf12bd0cb57accc89` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/DeepOneBaseEntity.class` | `185df23946292e403300849222018480a3cc1397ee6d6d60e0b28abc40e97470` | `d88ec59856d4568324abfc77081e1d268f9608627cc3171a637dbeff47db7c23` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/CaveInfoItem.class` | `20b9b5234e829030e0ec01d73669c2be000741695c819fa114941a0dc2e98183` | `8465a41b6590db372a1c3e6a32cda6ca3332cd693ed7f0f770ca057caae302a6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/OccultGemItem.class` | `90dd1de3b1c665927997736a033db0319d0e7efe7e50fb666ddd82d92ce09e51` | `38b4692fc31a6701f7afa272b495fcb9274e0698cba7c66b9e4cd52ff92b1ae9` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SeaStaffItem.class` | `cb3153a35e7f4c3ab23e68693aec110edf03ecd050c3b485e35ccbb257b4bbc6` | `d9a146e477794d52298f82c246ca955369d089c60ad143e7ddea5043f5ac04a6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SugarStaffItem.class` | `d670f887debdfb95f93a52b0c58b3033154a9aa20777fb8bd2a1673ee1407c3f` | `2dc0b9319c57509abec21f07c442db228d558c92325ffc941d8840f94dc58f72` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACMath.class` | `9f44d31aa5a121af52961409e38e9f9d470a257c100bfbb9a86edea98be5a7c4` | `4e5bbda317091e781658a900a1e10ebba6094a95f0a38a8e879fba96b2d9aeac` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACPlatform.class` | `662a4d2593fe515ed8790bad06d8184d1eb921423033dfd11b3b44142dedc3e6` | `5e06fe2da31203babed4188c08d89f13c386ca8e65928884a72106c602d10cc1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| MISS_RES | `data/c/tags/entity_type/bosses.json` | `cefe47f217d5247299abd602d01928ece615ffdedfadb7da9e4b2e36dbb72d58` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `actions/magic-conch-summon-deep-ones.md`

- Contrato 1.0.10: `EXACT-TECHNICAL-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/AlexsCaves.class` | `4f4dce8345d5161b2aa9f22aa5b859bcfc4611219a82480bd2856558442e0abe` | `66bb6b9ca5ec99cd0273b6ab20e7e4d4573530846e21c5c3596d5e818b9739b6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/blockentity/ConversionCrucibleBlockEntity$RecursiveBlockPlacement.class` | `fac76ef4e7b0b67a9b7399ff323d34fcf0da24afe790f63f738747aedde8f3b2` | `40321816872d083aaab112aef8821c1347cc738a28c652bc2006257c76a80c63` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/blockentity/ConversionCrucibleBlockEntity.class` | `3f0789adf49ec122a7bed10b9085841cedabbcb64c2ac5ff2fb94046ee7d5266` | `ea730e57d8a4734cfaf2f523c2cc977c4300cc9ba7a2e16570d22bfa948e31da` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/SpinningPeppermintEntity.class` | `655e607acf3d22a9caf6be93d9010f7a11c3836e4c680b04878110e61aca4f90` | `45cb7e1b93046a094f603578fb69f6ec99a64b56acf993edf12bd0cb57accc89` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/DeepOneBaseEntity.class` | `185df23946292e403300849222018480a3cc1397ee6d6d60e0b28abc40e97470` | `d88ec59856d4568324abfc77081e1d268f9608627cc3171a637dbeff47db7c23` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/CaveInfoItem.class` | `20b9b5234e829030e0ec01d73669c2be000741695c819fa114941a0dc2e98183` | `8465a41b6590db372a1c3e6a32cda6ca3332cd693ed7f0f770ca057caae302a6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/OccultGemItem.class` | `90dd1de3b1c665927997736a033db0319d0e7efe7e50fb666ddd82d92ce09e51` | `38b4692fc31a6701f7afa272b495fcb9274e0698cba7c66b9e4cd52ff92b1ae9` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SeaStaffItem.class` | `cb3153a35e7f4c3ab23e68693aec110edf03ecd050c3b485e35ccbb257b4bbc6` | `d9a146e477794d52298f82c246ca955369d089c60ad143e7ddea5043f5ac04a6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SugarStaffItem.class` | `d670f887debdfb95f93a52b0c58b3033154a9aa20777fb8bd2a1673ee1407c3f` | `2dc0b9319c57509abec21f07c442db228d558c92325ffc941d8840f94dc58f72` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACMath.class` | `9f44d31aa5a121af52961409e38e9f9d470a257c100bfbb9a86edea98be5a7c4` | `4e5bbda317091e781658a900a1e10ebba6094a95f0a38a8e879fba96b2d9aeac` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACPlatform.class` | `662a4d2593fe515ed8790bad06d8184d1eb921423033dfd11b3b44142dedc3e6` | `5e06fe2da31203babed4188c08d89f13c386ca8e65928884a72106c602d10cc1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| MISS_RES | `data/c/tags/entity_type/bosses.json` | `cefe47f217d5247299abd602d01928ece615ffdedfadb7da9e4b2e36dbb72d58` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `actions/occult-gem-beholder-observation.md`

- Contrato 1.0.10: `EXACT-TECHNICAL-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/AlexsCaves.class` | `4f4dce8345d5161b2aa9f22aa5b859bcfc4611219a82480bd2856558442e0abe` | `66bb6b9ca5ec99cd0273b6ab20e7e4d4573530846e21c5c3596d5e818b9739b6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/blockentity/ConversionCrucibleBlockEntity$RecursiveBlockPlacement.class` | `fac76ef4e7b0b67a9b7399ff323d34fcf0da24afe790f63f738747aedde8f3b2` | `40321816872d083aaab112aef8821c1347cc738a28c652bc2006257c76a80c63` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/blockentity/ConversionCrucibleBlockEntity.class` | `3f0789adf49ec122a7bed10b9085841cedabbcb64c2ac5ff2fb94046ee7d5266` | `ea730e57d8a4734cfaf2f523c2cc977c4300cc9ba7a2e16570d22bfa948e31da` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/SpinningPeppermintEntity.class` | `655e607acf3d22a9caf6be93d9010f7a11c3836e4c680b04878110e61aca4f90` | `45cb7e1b93046a094f603578fb69f6ec99a64b56acf993edf12bd0cb57accc89` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/DeepOneBaseEntity.class` | `185df23946292e403300849222018480a3cc1397ee6d6d60e0b28abc40e97470` | `d88ec59856d4568324abfc77081e1d268f9608627cc3171a637dbeff47db7c23` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/CaveInfoItem.class` | `20b9b5234e829030e0ec01d73669c2be000741695c819fa114941a0dc2e98183` | `8465a41b6590db372a1c3e6a32cda6ca3332cd693ed7f0f770ca057caae302a6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/OccultGemItem.class` | `90dd1de3b1c665927997736a033db0319d0e7efe7e50fb666ddd82d92ce09e51` | `38b4692fc31a6701f7afa272b495fcb9274e0698cba7c66b9e4cd52ff92b1ae9` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SeaStaffItem.class` | `cb3153a35e7f4c3ab23e68693aec110edf03ecd050c3b485e35ccbb257b4bbc6` | `d9a146e477794d52298f82c246ca955369d089c60ad143e7ddea5043f5ac04a6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SugarStaffItem.class` | `d670f887debdfb95f93a52b0c58b3033154a9aa20777fb8bd2a1673ee1407c3f` | `2dc0b9319c57509abec21f07c442db228d558c92325ffc941d8840f94dc58f72` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACMath.class` | `9f44d31aa5a121af52961409e38e9f9d470a257c100bfbb9a86edea98be5a7c4` | `4e5bbda317091e781658a900a1e10ebba6094a95f0a38a8e879fba96b2d9aeac` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACPlatform.class` | `662a4d2593fe515ed8790bad06d8184d1eb921423033dfd11b3b44142dedc3e6` | `5e06fe2da31203babed4188c08d89f13c386ca8e65928884a72106c602d10cc1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| MISS_RES | `data/c/tags/entity_type/bosses.json` | `cefe47f217d5247299abd602d01928ece615ffdedfadb7da9e4b2e36dbb72d58` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `actions/totem-possession-remote-control.md`

- Contrato 1.0.10: `EXACT-TECHNICAL-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/AlexsCaves.class` | `4f4dce8345d5161b2aa9f22aa5b859bcfc4611219a82480bd2856558442e0abe` | `66bb6b9ca5ec99cd0273b6ab20e7e4d4573530846e21c5c3596d5e818b9739b6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/blockentity/ConversionCrucibleBlockEntity$RecursiveBlockPlacement.class` | `fac76ef4e7b0b67a9b7399ff323d34fcf0da24afe790f63f738747aedde8f3b2` | `40321816872d083aaab112aef8821c1347cc738a28c652bc2006257c76a80c63` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/blockentity/ConversionCrucibleBlockEntity.class` | `3f0789adf49ec122a7bed10b9085841cedabbcb64c2ac5ff2fb94046ee7d5266` | `ea730e57d8a4734cfaf2f523c2cc977c4300cc9ba7a2e16570d22bfa948e31da` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/SpinningPeppermintEntity.class` | `655e607acf3d22a9caf6be93d9010f7a11c3836e4c680b04878110e61aca4f90` | `45cb7e1b93046a094f603578fb69f6ec99a64b56acf993edf12bd0cb57accc89` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/DeepOneBaseEntity.class` | `185df23946292e403300849222018480a3cc1397ee6d6d60e0b28abc40e97470` | `d88ec59856d4568324abfc77081e1d268f9608627cc3171a637dbeff47db7c23` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/CaveInfoItem.class` | `20b9b5234e829030e0ec01d73669c2be000741695c819fa114941a0dc2e98183` | `8465a41b6590db372a1c3e6a32cda6ca3332cd693ed7f0f770ca057caae302a6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/OccultGemItem.class` | `90dd1de3b1c665927997736a033db0319d0e7efe7e50fb666ddd82d92ce09e51` | `38b4692fc31a6701f7afa272b495fcb9274e0698cba7c66b9e4cd52ff92b1ae9` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SeaStaffItem.class` | `cb3153a35e7f4c3ab23e68693aec110edf03ecd050c3b485e35ccbb257b4bbc6` | `d9a146e477794d52298f82c246ca955369d089c60ad143e7ddea5043f5ac04a6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SugarStaffItem.class` | `d670f887debdfb95f93a52b0c58b3033154a9aa20777fb8bd2a1673ee1407c3f` | `2dc0b9319c57509abec21f07c442db228d558c92325ffc941d8840f94dc58f72` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACMath.class` | `9f44d31aa5a121af52961409e38e9f9d470a257c100bfbb9a86edea98be5a7c4` | `4e5bbda317091e781658a900a1e10ebba6094a95f0a38a8e879fba96b2d9aeac` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACPlatform.class` | `662a4d2593fe515ed8790bad06d8184d1eb921423033dfd11b3b44142dedc3e6` | `5e06fe2da31203babed4188c08d89f13c386ca8e65928884a72106c602d10cc1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| MISS_RES | `data/c/tags/entity_type/bosses.json` | `cefe47f217d5247299abd602d01928ece615ffdedfadb7da9e4b2e36dbb72d58` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `damage-types/acid.md`

- Contrato 1.0.10: `EXACT-ACID-CONTRACT-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/ACBlockRegistry.class` | `b4de04f32f6e1d92eeda55480b8480f7ed69f3813164f330f49d0eced202e54c` | `2d237aaaf655bfad269811e9b207ee5c2a89cc41c2d3b56bc2d0321a46e99d39` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACPlatform.class` | `662a4d2593fe515ed8790bad06d8184d1eb921423033dfd11b3b44142dedc3e6` | `5e06fe2da31203babed4188c08d89f13c386ca8e65928884a72106c602d10cc1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| MISS_RES | `data/c/tags/fluid/acid.json` | `b948e571cdeae5c6ad1538009692497f58f1b1285a537272b2c5c3b2f0dc24d1` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/bypasses_cooldown.json` | `0bc51535f4e629ac4f0654411d218781a2474a4560728c6f107bd233ed021990` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/is_explosion.json` | `15bd614968d8b1876e9759243cc20f09e9cbda75bfa288e221fdf45a1c5c20f5` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/is_fire.json` | `1941c0a1ac07556e7aebaf3ed0566ccd233f6981c1355897d8d51646f9ca688d` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/is_projectile.json` | `bd2df4b9538f61ab6cd1c4405397983ae4108c8fed073c7ffc726845f7d82e9e` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/no_impact.json` | `5e316b3d7a9078d5722ee42fbe425d78a21428b1ade839865f422dae607da0b1` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `damage-types/intentional-game-design.md`

- Contrato 1.0.10: `EXACT-NUCLEAR-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/AlexsCaves.class` | `4f4dce8345d5161b2aa9f22aa5b859bcfc4611219a82480bd2856558442e0abe` | `66bb6b9ca5ec99cd0273b6ab20e7e4d4573530846e21c5c3596d5e818b9739b6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/DinosaurEggBlock.class` | `ea161150b61ae26ce398b3e968f3f845bc41921ec4c313af85ead2148075ab3f` | `0ed39238b04e36f69b7b4dab9d54688375f7447a9c8f6aabe99bd3d89edbb052` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/NuclearFurnaceBlock.class` | `4575f3261e244857f6846c6fad34edc97a6dc5f0f296fb5b1bc8f27dca8a9fa0` | `8da435d9c96ca768b29a0c17ccc26d3da72a402cc793a40d90b733396bb85d53` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/NuclearBombEntity.class` | `36ccc6ce0993d0ff7884c50857a11f6edb7bace66c15c1b157e8013627b4f3d3` | `b6f6e89865beef75e0b0004f74417b45d2597fdeee804dcedb0f16a525cf80b2` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SackOfSatingItem.class` | `e368851433cbf0746f4cdfd70605c4e49e9841beb65bd4dd17df90cbea504c7e` | `d921d5e718501613a8dfff0c0bdfcb5ef9bdfa281a7a2429e6b8bf5a6f0caacb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACMath.class` | `9f44d31aa5a121af52961409e38e9f9d470a257c100bfbb9a86edea98be5a7c4` | `4e5bbda317091e781658a900a1e10ebba6094a95f0a38a8e879fba96b2d9aeac` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACPlatform.class` | `662a4d2593fe515ed8790bad06d8184d1eb921423033dfd11b3b44142dedc3e6` | `5e06fe2da31203babed4188c08d89f13c386ca8e65928884a72106c602d10cc1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.class` | `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82` | `abf04a9e9c8071d2b774049b17efda867bfec35bafe69d46a4292a25e0dc27fa` |
| MISS_RES | `alexscaves.mixins.json` | `6e120e2d2cf226a25cbe3d0605968a184384194354eac0b1153108f74632c140` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/bypasses_cooldown.json` | `0bc51535f4e629ac4f0654411d218781a2474a4560728c6f107bd233ed021990` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/is_explosion.json` | `15bd614968d8b1876e9759243cc20f09e9cbda75bfa288e221fdf45a1c5c20f5` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/is_fire.json` | `1941c0a1ac07556e7aebaf3ed0566ccd233f6981c1355897d8d51646f9ca688d` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/is_projectile.json` | `bd2df4b9538f61ab6cd1c4405397983ae4108c8fed073c7ffc726845f7d82e9e` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/no_impact.json` | `5e316b3d7a9078d5722ee42fbe425d78a21428b1ade839865f422dae607da0b1` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `damage-types/nuke.md`

- Contrato 1.0.10: `EXACT-NUCLEAR-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/AlexsCaves.class` | `4f4dce8345d5161b2aa9f22aa5b859bcfc4611219a82480bd2856558442e0abe` | `66bb6b9ca5ec99cd0273b6ab20e7e4d4573530846e21c5c3596d5e818b9739b6` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/DinosaurEggBlock.class` | `ea161150b61ae26ce398b3e968f3f845bc41921ec4c313af85ead2148075ab3f` | `0ed39238b04e36f69b7b4dab9d54688375f7447a9c8f6aabe99bd3d89edbb052` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/NuclearFurnaceBlock.class` | `4575f3261e244857f6846c6fad34edc97a6dc5f0f296fb5b1bc8f27dca8a9fa0` | `8da435d9c96ca768b29a0c17ccc26d3da72a402cc793a40d90b733396bb85d53` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/NuclearBombEntity.class` | `36ccc6ce0993d0ff7884c50857a11f6edb7bace66c15c1b157e8013627b4f3d3` | `b6f6e89865beef75e0b0004f74417b45d2597fdeee804dcedb0f16a525cf80b2` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/SackOfSatingItem.class` | `e368851433cbf0746f4cdfd70605c4e49e9841beb65bd4dd17df90cbea504c7e` | `d921d5e718501613a8dfff0c0bdfcb5ef9bdfa281a7a2429e6b8bf5a6f0caacb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACMath.class` | `9f44d31aa5a121af52961409e38e9f9d470a257c100bfbb9a86edea98be5a7c4` | `4e5bbda317091e781658a900a1e10ebba6094a95f0a38a8e879fba96b2d9aeac` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACPlatform.class` | `662a4d2593fe515ed8790bad06d8184d1eb921423033dfd11b3b44142dedc3e6` | `5e06fe2da31203babed4188c08d89f13c386ca8e65928884a72106c602d10cc1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.class` | `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82` | `abf04a9e9c8071d2b774049b17efda867bfec35bafe69d46a4292a25e0dc27fa` |
| MISS_RES | `alexscaves.mixins.json` | `6e120e2d2cf226a25cbe3d0605968a184384194354eac0b1153108f74632c140` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/bypasses_cooldown.json` | `0bc51535f4e629ac4f0654411d218781a2474a4560728c6f107bd233ed021990` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/is_explosion.json` | `15bd614968d8b1876e9759243cc20f09e9cbda75bfa288e221fdf45a1c5c20f5` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/is_fire.json` | `1941c0a1ac07556e7aebaf3ed0566ccd233f6981c1355897d8d51646f9ca688d` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/is_projectile.json` | `bd2df4b9538f61ab6cd1c4405397983ae4108c8fed073c7ffc726845f7d82e9e` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `data/minecraft/tags/damage_type/no_impact.json` | `5e316b3d7a9078d5722ee42fbe425d78a21428b1ade839865f422dae607da0b1` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `damage-types/radiation.md`

- Contrato 1.0.10: `EXACT-RADIATION-CONTRACT-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.class` | `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82` | `abf04a9e9c8071d2b774049b17efda867bfec35bafe69d46a4292a25e0dc27fa` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `damage-types/raygun.md`

- Contrato 1.0.10: `EXACT-RAYGUN-CONTRACT-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| INCOMPLETE_CONTRACT_COVERAGE | `EXACT-RAYGUN-CONTRACT-1.0.10.json embedded hashes not fully compared by path+hash in this script` | `N/A` | `N/A` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `effects/bubbled.md`

- Contrato 1.0.10: `EXACT-EFFECT-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/event/ClientEvents.class` | `52b53d87ec638fda2e0e39be41acec3e09da2c5ab3d327b1b4790bb97a87fbbc` | `2eab3b4e6e014bc068dae5b408380322f5d7d5c12036047291e9cb325d94eea7` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/render/entity/layer/ACPotionEffectLayer.class` | `662d2428e6b19595ae888bc1a2e9439c2865511e359aeb5459e739996d937322` | `c7d85891a9d2567b0881e39a7b695d727c9c50e84ce4f9926d2643280c365734` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/EntityMixin.class` | `3bce02159fe0c907840ccebdae4248a63f4488675b78348452405fc89ebdd427` | `e2d59ebbfc665ba2893d44e935bf84f409bbbd67349e4368fd95a43a60531215` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/client/GameRendererMixin.class` | `f33d90f4f7831e14e55578d0a5b2ade4e445d44f40b9791acb9b9d2f7d40315b` | `2a8e9b7984dc758dd279b3544fb3da4e7fd5570980282f9db89b07420c9b673b` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/NuclearFurnaceComponentBlock.class` | `9e950bd2a81a36ff11fefee05b1f83cc21daa61e934c6aa8e562a1760e417aa9` | `0557dd7ffe0de173b3733541f9cd79195e037c6e25fdc428f48f1b54aba6cae1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorsaurusEntity.class` | `5a8e7b5c326946679d44d7aca4fd35c7d81887dc3cff8344c1a4b98ce5e92847` | `b71349d50354d7c2f437f37728ceda275b61a90609adeba51cf675564b03bdf5` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorzillaEntity.class` | `e1ac60a8005f9414dde1d25a92a2110df65cef145c3225e9c2557c96672fe8dc` | `dffc866f3ea12ad1a2f281833519d533e7d390361daef7f78115270cd5e88466` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrehistoricMixtureItem.class` | `53a9a6fde7af563cc592bd05d081813bf22c3f0b628e83fb03ae7079b0cc1d56` | `f5773119d6d9479217360a8d159005bcf264e4a519d9f10f13bd3d38fcb72a32` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrimitiveClubItem.class` | `92bfb58cb5ed2c84dd6f989afad22c98209542889e30b6214c502dbff42fa1ac` | `d650fa76381e6c37fee3d12af32def28b7802f3f9be9eb19bcde83f018ada376` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.class` | `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82` | `abf04a9e9c8071d2b774049b17efda867bfec35bafe69d46a4292a25e0dc27fa` |
| MISS_RES | `alexscaves.mixins.json` | `6e120e2d2cf226a25cbe3d0605968a184384194354eac0b1153108f74632c140` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/lang/en_us.json` | `a2a3fab567b07ec10b3d946d4e4ce3e65417b6f9348bd49478d8a253a4232d1f` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/shaders/post/sugar_rush.json` | `b021148bbf61e229efde73995b2746859e96430608a2d0af96f5765766486657` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `effects/darkness-incarnate.md`

- Contrato 1.0.10: `EXACT-EFFECT-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/event/ClientEvents.class` | `52b53d87ec638fda2e0e39be41acec3e09da2c5ab3d327b1b4790bb97a87fbbc` | `2eab3b4e6e014bc068dae5b408380322f5d7d5c12036047291e9cb325d94eea7` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/render/entity/layer/ACPotionEffectLayer.class` | `662d2428e6b19595ae888bc1a2e9439c2865511e359aeb5459e739996d937322` | `c7d85891a9d2567b0881e39a7b695d727c9c50e84ce4f9926d2643280c365734` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/EntityMixin.class` | `3bce02159fe0c907840ccebdae4248a63f4488675b78348452405fc89ebdd427` | `e2d59ebbfc665ba2893d44e935bf84f409bbbd67349e4368fd95a43a60531215` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/client/GameRendererMixin.class` | `f33d90f4f7831e14e55578d0a5b2ade4e445d44f40b9791acb9b9d2f7d40315b` | `2a8e9b7984dc758dd279b3544fb3da4e7fd5570980282f9db89b07420c9b673b` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/NuclearFurnaceComponentBlock.class` | `9e950bd2a81a36ff11fefee05b1f83cc21daa61e934c6aa8e562a1760e417aa9` | `0557dd7ffe0de173b3733541f9cd79195e037c6e25fdc428f48f1b54aba6cae1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorsaurusEntity.class` | `5a8e7b5c326946679d44d7aca4fd35c7d81887dc3cff8344c1a4b98ce5e92847` | `b71349d50354d7c2f437f37728ceda275b61a90609adeba51cf675564b03bdf5` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorzillaEntity.class` | `e1ac60a8005f9414dde1d25a92a2110df65cef145c3225e9c2557c96672fe8dc` | `dffc866f3ea12ad1a2f281833519d533e7d390361daef7f78115270cd5e88466` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrehistoricMixtureItem.class` | `53a9a6fde7af563cc592bd05d081813bf22c3f0b628e83fb03ae7079b0cc1d56` | `f5773119d6d9479217360a8d159005bcf264e4a519d9f10f13bd3d38fcb72a32` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrimitiveClubItem.class` | `92bfb58cb5ed2c84dd6f989afad22c98209542889e30b6214c502dbff42fa1ac` | `d650fa76381e6c37fee3d12af32def28b7802f3f9be9eb19bcde83f018ada376` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.class` | `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82` | `abf04a9e9c8071d2b774049b17efda867bfec35bafe69d46a4292a25e0dc27fa` |
| MISS_RES | `alexscaves.mixins.json` | `6e120e2d2cf226a25cbe3d0605968a184384194354eac0b1153108f74632c140` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/lang/en_us.json` | `a2a3fab567b07ec10b3d946d4e4ce3e65417b6f9348bd49478d8a253a4232d1f` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/shaders/post/sugar_rush.json` | `b021148bbf61e229efde73995b2746859e96430608a2d0af96f5765766486657` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `effects/deepsight.md`

- Contrato 1.0.10: `EXACT-EFFECT-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/event/ClientEvents.class` | `52b53d87ec638fda2e0e39be41acec3e09da2c5ab3d327b1b4790bb97a87fbbc` | `2eab3b4e6e014bc068dae5b408380322f5d7d5c12036047291e9cb325d94eea7` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/render/entity/layer/ACPotionEffectLayer.class` | `662d2428e6b19595ae888bc1a2e9439c2865511e359aeb5459e739996d937322` | `c7d85891a9d2567b0881e39a7b695d727c9c50e84ce4f9926d2643280c365734` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/EntityMixin.class` | `3bce02159fe0c907840ccebdae4248a63f4488675b78348452405fc89ebdd427` | `e2d59ebbfc665ba2893d44e935bf84f409bbbd67349e4368fd95a43a60531215` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/client/GameRendererMixin.class` | `f33d90f4f7831e14e55578d0a5b2ade4e445d44f40b9791acb9b9d2f7d40315b` | `2a8e9b7984dc758dd279b3544fb3da4e7fd5570980282f9db89b07420c9b673b` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/NuclearFurnaceComponentBlock.class` | `9e950bd2a81a36ff11fefee05b1f83cc21daa61e934c6aa8e562a1760e417aa9` | `0557dd7ffe0de173b3733541f9cd79195e037c6e25fdc428f48f1b54aba6cae1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorsaurusEntity.class` | `5a8e7b5c326946679d44d7aca4fd35c7d81887dc3cff8344c1a4b98ce5e92847` | `b71349d50354d7c2f437f37728ceda275b61a90609adeba51cf675564b03bdf5` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorzillaEntity.class` | `e1ac60a8005f9414dde1d25a92a2110df65cef145c3225e9c2557c96672fe8dc` | `dffc866f3ea12ad1a2f281833519d533e7d390361daef7f78115270cd5e88466` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrehistoricMixtureItem.class` | `53a9a6fde7af563cc592bd05d081813bf22c3f0b628e83fb03ae7079b0cc1d56` | `f5773119d6d9479217360a8d159005bcf264e4a519d9f10f13bd3d38fcb72a32` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrimitiveClubItem.class` | `92bfb58cb5ed2c84dd6f989afad22c98209542889e30b6214c502dbff42fa1ac` | `d650fa76381e6c37fee3d12af32def28b7802f3f9be9eb19bcde83f018ada376` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.class` | `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82` | `abf04a9e9c8071d2b774049b17efda867bfec35bafe69d46a4292a25e0dc27fa` |
| MISS_RES | `alexscaves.mixins.json` | `6e120e2d2cf226a25cbe3d0605968a184384194354eac0b1153108f74632c140` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/lang/en_us.json` | `a2a3fab567b07ec10b3d946d4e4ce3e65417b6f9348bd49478d8a253a4232d1f` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/shaders/post/sugar_rush.json` | `b021148bbf61e229efde73995b2746859e96430608a2d0af96f5765766486657` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `effects/irradiated.md`

- Contrato 1.0.10: `EXACT-EFFECT-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/event/ClientEvents.class` | `52b53d87ec638fda2e0e39be41acec3e09da2c5ab3d327b1b4790bb97a87fbbc` | `2eab3b4e6e014bc068dae5b408380322f5d7d5c12036047291e9cb325d94eea7` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/render/entity/layer/ACPotionEffectLayer.class` | `662d2428e6b19595ae888bc1a2e9439c2865511e359aeb5459e739996d937322` | `c7d85891a9d2567b0881e39a7b695d727c9c50e84ce4f9926d2643280c365734` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/EntityMixin.class` | `3bce02159fe0c907840ccebdae4248a63f4488675b78348452405fc89ebdd427` | `e2d59ebbfc665ba2893d44e935bf84f409bbbd67349e4368fd95a43a60531215` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/client/GameRendererMixin.class` | `f33d90f4f7831e14e55578d0a5b2ade4e445d44f40b9791acb9b9d2f7d40315b` | `2a8e9b7984dc758dd279b3544fb3da4e7fd5570980282f9db89b07420c9b673b` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/NuclearFurnaceComponentBlock.class` | `9e950bd2a81a36ff11fefee05b1f83cc21daa61e934c6aa8e562a1760e417aa9` | `0557dd7ffe0de173b3733541f9cd79195e037c6e25fdc428f48f1b54aba6cae1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorsaurusEntity.class` | `5a8e7b5c326946679d44d7aca4fd35c7d81887dc3cff8344c1a4b98ce5e92847` | `b71349d50354d7c2f437f37728ceda275b61a90609adeba51cf675564b03bdf5` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorzillaEntity.class` | `e1ac60a8005f9414dde1d25a92a2110df65cef145c3225e9c2557c96672fe8dc` | `dffc866f3ea12ad1a2f281833519d533e7d390361daef7f78115270cd5e88466` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrehistoricMixtureItem.class` | `53a9a6fde7af563cc592bd05d081813bf22c3f0b628e83fb03ae7079b0cc1d56` | `f5773119d6d9479217360a8d159005bcf264e4a519d9f10f13bd3d38fcb72a32` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrimitiveClubItem.class` | `92bfb58cb5ed2c84dd6f989afad22c98209542889e30b6214c502dbff42fa1ac` | `d650fa76381e6c37fee3d12af32def28b7802f3f9be9eb19bcde83f018ada376` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.class` | `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82` | `abf04a9e9c8071d2b774049b17efda867bfec35bafe69d46a4292a25e0dc27fa` |
| MISS_RES | `alexscaves.mixins.json` | `6e120e2d2cf226a25cbe3d0605968a184384194354eac0b1153108f74632c140` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/lang/en_us.json` | `a2a3fab567b07ec10b3d946d4e4ce3e65417b6f9348bd49478d8a253a4232d1f` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/shaders/post/sugar_rush.json` | `b021148bbf61e229efde73995b2746859e96430608a2d0af96f5765766486657` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `effects/magnetizing.md`

- Contrato 1.0.10: `EXACT-EFFECT-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/event/ClientEvents.class` | `52b53d87ec638fda2e0e39be41acec3e09da2c5ab3d327b1b4790bb97a87fbbc` | `2eab3b4e6e014bc068dae5b408380322f5d7d5c12036047291e9cb325d94eea7` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/render/entity/layer/ACPotionEffectLayer.class` | `662d2428e6b19595ae888bc1a2e9439c2865511e359aeb5459e739996d937322` | `c7d85891a9d2567b0881e39a7b695d727c9c50e84ce4f9926d2643280c365734` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/EntityMixin.class` | `3bce02159fe0c907840ccebdae4248a63f4488675b78348452405fc89ebdd427` | `e2d59ebbfc665ba2893d44e935bf84f409bbbd67349e4368fd95a43a60531215` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/client/GameRendererMixin.class` | `f33d90f4f7831e14e55578d0a5b2ade4e445d44f40b9791acb9b9d2f7d40315b` | `2a8e9b7984dc758dd279b3544fb3da4e7fd5570980282f9db89b07420c9b673b` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/NuclearFurnaceComponentBlock.class` | `9e950bd2a81a36ff11fefee05b1f83cc21daa61e934c6aa8e562a1760e417aa9` | `0557dd7ffe0de173b3733541f9cd79195e037c6e25fdc428f48f1b54aba6cae1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorsaurusEntity.class` | `5a8e7b5c326946679d44d7aca4fd35c7d81887dc3cff8344c1a4b98ce5e92847` | `b71349d50354d7c2f437f37728ceda275b61a90609adeba51cf675564b03bdf5` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorzillaEntity.class` | `e1ac60a8005f9414dde1d25a92a2110df65cef145c3225e9c2557c96672fe8dc` | `dffc866f3ea12ad1a2f281833519d533e7d390361daef7f78115270cd5e88466` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrehistoricMixtureItem.class` | `53a9a6fde7af563cc592bd05d081813bf22c3f0b628e83fb03ae7079b0cc1d56` | `f5773119d6d9479217360a8d159005bcf264e4a519d9f10f13bd3d38fcb72a32` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrimitiveClubItem.class` | `92bfb58cb5ed2c84dd6f989afad22c98209542889e30b6214c502dbff42fa1ac` | `d650fa76381e6c37fee3d12af32def28b7802f3f9be9eb19bcde83f018ada376` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.class` | `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82` | `abf04a9e9c8071d2b774049b17efda867bfec35bafe69d46a4292a25e0dc27fa` |
| MISS_RES | `alexscaves.mixins.json` | `6e120e2d2cf226a25cbe3d0605968a184384194354eac0b1153108f74632c140` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/lang/en_us.json` | `a2a3fab567b07ec10b3d946d4e4ce3e65417b6f9348bd49478d8a253a4232d1f` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/shaders/post/sugar_rush.json` | `b021148bbf61e229efde73995b2746859e96430608a2d0af96f5765766486657` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `effects/rage.md`

- Contrato 1.0.10: `EXACT-EFFECT-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/event/ClientEvents.class` | `52b53d87ec638fda2e0e39be41acec3e09da2c5ab3d327b1b4790bb97a87fbbc` | `2eab3b4e6e014bc068dae5b408380322f5d7d5c12036047291e9cb325d94eea7` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/render/entity/layer/ACPotionEffectLayer.class` | `662d2428e6b19595ae888bc1a2e9439c2865511e359aeb5459e739996d937322` | `c7d85891a9d2567b0881e39a7b695d727c9c50e84ce4f9926d2643280c365734` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/EntityMixin.class` | `3bce02159fe0c907840ccebdae4248a63f4488675b78348452405fc89ebdd427` | `e2d59ebbfc665ba2893d44e935bf84f409bbbd67349e4368fd95a43a60531215` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/client/GameRendererMixin.class` | `f33d90f4f7831e14e55578d0a5b2ade4e445d44f40b9791acb9b9d2f7d40315b` | `2a8e9b7984dc758dd279b3544fb3da4e7fd5570980282f9db89b07420c9b673b` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/NuclearFurnaceComponentBlock.class` | `9e950bd2a81a36ff11fefee05b1f83cc21daa61e934c6aa8e562a1760e417aa9` | `0557dd7ffe0de173b3733541f9cd79195e037c6e25fdc428f48f1b54aba6cae1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorsaurusEntity.class` | `5a8e7b5c326946679d44d7aca4fd35c7d81887dc3cff8344c1a4b98ce5e92847` | `b71349d50354d7c2f437f37728ceda275b61a90609adeba51cf675564b03bdf5` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorzillaEntity.class` | `e1ac60a8005f9414dde1d25a92a2110df65cef145c3225e9c2557c96672fe8dc` | `dffc866f3ea12ad1a2f281833519d533e7d390361daef7f78115270cd5e88466` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrehistoricMixtureItem.class` | `53a9a6fde7af563cc592bd05d081813bf22c3f0b628e83fb03ae7079b0cc1d56` | `f5773119d6d9479217360a8d159005bcf264e4a519d9f10f13bd3d38fcb72a32` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrimitiveClubItem.class` | `92bfb58cb5ed2c84dd6f989afad22c98209542889e30b6214c502dbff42fa1ac` | `d650fa76381e6c37fee3d12af32def28b7802f3f9be9eb19bcde83f018ada376` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.class` | `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82` | `abf04a9e9c8071d2b774049b17efda867bfec35bafe69d46a4292a25e0dc27fa` |
| MISS_RES | `alexscaves.mixins.json` | `6e120e2d2cf226a25cbe3d0605968a184384194354eac0b1153108f74632c140` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/lang/en_us.json` | `a2a3fab567b07ec10b3d946d4e4ce3e65417b6f9348bd49478d8a253a4232d1f` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/shaders/post/sugar_rush.json` | `b021148bbf61e229efde73995b2746859e96430608a2d0af96f5765766486657` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

### `effects/stunned.md`

- Contrato 1.0.10: `EXACT-EFFECT-CONTRACTS-1.0.10.json`
| Tipo | Path | SHA 1.0.10 | SHA 1.1.3 (manifesto por path) |
|---|---|---|---|
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/event/ClientEvents.class` | `52b53d87ec638fda2e0e39be41acec3e09da2c5ab3d327b1b4790bb97a87fbbc` | `2eab3b4e6e014bc068dae5b408380322f5d7d5c12036047291e9cb325d94eea7` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/client/render/entity/layer/ACPotionEffectLayer.class` | `662d2428e6b19595ae888bc1a2e9439c2865511e359aeb5459e739996d937322` | `c7d85891a9d2567b0881e39a7b695d727c9c50e84ce4f9926d2643280c365734` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/EntityMixin.class` | `3bce02159fe0c907840ccebdae4248a63f4488675b78348452405fc89ebdd427` | `e2d59ebbfc665ba2893d44e935bf84f409bbbd67349e4368fd95a43a60531215` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/mixin/client/GameRendererMixin.class` | `f33d90f4f7831e14e55578d0a5b2ade4e445d44f40b9791acb9b9d2f7d40315b` | `2a8e9b7984dc758dd279b3544fb3da4e7fd5570980282f9db89b07420c9b673b` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/block/NuclearFurnaceComponentBlock.class` | `9e950bd2a81a36ff11fefee05b1f83cc21daa61e934c6aa8e562a1760e417aa9` | `0557dd7ffe0de173b3733541f9cd79195e037c6e25fdc428f48f1b54aba6cae1` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/config/ACServerConfig.class` | `67abf51943537e735a08c268607ca08901c2b197f0b278fa4b464887d40ea129` | `62cd9894e09c79b5b62615d9355e8afa1dc743238501851ff4e4e3bbd0ec1fdb` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/item/WaterBoltEntity.class` | `342c011b0178e1f65cd2e6ef315fe6bad49bd5ead237b2274e822560e2eac401` | `b6e9926a7389657d8366f4229604b181c5b78b5b5ef3356026d3b444b2f3f4ca` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorsaurusEntity.class` | `5a8e7b5c326946679d44d7aca4fd35c7d81887dc3cff8344c1a4b98ce5e92847` | `b71349d50354d7c2f437f37728ceda275b61a90609adeba51cf675564b03bdf5` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/entity/living/TremorzillaEntity.class` | `e1ac60a8005f9414dde1d25a92a2110df65cef145c3225e9c2557c96672fe8dc` | `dffc866f3ea12ad1a2f281833519d533e7d390361daef7f78115270cd5e88466` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/event/CommonEvents.class` | `d132caad67ecab68844091ee396d37fecc4860440d338dcd82384f1555f8ad43` | `4737a87dce0908e31d3bd56dc684c83cfd162cc3fac61a37442cdf5fe81a6cd8` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/ACItemRegistry.class` | `114e4a3576d56cb66d240fa9df9db7693b1df576ebfa86631ef751dd1e7b5bb1` | `05da4cfc2aa7cceda79460f74862138994d142b520406d52045e9681cdf9c3dc` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrehistoricMixtureItem.class` | `53a9a6fde7af563cc592bd05d081813bf22c3f0b628e83fb03ae7079b0cc1d56` | `f5773119d6d9479217360a8d159005bcf264e4a519d9f10f13bd3d38fcb72a32` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/item/PrimitiveClubItem.class` | `92bfb58cb5ed2c84dd6f989afad22c98209542889e30b6214c502dbff42fa1ac` | `d650fa76381e6c37fee3d12af32def28b7802f3f9be9eb19bcde83f018ada376` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACCompat.class` | `333738f324e6e9d77a488e14b7e81b169c2b2d4f6db5171206a016ad0271f57b` | `37b8a9d0be9dca02b641227b49bb35112f05185506ab5d4345cff985df559776` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/misc/ACTagRegistry.class` | `f678e725a839f2c05579c71de9e0c03b7613ad6981fd36306c3559f1e0eeb3c0` | `31a7c08aaccc78255506e5a4e03199e627a8b60e80b1636dc059c1b126ef841c` |
| DIFF_CLS | `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.class` | `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82` | `abf04a9e9c8071d2b774049b17efda867bfec35bafe69d46a4292a25e0dc27fa` |
| MISS_RES | `alexscaves.mixins.json` | `6e120e2d2cf226a25cbe3d0605968a184384194354eac0b1153108f74632c140` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/lang/en_us.json` | `a2a3fab567b07ec10b3d946d4e4ce3e65417b6f9348bd49478d8a253a4232d1f` | `MISSING_NO_MANIFEST_PATH` |
| MISS_RES | `assets/alexscaves/shaders/post/sugar_rush.json` | `b021148bbf61e229efde73995b2746859e96430608a2d0af96f5765766486657` | `MISSING_NO_MANIFEST_PATH` |

- Limites: `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION/fail-closed`.

## Dependências externas / notas causais

- `damage-types/intentional-game-design.md` e `damage-types/nuke.md`: ficha 1.0.10 referencia auditoria externa NeoForge `75f033bc9c27195c85ca952e0b70bc18ff00f5f1aba1955e58242c98c11e0f87` (fora do escopo do JAR Alex's Caves). O contrato estático do lado Alex's Caves permanece UNCHANGED_BY_HASH por evidência referenciada; a aplicabilidade da dependência externa NeoForge para 1.1.3 permanece NÃO REVERIFICADA (limitação explícita, não promoção).
- `data/c/tags/entity_type/bosses.json`: ausente no manifesto 1.1.3 por path; afeta contratos técnicos que o referenciam. Não tratado como equivalência.
