# Psychic

## Contrato técnico estático — versão 8.9.0

Registry ID: `apotheosis:shield/psychic`; codec `apotheosis:psychic`. Artefato e revisão conforme [evidência compartilhada](../../EVIDENCE-8.9.0-SHEARS-SHIELD-RELEASE-SOURCE.md); JAR físico observado anteriormente, não relido nesta sessão. SHA-256 do JSON: `5aaaa39baaad74eb478e7468b2ba220a3a67c64941ed06c427daf3493326228b` (igual às duas versões físicas registradas). Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

PsychicAffix exige directEntity Projectile e owner LivingEntity. Solicita hurt(amount*m) no owner, Epic .5–.9 e Mythic .6–1.2; novo DamageSource apotheosis:psychic com defensor como fonte, exhaustion .1, scaling never, tags stock IS_MAGIC e BYPASSES_ARMOR. Sem distância/LOS/equipe explícitos; não reflete a entidade projétil, não garante true damage. Retorna amount; sem CD próprio.

Ver cadeia causal, condições, produtores/consumidores, limites de targeting, atribuição e persistência no dossiê acima. Tabelas históricas abaixo continuam aplicáveis aos recursos stock byte-idênticos; não se afirma equivalência integral do bytecode nem de datapacks alterados. Potenciais parâmetros de perks são apenas candidatos observáveis; sem hook mutador validado.

## Registro histórico preservado — versão 8.8.0

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shield/psychic; codec apotheosis:psychic; tipo ability; categorias apotheosis:shield. Recurso apotheosis:psychic. Peso 25 qualidade .1; exclusive_set vazio. [psychic.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shield/psychic.json); blob Git SHA-1 `be786d70499a112ca79959e43ebb2c289cd644c5`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Pipeline LivingShieldBlockEvent conforme dossiê, sem exigir bloqueio confirmado no listener do provider. [PsychicAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/PsychicAffix.java) onShieldBlock(AffixInstance,LivingEntity,DamageSource,float):float exige source.getDirectEntity() instanceof Projectile (não apenas AbstractArrow), owner atual instanceof LivingEntity. Solicita owner.hurt(defender.damageSources().source(Apoth.DamageTypes.PSYCHIC,defender),amount*m), atribuição ao defensor, sem distância, linha de visão, procura de área ou filtro explícito de aliados/self. Tipo [psychic.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/resources/data/apotheosis/damage_type/psychic.json) blob c15b3af3212130821b6b4c077bc7f8dda2cf63e9, exhaustion .1, scaling never, message_id apotheosis:psychic. [bypasses_armor.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/resources/data/minecraft/tags/damage_type/bypasses_armor.json) e [is_magic.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/resources/data/neoforge/tags/damage_type/is_magic.json) incluem psychic; não está nos tags stock Apotheosis bypasses_effects/bypasses_enchantments. Não significa true damage: resistência/proteção, absorção, outros listeners e gates permanecem. Retorna amount inalterado, não consulta resultado de hurt, sem CD/RNG explícitos. Não é reflexão da entidade projétil nem cópia do DamageSource original; fonte criada com defensor como entidade atacante/direta, de modo que o Psychic sozinho não satisfaz seu próprio gate Projectile. Não garantir ausência de proc chains de terceiros. Sem cast/mana extra.

## Parâmetros e escalonamento

Multiplicador m do valor de entrada no evento, não dano líquido.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"min":0.5,"max":0.9} | 0.5 | 0.7 | 0.9 | 1.3 |
| mythic | {"min":0.6,"max":1.2} | 0.6 | 0.9 | 1.2 | 1.8 |

Raridades não listadas inelegíveis. L=2 diagnóstico de domínio persistido, não rolagem normal. 20 ticks = 1 s nominal.
Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
