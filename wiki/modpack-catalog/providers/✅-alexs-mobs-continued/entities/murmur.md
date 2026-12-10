# Murmur

**Estado:** ⚠️ PARTIAL — raiz funcional independente observada, contrato N2 ainda não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:murmur` @1834–1845 bootstrap301; murmur_head @1851–1862 bootstrap302; EntityMurmurHead SHA-256 `0075c566ce9a0c99ed07d6b8e00f850a723eff10ce2f500db53c7b1e594b5713`.

## Cabeça extensível, autoridade e encaminhamento de dano

A cabeça é componente da raiz Murmur, não segunda invocação. EntityMurmurHead.tick()V Code `6f7cacbe88c4a8c60546f5cc77952bcaf4ad1365afcef043e63cb1177dfc411f` @106–419 servidor, getBody EntityMurmur: grava BODY_ID; se isPulledIn e body vivo, P=body.getNeckBottom(1)+(0,.550000011920929,0). Distância |P−head|<1 → setPos(P), noPhysics=false; senão noPhysics=true e delta=normalize(P−head)*(.3f se alvo vivo/não nulo senão .15f). Copia body yaw; fora de pulledIn limpa noPhysics. Se alvo da cabeça vivo e body.canAttack(alvo), propaga ao corpo; se vivo mas gate false, limpa ambos. Se alvo da cabeça nulo/morto, alvo do corpo vivo e head.canAttack, propaga à cabeça. Body removido → discard; body não resolvido e tickCount>20 → discard servidor. Não afirmar teleporte seguro ou que noPhysics equivale à permissão para atravessar blocos externamente.

EntityMurmurHead.hurt(DamageSource,F)Z Code `5ce283c70a3a2b3f644a5368f679ed1097f31cf62bf216d55c7a414c9fc91951`: consulta getBody e AMCompat.isInvulnerableTo; invulnerável → false; corpo não nulo → solicita AMCompat.hurt(body,source,amount*.5f), true retorna true imediatamente; senão Monster.hurt(source,amount) na cabeça. Não somar automaticamente metade e dano integral, nem duplicar loot. Pendem helper null/invulnerability, identidade/hash do corpo, produtor createHead, seleção de alvo, AI de extensão/mordida e NBT. Nenhum mana/XP/item debitado nesses corpos. Não tratar o pescoço como vários poderes, nem certificar ataque só pelo retorno da cabeça.

## Evidência, fronteiras e pendências

CI [48456100814](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48456100814) SUCCESS no HEAD `e8838d0ec170e315e3ad1b144489b44d059e0172`; artifact 16359387618 ZIP SHA-256 `25cf3757100b83483e5c9a9870145a0181d0fcab6d94615421bc13db99151846`, interoperability-followup.json SHA-256 `0c557b48f8df78b7913b52df9f31db14d5c8b4c078d7889a0a408920ab07004c`. ZIP/JSON recalculados e digest Actions confrontado; fingerprint publisher confere. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD indicado, bounded_candidate_triage e registry_census. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
