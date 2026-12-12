# Bug Pheromones

**✅ Contrato técnico estático certificado — publishers 2.1.13 e 2.3.0 (provas separadas) — 05/12/2026.** Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:bug_pheromones`; AMEffectRegistry.<clinit> @146–156; factory lambda$static$7()MobEffect. Implementação `com.github.alexthe666.alexsmobs.effect.EffectBugPheromones`, classfile SHA-256 `6ecbd3970917132c1ea5fdebb14855f56c0db7f49ff33361861dbded11477ac2`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

Categoria BENEFICIAL, cor 7882315. O tick próprio retorna true sem escrever estado; shouldApplyEffectTickThisTick(II)Z retorna duration > 0. A ação funcional ocorre em ServerEvents.onLivingSetTargetEvent(LivingChangeTargetEvent)V: @0–28 requer alvo novo não nulo, produtor Mob e AMCompat.isArthropod(produtor); @31–52 verifica presença do efeito no alvo; @55–71 cancela o evento se getLastHurtByMob() do produtor for diferente do alvo. Retorna imediatamente. Não limpa necessariamente alvo anterior, não impede ataques de todos os insetos, nem concede invulnerabilidade. Amplifier não é consultado nessa condição.

## Parâmetros, targeting e custos

Presença do efeito, alvo do evento, predicado isArthropod e exceção de retaliação são parâmetros materiais. Sem raio, dano, mana ou cooldown próprio. Predicado e tag fechados na seção abaixo.

## Produtores e aquisição

AMEffectRegistry.lambda$static$27 e $28 produzem respectivamente as poções alexsmobs:bug_pheromones (3600 ticks, amplifier 0) e alexsmobs:long_bug_pheromones (9600, amplifier 0); registry de poções @483–509. registerBrewingRecipes0 @464–505: AWKWARD + AMItemRegistry.COCKROACH_WING; @508–541: poção base + REDSTONE. A aplicação do status pelo item/host não equivale a cast.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

ServerEvents.onLivingSetTargetEvent Code SHA-256 9e49088cfc6e1a03008161ebd2a5bde352774dc5d483093c4f7dcb5b05b6095c; applyEffectTick 95ef737cd8a13db65e3eb3c18e8816a5179dcbdf341309522ab00e95d5aae6d2.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Lacuna de targeting fechada na seção abaixo.

static_technical_contract=COMPLETE; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Fechamento N2 — 05/12/2026

Publisher primário 2.1.13 (modlist publicada), alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. A prova anterior 2.3.0 é mantida separadamente.

AMCompat.isArthropod(LivingEntity)Z Code SHA-256 `19209a2af70c8eacadbeb56c348b26751aab360251c3f1ce9cb860e2e0ca7883`, @0–13: getType → builtInRegistryHolder → is(EntityTypeTags.ARTHROPOD). Recurso `data/minecraft/tags/entity_type/arthropod.json`, SHA-256 `1437806fd460e6da35cd520455d12ecec7c970fb6e9edc7a3cfef1b0339f0109`, replace=false: acrescenta centipede_body/head/tail, cockroach, crimson_mosquito, endergrade, fly, leafcutter_ant, lobster, mantis_shrimp, tarantula_hawk, triops e warped_mosco no namespace alexsmobs. Tag vanilla e extensões do pack permanecem autoridade do registry host, não lista exaustiva em runtime.

Classfile do efeito igual nos dois publishers. ServerEvents.onLivingSetTargetEvent Code `9e49088cfc6e1a03008161ebd2a5bde352774dc5d483093c4f7dcb5b05b6095c` e projeção resolvida iguais. AMEffectRegistry e factories verificadas diretamente; onRegisterBrewingRecipes Code `c451f31fe1f67ba574aa711b7dae35744d32bc9332e52bec03d4db669f1c3717`; receitas acima mantidas. ProperBrewingRecipe.isInput antigo Code `44b6776a250c5311b2f707419b344514cc9d1885ce6be7d4b8caef13d81ec99c`, não nulo, mesmo item e componentes. Nenhuma cobrança do próprio efeito.

CI 47596734222 job 145915367503 SUCCESS; artifact 15965670524 ZIP SHA-256 dc779351e07146a3322ef755ea1d792389939a97d9e1036d4c257e326f1aad58; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. Comparado com independent.json 2.3.0 (artifact 15962321343).

Contrato estático individual fechado; universo do provider, QA e hooks não homologados. NO_MUTATION.
