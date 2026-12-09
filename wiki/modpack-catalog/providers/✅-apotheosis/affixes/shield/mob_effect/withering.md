# Withering

## Contrato técnico estático — versão 8.9.0

Registry ID: `apotheosis:shield/mob_effect/withering`; codec `apotheosis:mob_effect`. Artefato e revisão conforme [evidência compartilhada](../../../EVIDENCE-8.9.0-SHEARS-SHIELD-RELEASE-SOURCE.md); JAR físico observado anteriormente, não relido nesta sessão. SHA-256 do JSON: `55a60112262c8a94c3b0402b8857d991ab347b4711c57e818bb9e07924e606b8` (igual às duas versões físicas registradas). Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

BLOCK_ATTACKER: Wither, entidade direta LivingEntity. CD 0, sem empilhamento próprio. Intervalo I=40>>A; quando I>0, duração restante divisível por I, senão a cada tick; solicita 1 HP wither, potencialmente letal, sem owner explícito.

Ver cadeia causal, condições, produtores/consumidores, limites de targeting, atribuição e persistência no dossiê acima. Tabelas históricas abaixo continuam aplicáveis aos recursos stock byte-idênticos; não se afirma equivalência integral do bytecode nem de datapacks alterados. Potenciais parâmetros de perks são apenas candidatos observáveis; sem hook mutador validado.

## Registro histórico preservado — versão 8.8.0

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shield/mob_effect/withering; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:shield. Recurso minecraft:wither. Peso 25 qualidade .1; exclusive_set vazio. [withering.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shield/mob_effect/withering.json); blob Git SHA-1 `0ac2ef771023c84fb2c2d2ddca44f98594171d35`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Pipeline LivingShieldBlockEvent conforme dossiê, sem exigir bloqueio confirmado no listener do provider. BLOCK_ATTACKER, stacking false; requer directEntity LivingEntity. [WitherStatusEffect.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/WitherStatusEffect.java) solicita 1 HP wither() por tick elegível, I=40 >> A; I<=0 todo tick, senão duração restante %I==0. Sem source owner explícito; pode matar, dano efetivo depende de gates. CD ausente default 0, sem tracker; merge nativo continua. Não converte dano recebido em dano periódico proporcional.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"duration":{"min":40,"max":100,"step":20},"amplifier":{"min":0,"max":1,"step":0.5}} | 40/0/0 | 80/0/0 | 100/1/0 | 160/2/0 |
| mythic | {"duration":{"min":60,"max":160,"step":20},"amplifier":{"min":0,"max":2,"step":0.25}} | 60/0/0 | 120/1/0 | 160/2/0 | 260/4/0 |

Raridades não listadas inelegíveis. L=2 diagnóstico de domínio persistido, não rolagem normal. 20 ticks = 1 s nominal.
CD, stacking, merge, persistência e gates conforme dossiê. Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
