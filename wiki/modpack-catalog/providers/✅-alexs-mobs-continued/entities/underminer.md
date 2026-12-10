# Underminer

**Estado:** ⚠️ PARTIAL — raiz funcional independente observada, contrato N2 ainda não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:underminer` @1817–1828 bootstrap300; EntityUnderminer SHA-256 `49b592ca523a263964b5db44afa242059526bdc51e986b01319fd888ef0d2444`.

## Busca de minério oculto

getNearbyObscuredOres(II)List Code `7dc242ce1c05e0ad78d6f808e08a78e799450e35d5394ba4fe6eb63d001c2816`: centro blockPosition, limite X/Z=arg1, Y=arg1/2 inteiro; três loops alternam 0,1,−1,2,−2,… enquanto dentro dos limites. Consulta estado do candidato, isValidMiningBlock, e list.size<arg2; getObscuringBlockOf não nulo → adiciona posição do bloco encobridor. Sem deduplicação explícita. Limite é tamanho da lista, não distância euclidiana. Quando size>=arg2, sai do loop interno naquele ramo; não afirmar stop global imediato. isValidMiningBlock Code `7ac91dfbc60a41009762beb95a6bf5ca337da74b9873d99fc8c400a3c8b5fc50`: lastGivenStack!=null → igualdade item do stack com Block.asItem, senão NeoForge Tags.Blocks.ORES. Não afirmar comparação por block state ou tag quando lastGivenStack presente.

getObscuringBlockOf(BlockPos)BlockPos Code `eba318a916472a7beb0f2f0075b3e4bf2f5967fd7093ea3ce0e100e11727178f`: raycast olhos próprios até centro do minério, COLLIDER/NONE; BlockHitResult com posição diferente do candidato e distância² candidato−hit<=4 → hit pos, senão null. Sem checagem explícita de MISS nesse corpo. Retorna bloco encobridor, não minério, nem quebra bloco. aiStep Code `3dbf6a367755d6fb133003fac3dbab5f0b2ea297123902de3ba4b7a8fb4b8b87` não comprova o caller dessa busca. Falta goal produtor, parâmetros concretos de busca, lastGivenStack/custo, feedback e desaparecimento. Distinção de Ghostly Pickaxe: esta é busca por entidade, não efeito do equipamento. NO_MUTATION: observar seleção, não revelar/alterar bloco automaticamente.

## Evidência, fronteiras e pendências

CI [48456100814](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48456100814) SUCCESS no HEAD `e8838d0ec170e315e3ad1b144489b44d059e0172`; artifact 16359387618 ZIP SHA-256 `25cf3757100b83483e5c9a9870145a0181d0fcab6d94615421bc13db99151846`, interoperability-followup.json SHA-256 `0c557b48f8df78b7913b52df9f31db14d5c8b4c078d7889a0a408920ab07004c`. ZIP/JSON recalculados e digest Actions confrontado; fingerprint publisher confere. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD indicado, bounded_candidate_triage e registry_census. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
