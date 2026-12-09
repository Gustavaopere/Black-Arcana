# Devilish

## Contrato técnico estático — versão 8.9.0

Registry ID: `apotheosis:shield/mob_effect/devilish`; codec `apotheosis:mob_effect`. Artefato e revisão conforme [evidência compartilhada](../../../EVIDENCE-8.9.0-SHEARS-SHIELD-RELEASE-SOURCE.md); JAR físico observado anteriormente, não relido nesta sessão. SHA-256 do JSON: `448dad0f21884c45b335db653ceefd75ad93025efcf91ea91ba919a2d645e39a` (igual às duas versões físicas registradas). Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

BLOCK_ATTACKER: entidade direta LivingEntity, não dono do projétil. Bleeding, CD base 40 ticks, empilhamento com limite 4. BleedingEffect de AA pede hurt(1+A) a cada duração restante divisível por 40; fonte bleeding usa getLastAttacker() da vítima naquele tick, não necessariamente defensor original. Tag bypasses_armor não garante dano efetivo.

Ver cadeia causal, condições, produtores/consumidores, limites de targeting, atribuição e persistência no dossiê acima. Tabelas históricas abaixo continuam aplicáveis aos recursos stock byte-idênticos; não se afirma equivalência integral do bytecode nem de datapacks alterados. Potenciais parâmetros de perks são apenas candidatos observáveis; sem hook mutador validado.

## Registro histórico preservado — versão 8.8.0

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shield/mob_effect/devilish; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:shield. Recurso apothic_attributes:bleeding. Peso 25 qualidade .1; exclusive_set vazio. [devilish.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shield/mob_effect/devilish.json); blob Git SHA-1 `9d3e1d41e690a489c0a81c5b1c210abaae43ead6`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Pipeline LivingShieldBlockEvent conforme dossiê, sem exigir bloqueio confirmado no listener do provider. BLOCK_ATTACKER, stacking true cap 4; alvo é directEntity LivingEntity, não shooter/owner de projétil. [BleedingEffect.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mob_effect/BleedingEffect.java) aplica (1+A) HP solicitados em duration%40==0; tipo apothic_attributes:bleeding; owner do dano periódico é getLastAttacker() da vítima no tick, não necessariamente o defensor que aplicou. Tag stock [bypasses_armor.json](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/resources/data/minecraft/tags/damage_type/bypasses_armor.json) inclui bleeding. Para duração finita sem refresh, floor(D/40) tentativas, não garantia de dano real. Efeito não produz segundo ataque instantâneo.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":100,"amplifier":0,"cooldown":40} | 100/0/40 | 100/0/40 | 100/0/40 | 100/0/40 |
| rare | {"duration":{"min":100,"max":120,"step":20},"amplifier":0,"cooldown":40} | 100/0/40 | 120/0/40 | 120/0/40 | 140/0/40 |
| epic | {"duration":{"min":100,"max":140,"step":20},"amplifier":{"min":0,"max":1,"step":0.125},"cooldown":40} | 100/0/40 | 120/0/40 | 140/1/40 | 180/2/40 |
| mythic | {"duration":{"min":100,"max":140,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":40} | 100/0/40 | 120/0/40 | 140/1/40 | 180/2/40 |

Raridades não listadas inelegíveis. L=2 diagnóstico de domínio persistido, não rolagem normal. 20 ticks = 1 s nominal.
CD, stacking, merge, persistência e gates conforme dossiê. Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
