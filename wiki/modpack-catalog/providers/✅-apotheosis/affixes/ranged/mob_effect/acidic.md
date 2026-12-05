# Acidic

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte da release pinada e identidade binária SHA-exata previamente observada.**

## Atualização da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:ranged/mob_effect/acidic, codec apotheosis:mob_effect. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0 e Placebo 9.9.4 físicos previamente observados. [Recurso stock na release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/affixes/ranged/mob_effect/acidic.json), blob 3009e45ff07c1e8f6210739c71ad02ff774b7d6a, SHA-256 ebbfc0e08d018fc3f1fe47e081c5c4ccc7b060c8d84530748d19cf63b9e1fec4 recomputado nesta sessão sobre o arquivo da fonte atual, idêntico aos membros físicos 8.8.0/8.9.0 anteriormente registrados.

ARROW_TARGET, apothic_attributes:sundering; bow, Mythic Pinnacle peso20 quality .75, D80–160 passo20, A0, CD40; stacking true cap A4. Candidato A=min(4,A_atual+1), D=max(D_atual,D_novo). SunderingEffect sem tick próprio; AA LivingEntityMixin getDamageAfterMagicAbsorb redireciona hasEffect/getAmplifier/Math.max: para D após armadura e R amplificador Resistance (-1 ausente), adiciona .2*D*(A+1) à parcela D*(1-.2*(R+1)), sem bypasses effects/resistance. DamageContainer.newDamage recebe bruto quando >= valor corrente; Math.max com zero, mitigação posterior permanece. Ao contrário do pós-ataque Caustic, impacto pode aplicar antes da liquidação da própria flecha; não garantia de aceitação ou amplificação universal.

MobEffectAffix.onProjectileImpact(float,LootRarity,Projectile,HitResult,HitResult.Type):void exige ENTITY contra LivingEntity; ARROW_TARGET exige AbstractArrow; ARROW_SELF também owner atual LivingEntity; não exige arma equipada. applyEffect(LivingEntity,LootRarity,float) servidor da receptora, sem RNG adicional; D/A=StepFunction.getInt, CD base default0. CD!=0 consulta AbilityCooldowns.isOnCooldown(receptora,id,CD); B>0 escala max(1,round(B*(1-CDR))), tracker last+effective>=gameTime; CDR vivo da receptora. Stacking=true e status ativo: D'=max(D_atual,D_novo), A'=min(cap,A_atual+1+A_novo), update(candidate) ignora retorno, callOnEffectUpdated(inst,true,null), onEffectStarted(target). Cap do candidato de reaplicação, não primeira aplicação/efeito superior ativo; update pode manter efeito mais forte. Outros casos addEffect(build) sem source explícito, retorno ignorado. CD iniciado mesmo se efeito rejeitado; CD0 não consulta/inicia. active_effects e COOLDOWNS persistem conforme dossiê físico, efeito por ID e CD por afixo/receptora. Sem área, alcance, mana ou cast adicional próprios.

Nível L inicial nextFloat, persistido [0,2]; StepFunction float32 N=round((max-min)/step), m=min+int(N*(L+0.5/N))*step, default .01; getInt trunca. Tabelas históricas de D/A/CD e raridade aplicáveis por igualdade byte-exata do recurso; L=2 extrapolação, não rolagem normal. Custos nativos de ataque/munição permanecem. Dossiê [fonte correspondente e evidências](../../../EVIDENCE-8.9.0-RANGED-RELEASE-SOURCE-EFFECTS.md), [delta físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Sem QA física, sem nova leitura dos corpos binários específicos nesta sessão, sem garantia de paridade fonte/JAR completa. Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, não SHA_EXACT_BINARY_BEHAVIOR. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Registro histórico preservado — versão 8.8.0

Em divergência prevalece a seção atual. Referências de host são espelho Yarn pinado e patches NeoForge, não fonte oficial Mojang.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:ranged/mob_effect/acidic; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:bow. Efeito/encantamento apothic_attributes:sundering. Peso Pinnacle 20, qualidade 0.75; exclusive_set vazio. [acidic.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/ranged/mob_effect/acidic.json); blob Git SHA-1 `3009e45ff07c1e8f6210739c71ad02ff774b7d6a`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f, Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../RANGED-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Dispatch de impacto e snapshot descritos no dossiê compartilhado. Efeito sem RNG adicional; cooldown/duração e merge conforme rota comum. ARROW_TARGET, stacking true cap 4. Mesmo consumer comprovado em [Caustic](../../melee/mob_effect/caustic.md): [LivingEntityMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.java) adiciona D*0.2*(A+1) ao valor bruto de resistência, com A zero-based, D após armor; ramo exige ausência de bypass efeitos/resistência. Atualização do damage container e mitigação posteriores conforme dossiê Melee. Não confundir com dano direto ou amplificação universal. Peso apenas Pinnacle 20, qualidade 0.75.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| mythic | {"duration":{"min":80,"max":160,"step":20},"amplifier":0,"cooldown":40} | 80/0/40 | 120/0/40 | 160/0/40 | 240/0/40 |

Raridades não listadas inelegíveis. L=2 extrapolação do domínio persistido, não geração normal. 20 ticks = 1 s nominal a 20 TPS. Sem mana, desgaste ou consumo adicional da aplicação; owner/target, persistência e CD conforme dossiê. Sem alcance fixo ou cast adicional próprio; aquisição e custos de uso permanecem nativos.

## Integração e validação

Escopo estático stock e dependências pinadas, não confirmação binária ou execução física. Não duplicar autoridade do provider, dano, consumo, aplicação ou atribuição. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../RANGED-AFFIXES-8.8.0.md).
