# Catalyzing

## Contrato técnico estático — versão 8.9.0

Registry ID: `apotheosis:shield/catalyzing`; codec `apotheosis:catalyzing`. Artefato e revisão conforme [evidência compartilhada](../../EVIDENCE-8.9.0-SHEARS-SHIELD-RELEASE-SOURCE.md); JAR físico observado anteriormente, não relido nesta sessão. SHA-256 do JSON: `d646b4dad976b8712b3ba8cbed17a582e702a0ee987938813a7f0b71535df919` (igual às duas versões físicas registradas). Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.

CatalyzingAffix: exige tag de explosão na fonte; Strength no defensor. Duração Epic 200–400 ticks (passo 20), Mythic 300–600 (passo 20). Amplificador bruto 1+(int)(ln(amount)/ln(3)); cast Java trunca para zero, amount=0 produz MIN_INT+1 antes do tratamento nativo. Strength modifica atributo de ataque, não determina dano final. Não altera amount; sem cooldown próprio.

Ver cadeia causal, condições, produtores/consumidores, limites de targeting, atribuição e persistência no dossiê acima. Tabelas históricas abaixo continuam aplicáveis aos recursos stock byte-idênticos; não se afirma equivalência integral do bytecode nem de datapacks alterados. Potenciais parâmetros de perks são apenas candidatos observáveis; sem hook mutador validado.

## Registro histórico preservado — versão 8.8.0

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shield/catalyzing; codec apotheosis:catalyzing; tipo ability; categorias apotheosis:shield. Recurso minecraft:strength. Peso 25 qualidade .1; exclusive_set vazio. [catalyzing.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shield/catalyzing.json); blob Git SHA-1 `23b2bec435be9b32b97196461f948fb5ebf65f15`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Pipeline LivingShieldBlockEvent conforme dossiê, sem exigir bloqueio confirmado no listener do provider. [CatalyzingAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/CatalyzingAffix.java) onShieldBlock(AffixInstance,LivingEntity,DamageSource,float):float testa IS_EXPLOSION, aplica DAMAGE_BOOST (minecraft:strength) ao usuário; Duração getInt(L); A bruto=1+(int)(ln(amount)/ln(3)), cast Java trunca em direção a zero, não floor universal. Exemplos amount=1→A1, 3→A2 (limites de ponto flutuante), 9→A3; valor não é potência da explosão nem perda de HP confirmada, e pode ter sido alterado por gemas/afixos anteriores. Sem guard amount>0 no callback: amount=0 produz cast de -infinito para MIN_INT e soma 1; [StatusEffectInstance.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffectInstance.java) clampa A [0,255]. [StatusEffects.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffects.java) Strength fornece ADD_VALUE +3*(A+1) em generic.attack_damage, não dano final de todo ataque; merge nativo, sem cooldown explícito ou RNG. Retorna amount inalterado; não muda defesa diretamente. Não presume bloqueio confirmado.

## Parâmetros e escalonamento

Duração ticks; amplificador depende de amount, não L.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | {"min":200,"max":400,"step":20} | 200 | 300 | 400 | 600 |
| mythic | {"min":300,"max":600,"step":20} | 300 | 460 | 600 | 900 |

Raridades não listadas inelegíveis. L=2 diagnóstico de domínio persistido, não rolagem normal. 20 ticks = 1 s nominal.
Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
