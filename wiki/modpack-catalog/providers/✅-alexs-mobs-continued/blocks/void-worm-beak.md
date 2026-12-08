# Void Worm Beak

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

Alex's Mobs Continued 2.1.13, NeoForge 1.21.1, mod ID alexsmobs. ID block/item `alexsmobs:void_worm_beak`: AMBlockRegistry.<clinit> Code 626cf9194a508ec0d7c90385bb9781b05a5a47e1e5739e2e0460eec78c20a316 @166–177, registerBlockAndItem, bootstrap #10→lambda$static$9. BlockVoidWormBeak class SHA 89aab3a0b2d06532c551f2810c938b04834f360ba5a4fb79922fcd81f5ae1e67; TileEntityVoidWormBeak 0757ef034107da7caac3d97ed2550f0c246e8e03147259b9d98484e1109072e4.

## Comportamento, parâmetros e targeting

BlockVoidWormBeak.<init> Code 84eb76a73a8d6db33546c7f0ae5dd132f250afccba355d5112548a23513d2f27: noCollission, noOcclusion, strength1, requiresCorrectToolForDrops, FACING=NORTH, POWERED=false. getStateForPlacement ce9507ce52119583b1f14af45209d7ca4409881a6362972f029c5a4e7905eb57 usa clickedFace e hasNeighborSignal. neighborChanged 75302a5f5e924d6d600b4c5812f00a2463164b052b9c82049deb9cd391522b97 e randomTick 538936706ee842433abb79655fc9f17a6dea10e9f064dcbd6300af47a74adac5 delegam updateState no servidor. updateState 975970aa0dc68bff1ffbf9267e46df97fcf067bd80cab4b58392d4a93783e86a altera POWERED apenas quando difere do sinal, setBlock flags3 e updateNeighborsAt abaixo. Não inferir frequência de randomTick.

newBlockEntity c34e0306c36ebf9203f2747d8f50d986f4e40c8504ee038bc02ae2f5205ebbc2 instancia TileEntityVoidWormBeak, construtor 7bb78171d21e844341d63ed060ce2398627676feb30b4b16ec29de67e36c3160 usa AMTileEntityRegistry.VOID_WORM_BEAK. getTicker 88a21840556a65553092e0e71bb34a3b61d292906c01131e043162feef4d9d37 usa mesmo supplier em createTickerHelper e bootstrap #0→commonTick (2da11efee31efdaed64fab10638edfe15b83089f67def7e72253f77e300e0af0), que chama tick()V.

tick Code 4f0a62ae4e16bd64092b34bdf51da9381307441ee215bfaaee269a4e54d3106f, 142/142 instruções: copia chompProgress para prevChompProgress; se bloco esperado e POWERED sobe 1 por callback até 5, caso contrário desce 1 até 0. Após atualizar, se progress>=5, !isClientSide e ticksExisted%5==0, consulta LivingEntity na AABB centrada em float(x)+.5, float(y)+.5, float(z)+.5, meio lado .5 em cada eixo. Para cada entidade solicita hurt(victim.damageSources().generic(),5f); ignora retorno, sem atribuição caster ou filtro aliado e sem usar FACING no targeting. Incrementa ticksExisted ao final de cada callback, inclusive desligado. Não equivale a garantia de 5 de HP efetivo/5 ticks.

## Custos, estado e integração

Receita stock shapeless duas void_worm_mandible → beak (SHA 481b63a69af7b2f58be0e1d1222135149f4b164c1cc8069ad1213b448acaaac7); loot self SHA e83dec6f62ba8cc96ed44399ca4f44dce17d83e0a2eae30fbe81c470ffe380ab, condicionado pela aquisição de Void Worm. Nenhum consumo por mordida, mana, cooldown de jogador ou owner próprio. Tile declara chompProgress, prevChompProgress e ticksExisted; construtor não inicializa além de super, não declara save/load próprios. Não presumir que estado transitório sobrevive a unload. Boundary de perk candidato: POWERED/tick/dano; provider mantém autoridade. A identidade do bloco, tipo de block entity e consumidor estático foi fechada com as evidências complementares abaixo. A factory interna do tipo não foi dissecada além do bootstrap; não homologar binding/dispatch físico do host. Não é raiz sobrenatural estrita.

## Evidência e fronteira de validação

Publisher 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. [CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053), HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`; ambos recalculados. Grupos candidate_gameplay_roots e registry_census. Reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD indicado. Modlist do sibling main `d1de8f878c48240b12764cde34a7679d51fa5cbc` indica #21 2.1.13; fingerprint histórico físico 2.3.0 não equivale a inspeção atual. `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`.

## Fechamento de identidade e escopo N2 — 07/12/2026

AMBlockRegistry.<clinit> @166–177 registra alexsmobs:void_worm_beak, bootstrap #10→lambda$static$9; javap-semantic-seams.txt @7807–7812 confirma new BlockVoidWormBeak.<init>. AMTileEntityRegistry.<clinit> Code 19212617907b4ded52f8c99e6547d2acb45e2a20f92df9e9131be8a7d6c6d02e @46–56 registra void_worm_beak_te, bootstrap #8→lambda$static$2, supplier VOID_WORM_BEAK. newBlockEntity instancia TileEntityVoidWormBeak; construtor e getTicker usam exatamente esse supplier; bootstrap do ticker #0→commonTick→tick. Sem homologar binding físico do builder ou execução de callback.

CI 47965172053 artifact 16124658983 ZIP 390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05 JSON 2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4; CI 47958176159 artifact 16122608189 ZIP 24816380e75dab51e3859ab8f9959170af95eddd25bde85cf00ca2f24bd31c42 JSON 58bb2313840424cf05f6dbe55acd652557460fbcf60f93e2cf9ad67cbe770cc8; CI 36949047824 artifact 11202548934 ZIP e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d, javap-semantic-seams.txt d823c5f5820255f63afd81478f89a403b2016e7945a06de32d4d6ea868e18609, hashes.txt confirma publisher 2.1.13 SHA exato. ZIP/JSON/texto recalculados. Reproduzir collector --interoperability-followup-output nos HEADs de coleta e javap -p -c -s AMBlockRegistry; conferir métodos e offsets da ficha.

O contrato cobre o comportamento original até o pedido hurt do host; nenhuma liquidação, hook ou QA foi promovida. Não é necessária a engenharia do builder de registry para descrever a fórmula, targeting, ativação e estado do consumidor; eventual prova de binding físico permanece separada.
