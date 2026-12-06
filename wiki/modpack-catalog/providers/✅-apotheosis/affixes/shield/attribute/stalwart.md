# Stalwart

**✅ Contrato técnico estático — Apotheosis 8.9.0, reutilização de evidência física SHA-exata.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:shield/attribute/stalwart, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/shield/attribute/stalwart.json; SHA-256 a6abb838e372ad0b962e1c7b81364a95bee374a2332ca8ec0af7c8303720dcf9 em ambos JARs, recomputado nesta sessão sobre os bytes da fonte pinada (blob 01cf1f2ce24e69f8266c552429583c006df77a6a). Definição stock: {"type":"apotheosis:attribute","attribute":"minecraft:generic.knockback_resistance","categories":["apotheosis:shield"],"definition":{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}},"operation":"add_value","values":{"apotheosis:common":{"min":0.1,"max":0.2},"apotheosis:uncommon":{"min":0.1,"max":0.2},"apotheosis:rare":{"min":0.2,"max":0.3},"apotheosis:epic":{"min":0.2,"max":0.3},"apotheosis:mythic":{"min":0.25,"max":0.35}}}.

KNOCKBACK_RESISTANCE ADD_VALUE, base 0, faixa host [0,1]. LivingEntity.knockback(double,double,double) chama CommonHooks.onLivingKnockBack, retorna se cancelado, lê força/ratios do evento e multiplica força por 1-K, sendo K atributo efetivo. Para F>0, normaliza vetor horizontal e combina vXZ anterior/2 com impulso oposto; no chão vY=min(.4,vY/2+F), no ar conserva vY. Ex.: força do evento 1, K=.3 -> .7 antes de integração de movimento. Não cobre toda explosão, teleporte, setDeltaMovement direto ou resistência a dano. Não exige bloqueio ativo.

AffixHelper.getAffixesImpl -> AdventureEvents.affixModifiers -> AffixInstance.addModifiers -> AttributeAffix.addModifiers -> ModifierInst.build -> StackAttributeModifiersEvent. SHIELD usa HAND (MAINHAND/OFFHAND), não exige uso ativo do escudo. Filtro de categoria/raridade/holder válido, identidade por afixo/grupo/sufixo e builder deduplica atributo+ID. Não presumir duas cópias aditivas do mesmo ID nas duas mãos. AFFIXES/RARITY e nível persistidos [0,2]; geração nextFloat; StepFunction N=round((max-min)/step), m=min+int(N*(L+0.5/N))*step, default .01, float32. Sem clamp próprio em L=1. Peso stock 25/quality .1, não probabilidade absoluta. Custo próprio, dano, duração, CD, projétil, summon, AOE e alvo externo N/A: atributo passivo do equipamento elegível; custos nativos permanecem.

Produtor e consumidores físicos já inspecionados nos dossiês citados, sem nova leitura do JAR nesta sessão; bytes de recurso da fonte pinada comparados aos hashes SHA-256 de membros físicos anteriormente registrados. [Dossiê físico reutilizado](../../../EVIDENCE-8.9.0-SHIELD-ATTRIBUTES-REUSE.md), [delta de recursos e produtores](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md), [composição e mitigação](../../../EVIDENCE-8.9.0-MELEE-COMBAT-ATTRIBUTES.md). Parâmetros tabelados históricos válidos pelos bytes idênticos; não transferir automaticamente certificação para outras mecânicas. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks/configuração efetiva/coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shield/attribute/stalwart; codec apotheosis:attribute; tipo stat; categorias apotheosis:shield. Recurso minecraft:generic.knockback_resistance. ADD_VALUE. Peso 25 qualidade .1; exclusive_set vazio. [stalwart.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shield/attribute/stalwart.json); blob Git SHA-1 `01cf1f2ce24e69f8266c552429583c006df77a6a`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Passivo na stack elegível conforme grupo de slot. Não exige uso ativo. ADD_VALUE; base genérica 0, faixa [0,1]; [Attributes.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/ai/attributes/Attributes.java.patch) troca apresentação para PercentageAttribute preservando faixa. [LivingEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java) takeKnockback (Mojang knockback(double,double,double):void) recebe S, multiplica por (1-K); se positivo normaliza direção XZ, combina velocidade anterior/2 e impulso; no solo vy=min(.4,vy/2+S_efetivo), no ar conserva vy. [LivingEntity.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/LivingEntity.java.patch) posta LivingKnockBackEvent antes de multiplicar, cancelamento retorna; evento pode alterar força/direção. Não é resistência geral a toda mudança de velocidade, não cobre setDeltaMovement direto de Retreating ou atributo separado de explosão.

## Parâmetros e escalonamento

Magnitude m do modificador, não atributo final.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.1,"max":0.2} | 0.1 | 0.15 | 0.2 | 0.3 |
| uncommon | {"min":0.1,"max":0.2} | 0.1 | 0.15 | 0.2 | 0.3 |
| rare | {"min":0.2,"max":0.3} | 0.2 | 0.25 | 0.3 | 0.4 |
| epic | {"min":0.2,"max":0.3} | 0.2 | 0.25 | 0.3 | 0.4 |
| mythic | {"min":0.25,"max":0.35} | 0.25 | 0.3 | 0.35 | 0.45 |

Raridades não listadas inelegíveis. L=2 diagnóstico de domínio persistido, não rolagem normal. 20 ticks = 1 s nominal.
Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
