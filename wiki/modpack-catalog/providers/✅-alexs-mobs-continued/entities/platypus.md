# Platypus

**Estado:** ⚠️ PARTIAL — raiz funcional independente observada, contrato N2 ainda não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:platypus` @882–893 bootstrap245; EntityPlatypus SHA-256 `cf1353a4f7e59c2c6f7d782402e4334e8a10c22f32ce5bc00bdbe8a11fa6fc14`.

## Retaliação e carga de sensing

hurt(DamageSource,F)Z Code `f5400d1e33463add990fa0e8306b8973e83334c0be3fb60b6cadcd1bc6a68b43`: primeiro Animal.hurt, resultado true e source.getDirectEntity instanceof LivingEntity → solicita MobEffectInstance(POISON,100), addEffect bool ignorado. Usa autor direto, não indireto; não garantir aplicação ou dose/amp além de overload host. Retorna bool original de hurt. É produtor de efeito vanilla, não novo status.

mobInteract Code `8253256208e02c30fb8da59c67a7f21001d28019ed49d3d69921261453a723d7` @57–111: stack em PLATYPUS_CHARGEABLES e !isSensing → superCharged=stack em PLATYPUS_SUPER_CHARGEABLES; shrink1 salvo creative; setSensing(true), sidedSuccess. Ramo de fedora distinto. onGetItem(ItemEntity)V Code `5faaf581d0281ae7a18bf14e01645371fff829f5b33b56c9bdb0ad3c661c410d`: EAT/CAT_EAT, item chargeable → superCharged conforme tag, setSensing(true); sem shrink explícito no callback, não presumir consumo zero nem gate !sensing nesse ramo. tick Code `c08aeedf16745511bbabbe0fb74f3cca884276b05af72a16a4205c27e0c3730d`: digProgress cresce/decai por estado digging em água, mudança de navegação por água; vivo e sensing ou sensingVisual → duas partículas por passagem. Não confundir partícula com localização de minério ou drop. Falta goal de digging, duração/custo e loot de sensing, tags/atributos/NBT pertinentes. Não certificar produção material só por estado visual. Retaliação e sensing no recorte entidade sem contar componentes de partícula como novos objetos.

## Evidência, fronteiras e pendências

CI [48456100814](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48456100814) SUCCESS no HEAD `e8838d0ec170e315e3ad1b144489b44d059e0172`; artifact 16359387618 ZIP SHA-256 `25cf3757100b83483e5c9a9870145a0181d0fcab6d94615421bc13db99151846`, interoperability-followup.json SHA-256 `0c557b48f8df78b7913b52df9f31db14d5c8b4c078d7889a0a408920ab07004c`. ZIP/JSON recalculados e digest Actions confrontado; fingerprint publisher confere. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD indicado, bounded_candidate_triage e registry_census. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
