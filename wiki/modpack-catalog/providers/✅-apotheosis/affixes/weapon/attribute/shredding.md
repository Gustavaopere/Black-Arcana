# Shredding

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte da release pinada e identidade binária SHA-exata previamente observada.**

## Atualização da versão instalada (05/12/2026)

Registry apotheosis:affix, ID apotheosis:weapon/attribute/shredding, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0 e Placebo 9.9.4 físicos previamente observados. [Recurso stock na release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/affixes/weapon/attribute/shredding.json), blob bd65ba8bef5f22688af75948b132ca85191b5306, SHA-256 324f3584529d16caa0944e90f033168b5370e10dc3d7d46f314e228e2880a042 recomputado nesta sessão sobre o arquivo da fonte atual, idêntico aos membros físicos 8.8.0/8.9.0 anteriormente registrados.

ARMOR_SHRED PercentageAttribute base0 [0,2], sync, ALObjects.Attributes fonte AA 2.11.0; ADD_VALUE, melee_weapon/trident MAINHAND, bow HAND. Produtor e StepFunction físicos já comprovados. ALCombatRules.getDamageAfterArmor(LivingEntity,DamageSource,float,float,float):float lê s do responsável LivingEntity no cálculo, não snapshot da arma. Gate s>.001; r=min(.02*T,.6) default/config física registrada, custom clamp [0,1]; A'=A*(1-s*(1-r)), depois p>.001 subtrai p*(1-r). A_residual<=0 -> D*(1+.015*(-A_residual)); positivo -> D*a/(a+A_residual), a=10 se D<20 senão 10+(D-20)/2; encantamentos podem modificar efetividade com arma não nula e ServerLevel, clamp [0,1]. Ex.: D10,A20,T10,s=.4,p0 -> A'=13.6 e ~4.237 HP nessa etapa. Sem atacante LivingEntity ou BYPASSES_ARMOR não usa shred. Não altera armadura armazenada, não cap artificial de 100%, não PROT_SHRED. Sem cast, dano separado, CD ou custo adicional.

AffixHelper.getAffixesImpl -> AdventureEvents.affixModifiers -> AffixInstance.addModifiers -> AttributeAffix.addModifiers -> ModifierInst.build; grupo por categoria, ID por afixo/grupo/sufixo, filtro categoria/raridade; sem mutação.

Nível L inicial nextFloat, persistido [0,2]; StepFunction float32 N=round((max-min)/step), m=min+int(N*(L+0.5/N))*step, default .01; getInt trunca. Tabelas históricas de D/A/CD e raridade aplicáveis por igualdade byte-exata do recurso; L=2 extrapolação, não rolagem normal. Custos nativos de ataque/munição permanecem. Dossiê [fonte correspondente e evidências](../../../EVIDENCE-8.9.0-RANGED-RELEASE-SOURCE-EFFECTS.md), [delta físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Sem QA física, sem nova leitura dos corpos binários específicos nesta sessão, sem garantia de paridade fonte/JAR completa. Grau PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY, não SHA_EXACT_BINARY_BEHAVIOR. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Registro histórico preservado — versão 8.8.0

Em divergência prevalece a seção atual. Referências de host são espelho Yarn pinado e patches NeoForge, não fonte oficial Mojang.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:weapon/attribute/shredding; codec apotheosis:attribute; tipo stat; categorias apotheosis:melee_weapon, apotheosis:trident, apotheosis:bow. Recurso apothic_attributes:armor_shred. ADD_VALUE. Peso 25 qualidade .1; exclusive_set vazio. [shredding.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/weapon/attribute/shredding.json); blob Git SHA-1 `bd65ba8bef5f22688af75948b132ca85191b5306`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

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

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
