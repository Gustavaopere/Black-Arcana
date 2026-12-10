# Rattlesnake

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registry `alexsmobs:rattlesnake` @236–247 / bootstrap207; classe SHA-256 `004e8e097194cae7070b4fea3a8b31e14bccff08efbeda72bf83c3b9724797fa`. Não transportar 2.3.0.

## Contrato causal observado e lacunas

Mordida venenosa com regra específica de presa, distinta de dano comum. `doHurtTarget(Entity)Z` Code `e5624e123cdaeac2fb53b8dae9dd45d9a0ddebf0e83925feefe071b41e4c2729` seta ANIMATION_BITE, retorna true sem hurt. `tick()V` Code `2431587578f54d0812b54089b319eeeb96fbd8985563bd3e1a38c944c581e37d` @286–431: BITE tick4 emite som; tick8, target!=null e d<2 → m=2 se self baby, senão1; se target EntityRoadrunner dano1 e sem poison; demais dano m*ATTACK_DAMAGE **base** float, mobAttack(self), bool ignorado e POISON(300 ticks, amplifier=m*2) mesmo se hurt rejeitado; bool de addEffect ignorado. Esse consumidor está após o bloco com guarda de lado @183–286; não inferir server-only do ramo. Sem LOS adicional no consumidor, sem custo mana/XP/item. Curl: quando curled e !rattling, incrementa curlTime; >maxCurlTime limpa curl, zera contador, rearma75–124; servidor com target vivo limpa curl, se rattling e target null seta curl, não curled e sem alvo chance1/500 seta maxCurlTime300–549 e curl. Restam atributos, goals/predicados de aviso/combate, estados, tags e NBT; não duplicar dano/status.

## Evidência e limites de interoperabilidade

[CI 48629656350](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350) SUCCESS, HEAD `ddda2a5f978fd5f0d05dc4f5b401a932e4a339da`, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 `c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5`, JSON SHA-256 `e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f`. Digests recalculados e fingerprint publisher conferido. Grupo `remaining_fauna_triage` e registry_census; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Pontos observáveis não equivalem a hooks homologados. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem certificado no ledger.
