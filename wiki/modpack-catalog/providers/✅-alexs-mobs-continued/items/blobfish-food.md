# Blobfish Food

**Estado:** ⚠️ PARTIAL — contrato técnico estático N2 ainda não certificado; NO_MUTATION.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, NeoForge 1.21.1; JAR `alexsmobs-2.1.13-neoforge+1.21.1.jar`, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes; modlist #021, sem nova inspeção física. AMItemRegistry class SHA-256 `739e00a4421a01af6e85d44885c708c618ba5e7ce6ccafd55e749e5b3a293b40`, <clinit> Code `4dc3e8f5633bf7c1ec4651822f3b62b73a3594673826389a10c6f9239a855eb4`. Registro de **item** `alexsmobs:blobfish` @1212–1223, factory lambda$static$41 Code `512af8b4b37f375289b8a00c78f54a8e0fe49c7aff4d3642ed101a971c7d42b1`. Distinto da [entidade Blobfish](../entities/blobfish.md).

## Ativação, efeitos, parâmetros e custos

Factory instancia Item(Properties) com FoodProperties nutrition(3), saturationModifier(0.4f), effect(new MobEffectInstance(MobEffects.POISON,120,0),1.0f). O efeito é Poison vanilla; não catalogar uma segunda identidade de efeito do provider. Probabilidade declarada de efeito 1.0, duração 120 ticks, amplificador 0, não afirma aceitação por consumidor imune. Não há efeito customizado, mana ou cooldown próprio no factory. Alvo pretendido é consumidor do alimento, não entidade mob blobfish. Confirmar uso e liquidação stock no host antes de certificar targeting/custo efetivo; ausência de alwaysEdible no factory não demonstra por si só todos os gates de uso.

## Boundary e validação

Não aplicar Poison duas vezes, não consumir stack por hook paralelo. Falta corpo stock de uso, término de consumo, aplicação de FoodProperties e resultado do addEffect. Hook NOT_VERIFIED, QA NOT_TESTED, NO_MUTATION. CI [48694682816](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48694682816) SUCCESS no HEAD `c1013f613b07b1793ea5bfcd4d7e86fa094599b8`; artifact 16476939385, ZIP SHA-256 `0ea19be724ebf055608ccc14f4f52d269470d4bf5b02c4eb8335575868fb65b4`, interoperability-followup.json SHA-256 `29a45a9a2d58a11636cb64dc49fbd91469318726b8a4f0d66a0d658087fbdcf3`; ambos recalculados. Grupo `final_registry_disposition`, registry_census. Artifact histórico 11202548934, CI 36949047824, ZIP SHA-256 `e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d`, javap-all-item-bytecode.txt SHA-256 `16261dfe7463a42a9c3d98cdecbca16fb3129cf46db8b3198e006c760f500a07`, mesmo publisher SHA-exato. Reproduzir docs/qa/alexsmobs_230_differential.py, grupo residual_item_boundaries e host-followup.
