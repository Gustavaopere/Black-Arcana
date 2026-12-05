# Ivy Laced

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte da release pinada e identidade binária SHA-exata previamente observada.**

## Atualização da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:ranged/mob_effect/ivy_laced, codec apotheosis:mob_effect. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0 e Placebo 9.9.4 físicos previamente observados. [Recurso stock na release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/affixes/ranged/mob_effect/ivy_laced.json), blob 368e21e0e01364ecc61c00b833650dce32ba056c, SHA-256 8848bb07d39a1029f82de54ff02ae4daf366c92a7ca13be66cfbaf1424181d17 recomputado nesta sessão sobre o arquivo da fonte atual, idêntico aos membros físicos 8.8.0/8.9.0 anteriormente registrados.

ARROW_TARGET, minecraft:poison, bow/trident, Rare–Mythic, CD40, stacking true cap A5. PoisonStatusEffect I=25>>A; se I<=0 todo tick elegível, senão duração restante %I==0; HP>1 antes de solicitar 1 HP com magic() sem owner explícito. Não garante piso absoluto de 1 HP sob amplificadores externos. D finita e A fixo: floor(D/I) oportunidades se I>0, D se I<=0; cada uma condicionada a HP, imunidades, eventos e i-frames. Sem dano instantâneo independente.

MobEffectAffix.onProjectileImpact(float,LootRarity,Projectile,HitResult,HitResult.Type):void exige ENTITY contra LivingEntity; ARROW_TARGET exige AbstractArrow; ARROW_SELF também owner atual LivingEntity; não exige arma equipada. applyEffect(LivingEntity,LootRarity,float) servidor da receptora, sem RNG adicional; D/A=StepFunction.getInt, CD base default0. CD!=0 consulta AbilityCooldowns.isOnCooldown(receptora,id,CD); B>0 escala max(1,round(B*(1-CDR))), tracker last+effective>=gameTime; CDR vivo da receptora. Stacking=true e status ativo: D'=max(D_atual,D_novo), A'=min(cap,A_atual+1+A_novo), update(candidate) ignora retorno, callOnEffectUpdated(inst,true,null), onEffectStarted(target). Cap do candidato de reaplicação, não primeira aplicação/efeito superior ativo; update pode manter efeito mais forte. Outros casos addEffect(build) sem source explícito, retorno ignorado. CD iniciado mesmo se efeito rejeitado; CD0 não consulta/inicia. active_effects e COOLDOWNS persistem conforme dossiê físico, efeito por ID e CD por afixo/receptora. Sem área, alcance, mana ou cast adicional próprios.

Nível L inicial nextFloat, persistido [0,2]; StepFunction float32 N=round((max-min)/step), m=min+int(N*(L+0.5/N))*step, default .01; getInt trunca. Tabelas históricas de D/A/CD e raridade aplicáveis por igualdade byte-exata do recurso; L=2 extrapolação, não rolagem normal. Custos nativos de ataque/munição permanecem. Dossiê [fonte correspondente e evidências](../../../EVIDENCE-8.9.0-RANGED-RELEASE-SOURCE-EFFECTS.md), [delta físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Sem QA física, sem nova leitura dos corpos binários específicos nesta sessão, sem garantia de paridade fonte/JAR completa. Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, não SHA_EXACT_BINARY_BEHAVIOR. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Registro histórico preservado — versão 8.8.0

Em divergência prevalece a seção atual. Referências de host são espelho Yarn pinado e patches NeoForge, não fonte oficial Mojang.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/mob_effect/ivy_laced; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:bow, apotheosis:trident. Efeito/encantamento minecraft:poison. Peso 25, qualidade 0.1; exclusive_set vazio. [ivy_laced.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/mob_effect/ivy_laced.json); blob Git SHA-1 `368e21e0e01364ecc61c00b833650dce32ba056c`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Dispatch de impacto e snapshot descritos no dossiê compartilhado. Efeito sem RNG adicional; cooldown/duração e merge conforme rota comum. ARROW_TARGET, stacking true cap 5. [PoisonStatusEffect.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/PoisonStatusEffect.java) intervalo I=25 >> A; se I<=0 todo tick, senão duração restante %I==0. Se HP>1 solicita 1 HP de magic() sem owner explícito; gate não garante piso absoluto de 1 HP sob amplificadores externos. Imunidades/merge/events do host permanecem. Dano periódico distinto de flecha, sem AOE/projétil próprio.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| rare | {"duration":{"min":100,"max":160,"step":20},"amplifier":0,"cooldown":40} | 100/0/40 | 140/0/40 | 160/0/40 | 220/0/40 |
| epic | {"duration":{"min":100,"max":160,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":40} | 100/0/40 | 140/0/40 | 160/1/40 | 220/2/40 |
| mythic | {"duration":{"min":100,"max":200,"step":20},"amplifier":{"min":0,"max":2,"step":0.25},"cooldown":40} | 100/0/40 | 160/1/40 | 200/2/40 | 300/4/40 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem mana, desgaste ou consumo adicional da aplicação; owner/target, persistência e CD conforme dossiê. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
