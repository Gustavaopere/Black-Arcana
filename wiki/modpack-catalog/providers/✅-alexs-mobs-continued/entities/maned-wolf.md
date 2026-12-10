# Maned Wolf

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:maned_wolf` @1307–1318 / bootstrap270; EntityManedWolf SHA-256 `2e011aeb8786649c6964876d6f6e5f194c18b611c7b917e9ca6369402c6114b2`.

## Contrato causal observado e lacunas

`mobInteract` Code `cf02721eaa996fef9f802757d612462f90875f87c86d23ef17e1306c46e46ca2`: obtém item mão, chama Animal.mobInteract; item MANED_WOLF_STENCH_FOODS, !isShaking, mainHandItem empty → copia stack, usePlayerItem, eatItemEffect(cópia), setShakingTime(100+nextInt(30))=100–129, SUCCESS. Ramo não depende de resultado super; consumo real depende de helper/creative. `eatItemEffect` Code `8e0ba227777d52accbd13005528acf36072b025fa9c2e46c5856004fa394a7df` emite partículas ITEM/BLOCK para stack não vazio, não aplica status/dano nesse corpo.
`tick` Code `6228531ef5254b345b37c9cb04d9e0339a0e2b5a5211c2ad524b0f450d7e87ac`: se shaking decrementa shakingTime; cliente gera partículas SMELLY; servidor chama attractAnimals, findAnthill e se nearestAnthill!=null pollinateAnthill. A cadeia acionada por item tem efeito de mundo/atração próprio, não confundir com mero visual ou raid Anteater. Lacunas materiais: corpos attractAnimals/findAnthill/pollinateAnthill, tags, alvo, alcance/tempo, estado NBT e custo helper. Não aplicar atração ou fertilização por hook presumido. Nenhum dano/mana/XP próprio observado.

## Evidência e limites de interoperabilidade
[CI 48467767046](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046) SUCCESS, HEAD `5eee8ec5e95042f76df5fd12dfaa0ac31203bcce`, [artifact 16364700707](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046/artifacts/16364700707), ZIP SHA-256 `228e86c33eaa7afa2ffb06d129a59025b11d77a3d3c01547cb7a5353fbb05c38`, JSON SHA-256 `4e65fe9ef3fb3b7e54d7f64f52278ef2377e26da7285ad6a71b2996364b772ba`. Grupo `remaining_fauna_triage` e registry_census, digests recalculados; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Identidade e comportamento observados, não equivalem a fechamento N2. Sem duplicar dano, spawn, consumo ou efeito de mundo. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem certificado no ledger.
