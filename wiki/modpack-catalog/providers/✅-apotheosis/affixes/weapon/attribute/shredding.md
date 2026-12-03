# Shredding

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:weapon/attribute/shredding; codec apotheosis:attribute; tipo stat; categorias apotheosis:melee_weapon, apotheosis:trident, apotheosis:bow. Recurso apothic_attributes:armor_shred. ADD_VALUE. Peso 25 qualidade .1; exclusive_set vazio. [shredding.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/weapon/attribute/shredding.json); blob Git SHA-1 `bd65ba8bef5f22688af75948b132ca85191b5306`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Passivo na stack elegível conforme grupo de slot. Não exige uso ativo. ADD_VALUE, ARMOR_SHRED base 0 clamp [0,2], [ALObjects.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java); não reduz atributo de armadura armazenado do alvo, só cálculo de dano. [LivingEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java) getArmor():int arredonda para baixo o ARMOR efetivo; getDamageAfterArmorAbsorb (Yarn applyArmorToDamage) ignora rota para BYPASSES_ARMOR, usa armadura inteira e toughness float. [CombatRulesMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/CombatRulesMixin.java) getDamageAfterAbsorb(LivingEntity,float,DamageSource,float,float):float delega a [ALCombatRules.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java) getDamageAfterArmor. Se src.getEntity() LivingEntity, calcula R=min(0.02*toughness,0.6) default; shred s>0.001 multiplica X por 1-s*(1-R); pierce p>0.001 depois subtrai p*(1-R). Sem atacante LivingEntity não aplica bypass. X residual<=0 retorna D*(1+0.015*(-X)) default; senão fator a/(a+X), a=10 para D<20, senão 10+(D-20)/2. Com arma e ServerLevel, modifica eficácia 1-fator via enchantments, clamp [0,1], reconverte. [ALConfig.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/ALConfig.java) permite expressões alternativas e negativeArmorFactor [0,1]; R custom clamp [0,1]. Dano posterior ainda sujeito a efeitos, proteção, absorção, eventos. Leitura de atributo no cálculo do dano pela entidade responsável source.getEntity(), não pelo snapshot apoth.source_weapon do projétil; arma trocada antes do impacto pode alterar atributo efetivo. Para D=10, X=20, T=10, m=.4, sem pierce/outros modificadores: R=.2, X'=13.6, dano pós-armadura 10*10/23.6≈4.237 vs 3.333 sem shred. Shred >1 possível no atributo agregado, pode gerar armadura residual negativa, não fixar cap artificial 100%; dano BYPASSES_ARMOR não usa esta rota.

## Parâmetros e escalonamento

Magnitude m do modificador, não atributo final.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| common | {"min":0.1,"max":0.2} | 0.1 | 0.15 | 0.2 | 0.3 |
| uncommon | {"min":0.1,"max":0.2} | 0.1 | 0.15 | 0.2 | 0.3 |
| rare | {"min":0.15,"max":0.25} | 0.15 | 0.2 | 0.25 | 0.35 |
| epic | {"min":0.2,"max":0.28} | 0.2 | 0.24 | 0.28 | 0.36 |
| mythic | {"min":0.3,"max":0.4} | 0.3 | 0.35 | 0.4 | 0.5 |

Raridades não listadas inelegíveis. L=2 diagnóstico de domínio persistido, não rolagem normal. 20 ticks = 1 s nominal. 
Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
