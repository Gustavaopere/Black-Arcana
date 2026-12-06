# Oiled

**✅ Contrato técnico estático certificado — publisher 2.3.0 — 05/12/2026.** Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:oiled`; AMEffectRegistry.<clinit> @112–123; factory lambda$static$5()MobEffect. Implementação `com.github.alexthe666.alexsmobs.effect.EffectOiled`, classfile SHA-256 `bcd5dd8013d75eb11d54e1d0fae7b58a008ddd914b786be97bbb54170720ef2b`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

BENEFICIAL. shouldApplyEffectTickThisTick(II)Z retorna duration > 0. applyEffectTick(LivingEntity,I)Z @0–64 só altera alvo quando isInWaterRainOrBubble. Se !isShiftKeyDown, pede vY += 0.1; se shift, zera fallDistance, sem somar impulso. Após qualquer ramo, se !onGround, multiplica o vetor corrente por (1,0.9,1). Retorna true. Não é velocidade terminal nem garantia de flutuação.

## Parâmetros, targeting e custos

Para entidade fora do chão e sem shift, vY' = 0.9 × (vY + 0.1); com shift, vY' = 0.9 × vY e fallDistance=0. No chão, sem amortecimento; fora de água/chuva/bolhas, não há escrita. X/Z preservados. Amplifier não lido; sem dano, AOE ou seleção autônoma.

## Produtores e aquisição

ItemFishOil.finishUsingItem(ItemStack,Level,LivingEntity)ItemStack chama super @4; quando AMConfig.fishOilMeme é true, @8–43 solicita OILED ao consumidor por 1200 ticks, amplifier 0, descarta resultado. O método aciona critério/estatística para ServerPlayer e retorna garrafa vazia se stack esvaziado. Valor implantado da config não verificado; não assumir gate habilitado. Não há custo próprio do status; custo/consumo de Fish Oil é do item/host.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

applyEffectTick Code SHA-256 12ee23bfb235cbdeb45f45d2da1aba6434d5088c867b3726b4d5ae5e4aeb5b96; ItemFishOil.finishUsingItem ec7c0e07d91d4ca66e4540af6397bef471d71e68bb279169a800248a9291b775; shouldApplyEffectTickThisTick 48da22d507575dd3e0b196ed94fd77206c87e9fde11bede229c3370029b092ed.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Parâmetros do callback e gate do produtor comprovados. Config implantada, aceitação da aplicação, ordem com física vanilla e resultado em multiplayer permanecem não testados.

static_technical_contract=COMPLETE; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
