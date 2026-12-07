# Ironforged

**✅ Contrato técnico estático — Apotheosis 8.9.0, reutilização de evidência física SHA-exata.**

## Atualização diferencial da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:shield/attribute/ironforged, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/shield/attribute/ironforged.json; SHA-256 1cbcd7c298ca65554c27b3fd583610a85816cc7b6563037d348a4c061b1b24ee em ambos JARs, recomputado nesta sessão sobre os bytes da fonte pinada (blob d8ef49fa4ffaed9451d5a056df49e5cf5b7e780e). Definição stock: {"type":"apotheosis:attribute","attribute":"minecraft:generic.armor","categories":["apotheosis:shield"],"definition":{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}},"operation":"add_multiplied_base","values":{"apotheosis:common":{"min":0.1,"max":0.15},"apotheosis:uncommon":{"min":0.1,"max":0.15},"apotheosis:rare":{"min":0.15,"max":0.2},"apotheosis:epic":{"min":0.15,"max":0.25},"apotheosis:mythic":{"min":0.2,"max":0.3}}}.

ARMOR (base de registro 0, faixa host declarada [0,30] antes de modificações externas), ADD_MULTIPLIED_BASE. Se X=base+sum(ADD_VALUE), a contribuição isolada do afixo é X*m; os multiplicadores base são somados antes do produto de totais e sanitizeValue. Não é o ADD_VALUE do homônimo Armor; sem base pós-aditivos não há aumento. Ex.: X=20,m=.30 -> 26 antes de outros modificadores e clamp. getArmorValue faz floor; LivingEntity.getDamageAfterArmorAbsorb chama hurtArmor e CombatRules somente sem BYPASSES_ARMOR, usando armadura inteira e toughness float. A rota AA 2.11.0 delega ao ALCombatRules.getDamageAfterArmor, conforme fórmula compartilhada. Não é redução percentual direta ou bloqueio ativo; nenhuma defesa universal.

AffixHelper.getAffixesImpl -> AdventureEvents.affixModifiers -> AffixInstance.addModifiers -> AttributeAffix.addModifiers -> ModifierInst.build -> StackAttributeModifiersEvent. SHIELD usa HAND (MAINHAND/OFFHAND), não exige uso ativo do escudo. Filtro de categoria/raridade/holder válido, identidade por afixo/grupo/sufixo e builder deduplica atributo+ID. Não presumir duas cópias aditivas do mesmo ID nas duas mãos. AFFIXES/RARITY e nível persistidos [0,2]; geração nextFloat; StepFunction N=round((max-min)/step), m=min+int(N*(L+0.5/N))*step, default .01, float32. Sem clamp próprio em L=1. Peso stock 25/quality .1, não probabilidade absoluta. Custo próprio, dano, duração, CD, projétil, summon, AOE e alvo externo N/A: atributo passivo do equipamento elegível; custos nativos permanecem.

Produtor e consumidores físicos já inspecionados nos dossiês citados, sem nova leitura do JAR nesta sessão; bytes de recurso da fonte pinada comparados aos hashes SHA-256 de membros físicos anteriormente registrados. [Dossiê físico reutilizado](../../../EVIDENCE-8.9.0-SHIELD-ATTRIBUTES-REUSE.md), [delta de recursos e produtores](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md), [composição e mitigação](../../../EVIDENCE-8.9.0-MELEE-COMBAT-ATTRIBUTES.md). Parâmetros tabelados históricos válidos pelos bytes idênticos; não transferir automaticamente certificação para outras mecânicas. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks/configuração efetiva/coexistência e QA física não verificados.

**Limites globais:** os intervalos vanilla acima precedem a alteração de Apotheosis. O construtor das releases 8.8.0 e 8.9.0 solicita maxValue=200 para ARMOR e 100 para ARMOR_TOUGHNESS. Ver [contrato de limites](../../../mechanics/armor-attribute-caps.md); sem alegar execução física ou ausência de outros escritores.

## Registro histórico preservado — versão 8.8.0

Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shield/attribute/ironforged; codec apotheosis:attribute; tipo stat; categorias apotheosis:shield. Recurso minecraft:generic.armor. ADD_MULTIPLIED_BASE. Peso 25 qualidade .1; exclusive_set vazio. [ironforged.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shield/attribute/ironforged.json); blob Git SHA-1 `d8ef49fa4ffaed9451d5a056df49e5cf5b7e780e`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Passivo na stack elegível conforme grupo de slot. Não exige uso ativo. ADD_MULTIPLIED_BASE, não ADD_VALUE do homônimo Armor. Host aplica m sobre base mais aditivos anteriores, não armadura de escudo isolada; base sem aditivos zero não aumenta. Exemplo Xpré=20, m=.3 → 26 antes de total/clamp. [LivingEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java) getArmor():int arredonda para baixo o ARMOR efetivo; getDamageAfterArmorAbsorb (Yarn applyArmorToDamage) ignora rota para BYPASSES_ARMOR, usa armadura inteira e toughness float. [CombatRulesMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/CombatRulesMixin.java) getDamageAfterAbsorb(LivingEntity,float,DamageSource,float,float):float delega a [ALCombatRules.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java) getDamageAfterArmor. Se src.getEntity() LivingEntity, calcula R=min(0.02*toughness,0.6) default; shred s>0.001 multiplica X por 1-s*(1-R); pierce p>0.001 depois subtrai p*(1-R). Sem atacante LivingEntity não aplica bypass. X residual<=0 retorna D*(1+0.015*(-X)) default; senão fator a/(a+X), a=10 para D<20, senão 10+(D-20)/2. Com arma e ServerLevel, modifica eficácia 1-fator via enchantments, clamp [0,1], reconverte. [ALConfig.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/ALConfig.java) permite expressões alternativas e negativeArmorFactor [0,1]; R custom clamp [0,1]. Dano posterior ainda sujeito a efeitos, proteção, absorção, eventos.

## Parâmetros e escalonamento

Magnitude m do modificador, não atributo final.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.1,"max":0.15} | 0.1 | 0.13 | 0.15 | 0.2 |
| uncommon | {"min":0.1,"max":0.15} | 0.1 | 0.13 | 0.15 | 0.2 |
| rare | {"min":0.15,"max":0.2} | 0.15 | 0.18 | 0.2 | 0.25 |
| epic | {"min":0.15,"max":0.25} | 0.15 | 0.2 | 0.25 | 0.35 |
| mythic | {"min":0.2,"max":0.3} | 0.2 | 0.25 | 0.3 | 0.4 |

Raridades não listadas inelegíveis. L=2 diagnóstico de domínio persistido, não rolagem normal. 20 ticks = 1 s nominal.
Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
