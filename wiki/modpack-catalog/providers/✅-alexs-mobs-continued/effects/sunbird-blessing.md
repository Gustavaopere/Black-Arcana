# Sunbird Blessing

**✅ Contrato técnico estático certificado — publishers 2.1.13 e 2.3.0 (provas separadas) — 05/12/2026.** Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:sunbird_blessing`; AMEffectRegistry.<clinit> @61–72; factory lambda$static$2()MobEffect, boolean false. Implementação `com.github.alexthe666.alexsmobs.effect.EffectSunbird`, classfile SHA-256 `adba89780bc224731e94844a8a48508438a5e05deed7d9f26250d21f265e78e2`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

BENEFICIAL. Classe compartilhada com Curse, mas ID e boolean curse são distintos. Callback duration > 0. Ramo curse=false @101–201 zera fallDistance sempre; quando isFallFlying e XRot < −10°, soma ao vY 0.02 + 0.02×(abs(XRot)/90.0f). Em voo sem essa inclinação não soma. Sem fallFlying, se !onGround, !isCrouching e vY<0, multiplica Y por 0.6 (X/Z intactos). Não altera o ramo curse=true.

## Parâmetros, targeting e custos

Coeficientes fixos por callback, amplifier não lido; sem dano ou custo próprio. Alvo é portador. A redução de queda não é declaração de cancelamento absoluto de dano do host.

## Produtores e aquisição

EntitySunbird.tick @263–385 consulta Player em getScorchArea com alwaysTrue; aplica Blessing 600 ticks, amp 0, somente se não possui Blessing nem Curse. EntitySunbird.hurt @37–78 remove Blessing do atacante LivingEntity quando hurt de super foi aceito; aplica Curse em seguida. Sem poção própria entre 15 factories registradas.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

EntitySunbird.tick Code SHA-256 4bfd7bd060d55cc80211c3eae4512d29e6647f327011f829828983de8a3311c9; hurt 8170fa556247e6a86eb7c48a52fd70875ff45049d72f57ca546b2d21df6fe24e. EffectSunbird.applyEffectTick @101–201.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Lacuna do produtor fechada na seção abaixo.

static_technical_contract=COMPLETE; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Fechamento N2 — 05/12/2026

Publisher primário 2.1.13 (modlist publicada), alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. A prova anterior 2.3.0 é mantida separadamente.

EntitySunbird class SHA-256 `67e1ac63c85a6af0c354c0aafb8ac7fec083b6bf6e26d71c4d735f7f03b749d0` idêntico nos publishers. tick @41–48 separa client-side de servidor, @229–236 condiciona a tickCount % 100 == 0, @263–385 consulta Player na AABB com alwaysTrue. Gate scorching @239–260 independente da concessão; somente sem Blessing e Curse @307–348 solicita 600 ticks amp 0. getScorchArea()AABB Code `01c13e4d8aef8206fc1d4a6239f8d64d8de619c87d46ed47cfa91bc9a8f31606`: getBoundingBox().inflate(15.0,32.0,15.0). Expansão axial da caixa do produtor, não raio esférico, sem teste explícito de LOS. Não refresca instância já presente. hurt @0–113: apenas super.hurt true e DamageSource.getEntity LivingEntity, remove Blessing se presente e solicita Curse 600 ticks amp 0, sem depender de removeEffect aceito. Ramo distinto da seleção ofensiva da Curse.

EffectSunbird class e factory do ramo false iguais. applyEffectTick Code `d40061521345f963aa711f239a88553446fffd52ba04af74418ef32f10a886f4`, @101–201: fallDistance=0; fallFlying com pitch < -10 soma ao eixo Y 0.02d + 0.02d × double(abs(pitch)/90.0f), divisão float; sem fallFlying e somente fora do chão, não crouching, vY<0, multiplica vetor por (1,0.6,1). Alvo portador, nenhuma escala por amplifier. shouldApplyEffectTickThisTick(II)Z Code `48da22d507575dd3e0b196ed94fd77206c87e9fde11bede229c3370029b092ed` duration>0. Sem poção própria ou custo do status. AMCompat.effect resolve holder (Code `570a1db15a6e1106b7830b48459c4692ce15252152adb49eb6cb89356e11548b`).

CI 47596734222 job 145915367503 SUCCESS; artifact 15965670524 ZIP SHA-256 dc779351e07146a3322ef755ea1d792389939a97d9e1036d4c257e326f1aad58; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. Comparado com independent.json 2.3.0 (artifact 15962321343).

Contrato estático individual fechado; universo do provider, QA e hooks não homologados. NO_MUTATION.
