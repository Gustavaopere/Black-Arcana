# Bison

**Estado:** ⚠️ PARTIAL — raiz funcional independente observada, contrato N2 ainda não certificado.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:bison` @1545–1556 bootstrap284; EntityBison SHA-256 `acad8e7fc65d9a95bdb80b4fc7eee4fae2864fe2714e65d6c301c11c003565fc`.

## Carga e golpe

tick()V Code `e680f318b75549049be68d2eaa1d0596c141000762c7cd1400912753c2f19ef6`, @356–416 servidor: charging e !hasChargedSpeed → seta base MOVEMENT_SPEED .6499999761581421 e flag; fora de charging com flag → base .25 e limpa flag. São overwrites de base, não multiplicador ou restauração de valor anterior. @416–651 target vivo/não nulo e self vivo: LOS → orienta 30/30; d<widthSelf+3 e ANIMATION_ATTACK tick>8, d<widthSelf+1, LOS → d=ATTACK_DAMAGE base, Wolf substitui 2f; launch(target,isCharging), se charging soma 3f e limpa charging; hurt(mobAttack(self),d) bool ignorado. Sem gate upper bound do tick nessa passagem. Se d>=widthSelf+3 e !charging, NO_ANIMATION inicia PREPARE_CHARGE; se PREPARE_CHARGE para navegação e tick>30 seta charging=true. isValidCharging()Z Code `1484423e727563df0986362b113d0dcf1a61a7b93ffc3c6910e578c3d6bb1c8c`: !baby, vivo, chargeCooldown==0 e !água/bubble; não transportar esse gate ao tick sem callsite. doHurtTarget Code `ed1b777ee90ea1c2e3d55725790d34a1bbadda0cf2c51158569a2bc94b6fa2c8` inicia ATTACK somente NO_ANIMATION, sempre true.

launch(Entity,Z)V Code `fb78f81a01573fb05a7d00df3ece44ec2577e29b1ba135a23e5b689ffbf98f30`: exclui self, cast LivingEntity sem guard próprio; a=(180+yaw)*.017453292f, s=float((flag?4:.6f)*(1-KNOCKBACK_RESISTANCE efetivo alvo)); V=self.delta+normalize(sin(a),0,-cos(a))*s; alvo hasImpulse=true, delta=(V.x,flag?1:.5,V.z), onGround=false. Não aplica resistência ao Y. applyKnockbackFromBuffalo Code `95cb6aab475340af8f8893236ee920b20a866f950c3166c970019091e36b6718` chama CommonHooks.onLivingKnockBack, retorna se cancelado, lê strength/ratioX/ratioZ do evento; não equivale ao lançamento anterior. Pendem caller, fórmula dessa segunda rotina, chargeCooldown/AI, atributos e estado. Mana/XP/item não debitados nos corpos de ataque observados. Não duplicar dano, evento ou impulso. Fur/produção de recurso e efeitos ambientais não tratados automaticamente como carga.

## Evidência, fronteiras e pendências

CI [48456100814](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48456100814) SUCCESS no HEAD `e8838d0ec170e315e3ad1b144489b44d059e0172`; artifact 16359387618 ZIP SHA-256 `25cf3757100b83483e5c9a9870145a0181d0fcab6d94615421bc13db99151846`, interoperability-followup.json SHA-256 `0c557b48f8df78b7913b52df9f31db14d5c8b4c078d7889a0a408920ab07004c`. ZIP/JSON recalculados e digest Actions confrontado; fingerprint publisher confere. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output no HEAD indicado, bounded_candidate_triage e registry_census. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
