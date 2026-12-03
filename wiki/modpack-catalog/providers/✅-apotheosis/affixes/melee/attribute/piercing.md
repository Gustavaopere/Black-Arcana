# Piercing

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/piercing`; codec `apotheosis:attribute`, tipo stat. [piercing.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/piercing.json) blob Git SHA-1 `ec1ffa1f143118084d57bdefeddfd5d70207dede`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `apothic_attributes:armor_pierce`, operação `add_value`, categorias `apotheosis:melee_weapon`, `apotheosis:trident`, `apotheosis:bow`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set vazio. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 2 → 4 / 0.25 | 2 | 3 | 4 | 6 |
| uncommon | 2 → 4 / 0.25 | 2 | 3 | 4 | 6 |
| rare | 4 → 8 / 0.25 | 4 | 6 | 8 | 12 |
| epic | 5 → 10 / 0.25 | 5 | 7.5 | 10 | 15 |
| mythic | 5 → 12 / 0.25 | 5 | 8.5 | 12 | 19 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

ARMOR_PIERCE base 0, [0,1000], sincronizável. Penetração plana de armadura (não encantamento Piercing de projétil). [CombatRulesMixin.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/mixin/CombatRulesMixin.java) overwrite getDamageAfterAbsorb(LivingEntity,float,DamageSource,float,float): float delega a ALCombatRules.getDamageAfterArmor. Atacante=source.getEntity() LivingEntity, lê atributo efetivo na hora. Se P>0,001: armadura restante após shred menos P×(1−resistência de bypass), resistência default min(0,02×toughness,0,6). Se armadura A'≤0: D'=D+negativeArmorFactor×(−A')×D, default 0,015 (1,5% por ponto negativo), configuração [0,1]. Se positiva, multiplicador default a/(a+A') com a=10 se D<20, senão 10+(D−20)/2; efetividade de armadura por encantamentos aplicada se arma de source não nula e ServerLevel. § Penetração detalha ordem, custom expr e proteção separada. Não reduz permanentemente atributo de armadura da vítima nem aplica se source bypasses armor; não confundir com PROT_PIERCE. Pode afetar projétil via owner living e atributo atual, não snapshot prometido.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
