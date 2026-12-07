# Dragon Warrior Echoing Strikes

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico parcial**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.DragonWarriorPetEntity.tick()V`.

A cada 5 ticks (@97–102), consulta ECHOING_STRIKES próprio. Ausente: solicita efeito 500 ticks, amplificador 0, flags false/false/false. Presente com duração D < 500: solicita 500-D; D >= 500 não solicita. Retorno addEffect descartado (@106–188). Não há gate de lado explícito nesse trecho.

## Parâmetros, custos, targeting e integração

Sem mana ou item explícito. A duração solicitada não é garantia de renovação cumulativa. Falta consumidor do efeito do Iron’s, fórmula de dano adicional e semântica de merge; não promover a contrato completo.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `0caee62f1146c91db9519150cbfc700c4d9d1072c9c85df92b5d8b1b52404c97`; corpo JVM SHA-256 `fd2104a0e19b1a53d69bdf9c09f72699c75e5ac83559aae24a58b5757378694b`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.

## Consumidor host — replay 47891099803

EchoingStrikesEffect.onEffectStarted(LivingEntity,I)V (`b3ad8187f04c5ac4481c1ae90d5a5c4a42d9175847abf002c62209f6030f618a`) inicializa hitCount=1; onEffectRemoved (`cec613f8ff811206309dd89a36bdc012356d4b557efa9a173a647817b09b7ba3`) remove dados. createEcho(LivingDamageEvent$Post)V (`066be1558e135b6b265795ebfa294da8f628a7244417d413abe03da2e528c291`) exige source LivingEntity, directEntity igual ao atacante ou AbstractArrow, exclui SpellDamageSource, efeito presente e hits restantes; se sem hits remove efeito. Dano solicitado ao eco = getNewDamage×0,05×(amplifier+1)×spell.getEntityPowerMultiplier(attacker), ou multiplicador de potência 1 se entidade nula (getDamageModifier, `24ea368481b1134fcedc7440dafa81702c6b57025f7b73850049f34437621ace`). Direct cria EchoingSword com radius=2, senão EchoingArrowProjectile; ambos setHomingTarget(vítima), setDamage, setOwner(atacante), addFreshEntity sem conferir retorno; decrementHit e remove efeito quando esgotado. Falta selar EchoingStrikesData, registro de eventos e impactos/lifecycle dos dois projéteis; não declarar dano efetivo ou renovação cumulativa. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135).


## Contador e aplicação dos impactos — replay 47891099803

`io/redspace/ironsspellbooks/effect/EchoingStrikesData` (classe SHA-256 68e471867d87aa8227474e97eb8762208c66c6ff5ff37e1fc113fc777672ece3): hasHitsRemaining()Z (10418f07b1e58b82c4eaa2de26e5f871e644b1f8627353580bd89cd297168ca6) exige hitCount>0; decrementHit()V (a7da2ea4791031c0b173f247cecc34932aa17f6cbabc178011fdcb851e162d4f) reduz em 1 somente quando positivo. get(LivingEntity) (dd42f507bd09d20ad4ca3114f3939e89a57da3fb898a21c7f9d88f33e7e355c2) e remove (fa086f18d4478fb4c1585044f55dbce1baf707ebf2ec7d60907ddf0697722452) operam attachment ECHOING_STRIKES_DATA. Não inferir persistência em disco.

EchoingSword.performHit()V (ddff53440030a7dc19728dd2028decb42f92f51abf3090028ba7cd679025fd59): após gate de servidor, centro do impacto = posição + 2×normalize(lastHomingPos−posição); AABB de dimensão 2R por eixo inflada 1, R=explosionRadius. @246–292 exige distância² do alvo ao centro <R², canHitEntity e LOS entre posição do eco e centro da hitbox. @295–322 solicita damage×clamp(1−distância²/R²+0,4000000059604645,0,1); @325–357 zera invulnerableTime e chama DamageSources.applyDamage com SpellDamageSource ECHOING_STRIKES_SPELL, entidade direta eco e owner do eco; boolean descartado. R=2 no produtor createEcho. EchoingArrowProjectile.onHitEntity(EntityHitResult)V (6f9708da8e839e1877e48fec07f7caf6436669f71b82b1a77ec0547a48c2b84d): zera invulnerableTime, se UUID não constar de victims solicita damage integral via mesmo spell e owner, registra UUID (independente do retorno de applyDamage), depois consumeEntityImpact(hit,true). Não computar dano efetivo nem contar o eco como novo cast. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135). Restam registro efetivo do evento, cadeia de canHitEntity/homing/lifecycle e merge/refresh; permanece parcial.

## Registro efetivo — replay 47897813014

`EchoingStrikesEffect` SHA-256 `6b7efab505f9fc003f1a10b8baaf7df2af4f2e550b44715e7e8a4eb5327d48e4`: metadados confirmam EventBusSubscriber e SubscribeEvent em createEcho(LivingDamageEvent.Post). Os projéteis estendem respectivamente AbstractMagicProjectile e MagicArrowProjectile. Ainda falta delimitar o consumidor herdado e merge/refresh. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251).
