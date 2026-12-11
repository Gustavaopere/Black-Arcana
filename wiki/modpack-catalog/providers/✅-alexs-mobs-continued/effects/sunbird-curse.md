# Sunbird Curse

**✅ Contrato técnico estático N2 certificado — publisher primário 2.1.13.** Evidência histórica 2.3.0 preservada. Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:sunbird_curse`; AMEffectRegistry.<clinit> @78–89; factory lambda$static$3()MobEffect, boolean true. Implementação `com.github.alexthe666.alexsmobs.effect.EffectSunbird`, classfile SHA-256 `adba89780bc224731e94844a8a48508438a5e05deed7d9f26250d21f265e78e2`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

HARMFUL, ID separado de Blessing. Callback duration > 0. Em curse=true, @7–25 solicita stopFallFlying apenas para Player em fallFlying. @28–95 soma vY −0.20000000298023224 se fora do chão e (não Player OU Player que não está simultaneamente creative e abilities.flying). Não aplica o ramo positivo; amplifier não é lido.

## Parâmetros, targeting e custos

Aceleração por callback e gate de queda são observáveis; não são velocidade final ou dano garantido. Sem dano direto, mana, cooldown próprio ou AOE interna. Vítima é portador; não há owner armazenado.

## Produtores e aquisição

EntitySunbird.hurt @0–109 após super.hurt true, se source.getEntity é LivingEntity, remove Blessing se presente, aplica Curse 600 ticks amp 0. EntitySunbird.tick @704–783 percorre getScorchingMobs, solicita igniteForSeconds(4); em Phantom aplica Curse 200 ticks amp 0. O fogo é ação do produtor, não dano interno do status.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

EntitySunbird.hurt Code SHA-256 8170fa556247e6a86eb7c48a52fd70875ff45049d72f57ca546b2d21df6fe24e; tick 4bfd7bd060d55cc80211c3eae4512d29e6647f327011f829828983de8a3311c9. EffectSunbird.applyEffectTick @0–98.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Lacuna histórica 2.3.0 (ver fechamento 2.1.13 abaixo): faltavam seleção/alcance de getScorchingMobs e gate de cadência de scorch. Não inferir que toda entidade próxima recebe Curse.

static_technical_contract=COMPLETE_PERK_READY; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=COMPLETE_PERK_READY; provider_universe_closed=false.

## Complemento causal primário 2.1.13 — 06/12/2026 (ainda parcial)

Publisher primário documentado pela modlist: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Prova histórica 2.3.0 preservada separadamente; não representa nova verificação física.

EffectSunbird class SHA-256 adba89780bc224731e94844a8a48508438a5e05deed7d9f26250d21f265e78e2; applyEffectTick Code d40061521345f963aa711f239a88553446fffd52ba04af74418ef32f10a886f4. EntitySunbird class SHA-256 67e1ac63c85a6af0c354c0aafb8ac7fec083b6bf6e26d71c4d735f7f03b749d0. hurt(DamageSource,F)Z Code 8170fa556247e6a86eb7c48a52fd70875ff45049d72f57ca546b2d21df6fe24e @0–113 prova produtor por atacante LivingEntity após super.hurt true, com tentativa de remoção do Blessing e Curse 600 ticks amp0 independentemente do resultado da remoção.

getScorchArea()AABB Code 01c13e4d8aef8206fc1d4a6239f8d64d8de619c87d46ed47cfa91bc9a8f31606 retorna getBoundingBox().inflate(15.0,32.0,15.0), AABB axial, não esfera. getScorchingMobs()List Code f65c8dc7d2d2301f24415795dc64a3b70611a8d4562986e503d759839357184e consulta Level.getEntitiesOfClass(LivingEntity.class, área, SCORCH_PRED). <clinit> @0–7 inicializa SCORCH_PRED com EntitySunbird$1. tick()V Code 4bfd7bd060d55cc80211c3eae4512d29e6647f327011f829828983de8a3311c9 @601–653 incrementa scorchProgress até 20 quando isScorching, decrementa até 0 caso contrário. @653–675 exige isScorching, progress==20 e servidor. fullScorchTime>30 desativa scorching; caso contrário, modulo 5==0 consulta lista, solicita 4s de fogo e, somente Phantom, Curse 200 ticks amp0; retorno addEffect ignorado. @787–805 incrementa fullScorchTime no ramo e zera no alternativo. O fogo é comportamento do produtor, não dano interno do efeito. O predicado inicializado em EntitySunbird$1 não foi projetado nos relatórios atuais; não inferir que toda LivingEntity da caixa é selecionada.

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.

Lacuna histórica, superada no fechamento abaixo: corpo EntitySunbird$1.test e gates materiais de ativação scorching; conservar PARTIAL e NO_MUTATION, sem nova raiz.


## Evidência residual 2.1.13 — 06/12/2026

Publisher primário 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; sem nova confirmação física.

EntitySunbird$1 class SHA-256 56249f487b59903cbd7e85efe35d46df9d9df2e74ff34f8a82d7aa2b97bb401a; apply(Entity)Z Code 0a70707627bf4a7e221549891ff02feefa36d51432e3e3d08e1ba067196b0ba2 retorna alive && EntityType.builtInRegistryHolder().is(AMTagRegistry.SUNBIRD_SCORCH_TARGETS). Resource data/alexsmobs/tags/entity_type/sunbird_scorch_targets.json SHA-256 515ad14808242f8e6b0dac37733afef81dae259fd198283e0401f0d0d473be51; relatório retém hash mas não valores, não inferir membros. tick @41–48 separa cliente; servidor @229–263 tickCount%100==0, !isScorching e lista não vazia seta scorching=true. @263–382 players na mesma AABB sem Blessing e sem Curse recebem Blessing 600 amp0; não é produtor de Curse. Ramo 653–805 já documentado. Curse aplica stopFallFlying para Player, mesmo creative, e deltaY negativo com gate anterior; sem dano próprio, amp ignorado. A lacuna do conteúdo da tag publisher foi superada por equivalência SHA-exata de recurso, conforme fechamento abaixo.

CI 47713944491 no HEAD c479365f481684eea3c1b025b5ea512a9613e926: jobs 146285763329 e 146285763590 SUCCESS; artifact 16015359633 ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61, residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; artifact 16016359009 ZIP SHA-256 19df3e951319902eb9b37b3952c069d6f0aa358aa57e5135aa55c6f549465f82, host-residual.json SHA-256 b1018baea1c466ad700fa2ef55177c405458ff6007af5ad2b38c37406ef6b7a6. ZIP e JSON recalculados. Reproduzir docs/qa/alexsmobs_230_differential.py --residual-output ou --host-residual-output com os pins registrados no workflow existente. Evidência anterior primária old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee.

## Fechamento N2 — tag publisher recuperada por correspondência SHA-exata

**identity:** alexsmobs:sunbird_curse, registry MobEffect, AMEffectRegistry 2.1.13 class caa7c7ec0234e7f7321fdaf5bdfc557498a434662d5fccf2ed5dfe15b5bac6f1 <clinit> @78–89 factory lambda$static$3()MobEffect passa true ao EffectSunbird.<init>(Z)V; class adba89780bc224731e94844a8a48508438a5e05deed7d9f26250d21f265e78e2, HARMFUL, cor 16771769, descrição alexsmobs.potion.sunbird_curse, separado de Blessing.

**behavior:** EffectSunbird.applyEffectTick(LivingEntity,I)Z Code d40061521345f963aa711f239a88553446fffd52ba04af74418ef32f10a886f4 @0–98: curse=true, se Player fallFlying chama stopFallFlying; depois se fora do chão e não (Player creative E abilities.flying) soma −0.20000000298023224 à componente Y do delta; sem dano direto, amplifier não lido. shouldApplyEffectTickThisTick(II)Z Code 48da22d507575dd3e0b196ed94fd77206c87e9fde11bede229c3370029b092ed duration>0. Não equivale a velocidade final ou dano de queda garantido.

**parameters:** EntitySunbird.hurt(DamageSource,F)Z Code 8170fa556247e6a86eb7c48a52fd70875ff45049d72f57ca546b2d21df6fe24e após super.hurt true e source.getEntity LivingEntity solicita remoção Blessing e Curse 600t amp0; tick()V Code 4bfd7bd060d55cc80211c3eae4512d29e6647f327011f829828983de8a3311c9: servidor tickCount%100==0, !scorching e lista não vazia inicia scorching; progress sobe até20, desce até0; quando servidor, scorching e progress==20, fullScorchTime>30 desativa, senão fullScorchTime%5==0 consulta lista, solicita fogo4s e Curse200t amp0 apenas Phantom, incrementa contador; fora desse ramo zera fullScorchTime. Duração nominal 30s/10s a20 TPS. Fogo é ação do produtor, não dano interno do efeito.

**targeting:** getScorchArea()AABB Code 01c13e4d8aef8206fc1d4a6239f8d64d8de619c87d46ed47cfa91bc9a8f31606 usa inflate(15,32,15); getScorchingMobs()List Code f65c8dc7d2d2301f24415795dc64a3b70611a8d4562986e503d759839357184e usa LivingEntity.class, AABB e SCORCH_PRED; EntitySunbird$1.apply(Entity)Z Code 0a70707627bf4a7e221549891ff02feefa36d51432e3e3d08e1ba067196b0ba2 exige alive e tag SUNBIRD_SCORCH_TARGETS. Recurso publisher SHA-exato replace=false contém #minecraft:skeletons, minecraft:zombie/husk/drowned/phantom/wither/warden, alexsmobs:soul_vulture/skelewag. Phantom consta diretamente; a composição da tag em jogo pode variar. Não confundir AABB com esfera ou os demais membros com portadores de Curse. O produtor por hurt não usa filtro de tag.

**costs:** Sem mana, custo de item, carga ou cooldown autônomo do MobEffect; cadência do produtor é estado do Sunbird, não do alvo. Não duplicar fogo, status ou remoção. A aplicação e substituição do efeito dependem do host.

**integration:** Pontos observáveis: parâmetros de MobEffectInstance em hurt/tick, classe predicado e tag, deltaY/stopFallFlying no efeito. Estado curse pertence à implementação do efeito; progress e fullScorchTime ao produtor. O alvo do status é o portador; sem caster/owner explícito no MobEffect. Não presumir aceitação, configuração implantada, duração efetiva ou alterações de tags por datapacks. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; escopo N2 do status, não IA integral do mob.

**validation:** Artefato publisher 2.1.13 (27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8). CI 47598868027 artifact 15967068079: old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b, remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; CI 47713944491 job 146285763329 SUCCESS, artifact 16015359633: residual.json d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd. Reutilização dos arquivos e hashes recalculados. Tag oficial em Codx-org/AlexsMobsContinued@e0dda181b999b3df09c4a4f7fd41e55f1b621ed8, blob 2a64d2830eea6bcea3e8eef80c2825cae168d3ad, conteúdo UTF-8 LF sem newline terminal, 268 bytes, SHA-256 515ad14808242f8e6b0dac37733afef81dae259fd198283e0401f0d0d473be51, igual ao resource_hashes do JAR. Correspondência comprovada somente desse recurso, não do restante da versão-fonte. Reproduzir coletor existente --old-independent-output, --remaining-output, --residual-output e hash do blob.

[Blob oficial da tag](https://github.com/Codx-org/AlexsMobsContinued/blob/e0dda181b999b3df09c4a4f7fd41e55f1b621ed8/src/main/resources/data/alexsmobs/tags/entity_types/sunbird_scorch_targets.json). Comprovação por `sha256` dos 268 bytes e `git hash-object` do mesmo conteúdo; arquivo no JAR usa `entity_type` singular, caminho no fonte usa `entity_types` plural. O hash é idêntico; nenhuma outra correspondência de fonte presumida. Valores descritos acima são conteúdo do publisher, não estado ativo de tags em um mundo.
