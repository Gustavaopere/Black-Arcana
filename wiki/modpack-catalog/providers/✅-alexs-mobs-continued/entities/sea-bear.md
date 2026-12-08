# Sea Bear

**Estado:** ⚠️ PARTIAL — mecânica independente confirmada; N2 pendente.

## Identidade, comportamento e escopo

Registry EntitySeaBear, alexsmobs:sea_bear, AMEntityRegistry.<clinit> @1596–1607. ServerEvents.onLivingUpdate @624–991: servidor, HEAD sombrero, AlexsMobs.isAprilFools(), água/bolhas, sorteio 1/245 por callback elegível e !EntitySeaBear.isMobSafe. Consulta AABB.inflate(32,32,32), retarget Sea Bears encontrados; se lista vazia, tenta criar entidade, procura posições por 15 iterações, pede addFreshEntity com alvo wearer; ignora retorno. Sem garantia de spawn nem probabilidade por segundo. Faltam gate isAprilFools/config, isMobSafe, regras de ataque/círculo, parâmetros de entidade e aquisição; ramo condicional, não contar como magia estrita.

## Evidência

Artifact 16003330039, CI 47685366215/job 146195559160 SUCCESS, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6. ServerEvents class SHA-256 4f13bb5d1a6cadf465a549e674c9899a059986a5bbf5555cef3809eed954e634, onLivingUpdate(Lnet/minecraft/world/entity/LivingEntity;)V Code 293b65fb2b1451ce836cfc32df767e70570585669da95b6659f52efa36536207, 446 instruções retidas integralmente.

CI [47958176159](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47958176159), SUCCESS no HEAD c8f39c78911596980193cb7613661e11af091e64; artifact 16122608189, ZIP SHA-256 24816380e75dab51e3859ab8f9959170af95eddd25bde85cf00ca2f24bd31c42, interoperability-followup.json SHA-256 58bb2313840424cf05f6dbe55acd652557460fbcf60f93e2cf9ad67cbe770cc8; host 16123428326, ZIP SHA-256 603ae9fe7aa55c39d1e483a425f00da0a24deb8786f694d2171716d2a437460f, host-followup.json SHA-256 d900775a8de16c2c13f7b7cb256972d7a2b7bd08a559e04e9a196f385e1cb917. ZIP e JSON recalculados; publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8, host NeoForge 21.1.250. Reprodução --interoperability-followup-output / --host-followup-output.

Artifact 11202548934, CI 36949047824 SUCCESS, ZIP SHA-256 e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d; javap-all-item-bytecode.txt SHA-256 16261dfe7463a42a9c3d98cdecbca16fb3129cf46db8b3198e006c760f500a07; recipes-json.txt SHA-256 311985e03f41e5d5c2b3a01629f2d09c25e32f88c9e245bca355a64e3.

Publisher 2.1.13; modlist #21 reconfirmada no sibling main ecd06822eb24521b58282b789912d890b7cf9605. NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED; universo aberto.
