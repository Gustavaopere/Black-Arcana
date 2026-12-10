# Centipede Head

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:centipede_head` @372–383 / bootstrap215; EntityCentipedeHead SHA-256 `27b904af363b2d5318e9a1e5e82390755db51964898d315917e8ea125ec6878c`.

## Contrato observado — golpe venenoso e multipart
Body @389–400 bootstrap216 e tail @406–417 bootstrap217 são componentes, não objetos autônomos. `doHurtTarget` Code `f9d95278e3b84b9ba332894dfc98d6d9398e4224e12105e028ece3e51c8829be`: Monster.doHurtTarget false→false; true e LivingEntity → POISON amplifier1, dificuldade NORMAL 200 ticks, HARD 400, demais 60; addEffect bool ignorado. Sound e ENTITY_INTERACT após golpe true, mesmo alvo não living. Dano primário host-owned. `createBody` Code `b0b9be362aab7f3403ef580a5b8b32096d80f2f4fa6adc21362df4866c7bf9be`: constrói EntityCentipedeBody com registry tail/body conforme flag, parent, .84f,180f,0. `tick` Code `95f5ac27f288581ad5f17e76d885ecef60184ffe30699cbd1a3ef4141b8a269f`: servidor, child nulo → array getSegmentCount, chain parent/bodyIndex, primeiro UUID e synced child ID, previous body child UUID; tickMultipartPosition(headID,.45f inicial, head pos), addFreshEntity bool ignorado. Componentes não equivalem a múltiplos casts.
## Limite N2
Faltam atributos, segmentCount e defaults, forwarding de dano, tick/persistência/remoção das partes, targeting e condições de ataque. Sem débito próprio mana/XP no golpe. Relevância por poison nativo condicionado a ataque efetivamente aceito.

## Evidência e interoperabilidade
[CI 48465031451](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451) SUCCESS, HEAD `a71f99fc8d62a4cb62dc286bcb5245a56139ad67`, [artifact 16363207583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48465031451/artifacts/16363207583), ZIP SHA-256 `03e4e2c54083bf3b1118131865103c6288ec22bf7a877657131ff262006f43d7`, interoperability-followup.json SHA-256 `4dd27db107fe1a69e0951770c1633d84ca5620649d84738b0c293c294518c803`. Digests recalculados e fingerprint exato; grupo `remaining_fauna_triage`, reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Possíveis pontos observáveis são decisões e parâmetros documentados; nenhuma API/hook homologado. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Sem certificado no ledger.
