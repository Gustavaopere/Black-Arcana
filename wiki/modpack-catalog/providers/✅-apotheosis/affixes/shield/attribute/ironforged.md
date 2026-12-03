# Ironforged

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shield/attribute/ironforged; codec apotheosis:attribute; tipo stat; categorias apotheosis:shield. Recurso minecraft:generic.armor. ADD_MULTIPLIED_BASE. Peso 25 qualidade .1; exclusive_set vazio. [ironforged.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shield/attribute/ironforged.json); blob Git SHA-1 `d8ef49fa4ffaed9451d5a056df49e5cf5b7e780e`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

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

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
