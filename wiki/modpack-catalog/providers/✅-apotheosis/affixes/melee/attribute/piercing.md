# Piercing

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/attribute/piercing, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/attribute/piercing.json; SHA-256 atual 18c56649522dca6624a85c4c077f7d734f35a40a290cd97d919e9357e60bdece, histórico 18c56649522dca6624a85c4c077f7d734f35a40a290cd97d919e9357e60bdece; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:armor_pierce", "categories": ["apotheosis:melee_weapon", "apotheosis:trident", "apotheosis:bow"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 4.0, "min": 2.0, "step": 0.25}, "apotheosis:epic": {"max": 10.0, "min": 5.0, "step": 0.25}, "apotheosis:mythic": {"max": 12.0, "min": 5.0, "step": 0.25}, "apotheosis:rare": {"max": 8.0, "min": 4.0, "step": 0.25}, "apotheosis:uncommon": {"max": 4.0, "min": 2.0, "step": 0.25}}}.

ARMOR_PIERCE ADD_VALUE, base 0, [0,1000], sync; melee_weapon/trident MAINHAND, bow HAND. Host LivingEntity.getDamageAfterArmorAbsorb pula esta rota se BYPASSES_ARMOR; caso contrário CombatRulesMixin overwrite getDamageAfterAbsorb(LivingEntity,float,DamageSource,float,float) delega ALCombatRules.getDamageAfterArmor. Responsável source.getEntity LivingEntity, valores atuais de ARMOR_SHRED e ARMOR_PIERCE. Calcula resistencia r=getBypassResistance(D,A,T) sobre armadura original antes das reduções. S>.001F -> A1=A*(1-S*(1-r)); P>.001F -> A2=A1-P*(1-r); sem cada gate, mantém valor anterior. Com fórmulas default e arquivo instalado r=min(.02*T,.6); A2<=0 retorna D*(1+.015*(-A2)) e não chama modificador de efetividade de encantamento. A2>0 calcula k=a/(a+A2), a=10 se D<20, senão 10+(D-20)/2; se source.getWeaponItem !=null e vítima em ServerLevel, e=clamp(modifyArmorEffectiveness(...,1-k),0,1), k=1-e; retorna D*k. Config custom pode alterar a, k, r, fator negativo; r custom clampa [0,1], k custom não tem clamp próprio antes do ramo de encantamento. Não altera atributo de armadura persistentemente, não é PROT_PIERCE nem encantamento Piercing. Exemplo D=10,A=20,T=10,S=.25,P=5 -> r=.2,A2=12,D_after=100/22=4.545 HP (sem encantamento de efetividade), antes de resistência/proteção/absorção.

Produtores, consumidores, condições, fórmulas, atribuição e limites no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-COMBAT-ATTRIBUTES.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Afixo passivo, sem cast, custo de mana, cooldown/charges, novo owner, área ou projétil próprios. Custos nativos do ataque permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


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
