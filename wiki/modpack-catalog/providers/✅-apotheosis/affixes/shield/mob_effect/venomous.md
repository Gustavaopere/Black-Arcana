# Venomous

## Contrato técnico estático — versão 8.9.0

Registry ID: `apotheosis:shield/mob_effect/venomous`; codec `apotheosis:mob_effect`. Artefato e revisão conforme [evidência compartilhada](../../../EVIDENCE-8.9.0-SHEARS-SHIELD-RELEASE-SOURCE.md); JAR físico observado anteriormente, não relido nesta sessão. SHA-256 do JSON: `12c996707a26658d564c444c6bef60807269dcd2624e942d17f7f48d11fc75fb` (igual às duas versões físicas registradas). Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

BLOCK_ATTACKER: Poison, entidade direta LivingEntity. CD base 200 ticks Uncommon/Rare, 120 Epic/Mythic; empilhamento limite 4. Intervalo I=25>>A; quando I>0, duração restante divisível por I, senão a cada tick; solicita 1 HP magic quando HP>1. Não há garantia de piso de 1 HP sob modificadores externos, nem owner explícito.

Ver cadeia causal, condições, produtores/consumidores, limites de targeting, atribuição e persistência no dossiê acima. Tabelas históricas abaixo continuam aplicáveis aos recursos stock byte-idênticos; não se afirma equivalência integral do bytecode nem de datapacks alterados. Potenciais parâmetros de perks são apenas candidatos observáveis; sem hook mutador validado.

## Registro histórico preservado — versão 8.8.0

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shield/mob_effect/venomous; codec apotheosis:mob_effect; tipo basic_effect; categorias apotheosis:shield. Recurso minecraft:poison. Peso 25 qualidade .1; exclusive_set vazio. [venomous.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shield/mob_effect/venomous.json); blob Git SHA-1 `ddd6d99648f187b8dbc128fb4057bac8b9ef3efa`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Pipeline LivingShieldBlockEvent conforme dossiê, sem exigir bloqueio confirmado no listener do provider. BLOCK_ATTACKER, stacking true cap 4; requer directEntity LivingEntity, não owner do projétil. [PoisonStatusEffect.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/PoisonStatusEffect.java) aplica tentativa de 1 HP magic() apenas HP>1; período I=25 >> A (int Java), se I<=0 todo tick; caso contrário duração restante %I==0. Sem source owner explícito. Não garante piso absoluto 1 HP com amplificadores externos. Dano periódico não é dano bloqueado nem retaliação imediata.

## Parâmetros e escalonamento

D/A/CD = duração ticks/amplificador zero-based/cooldown base ticks.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| uncommon | {"duration":120,"amplifier":0,"cooldown":200} | 120/0/200 | 120/0/200 | 120/0/200 | 120/0/200 |
| rare | {"duration":{"min":120,"max":180,"step":20},"amplifier":0,"cooldown":200} | 120/0/200 | 160/0/200 | 180/0/200 | 240/0/200 |
| epic | {"duration":{"min":120,"max":200,"step":20},"amplifier":{"min":0,"max":1,"step":0.25},"cooldown":120} | 120/0/120 | 160/0/120 | 200/1/120 | 280/2/120 |
| mythic | {"duration":{"min":160,"max":240,"step":20},"amplifier":{"min":0,"max":1,"step":0.5},"cooldown":120} | 160/0/120 | 200/0/120 | 240/1/120 | 320/2/120 |

Raridades não listadas inelegíveis. L=2 diagnóstico de domínio persistido, não rolagem normal. 20 ticks = 1 s nominal.
CD, stacking, merge, persistência e gates conforme dossiê. Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
