# Vampiric

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/attribute/vampiric, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/attribute/vampiric.json; SHA-256 atual 4a9b78a583d840eb5e4341ed71d2d79d77f070368861b6a4499e3a189ba7a718, histórico 4a9b78a583d840eb5e4341ed71d2d79d77f070368861b6a4499e3a189ba7a718; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:life_steal", "categories": ["apotheosis:melee_weapon", "apotheosis:trident"], "definition": {"affix_type": "stat", "exclusive_set": ["apotheosis:melee/attribute/berserking"], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.08, "min": 0.05}, "apotheosis:epic": {"max": 0.13, "min": 0.08}, "apotheosis:mythic": {"max": 0.15, "min": 0.1}, "apotheosis:rare": {"max": 0.1, "min": 0.05}, "apotheosis:uncommon": {"max": 0.08, "min": 0.05}}}.

LIFE_STEAL ADD_VALUE (PercentageAttribute base 0, [0,10], sync), melee_weapon/trident MAINHAND, exclusão bilateral com Berserking. Mesmo consumidor Post e gate direto/físico; q=min(newDamage,H anterior vítima). Se S>0.001 solicita heal(q*S) no atacante antes do ramo OVERHEAL. Host heal consulta LivingHealEvent, AA AttributeEvents.heal HIGH multiplica por HEALING_RECEIVED e cancela se <=0; host exige HP atual>0 e setHealth limita [0,maxHealth]. Cura solicitada não equivale a HP efetivo nem revive; não concede absorção automaticamente. Exemplo q=8,S=.15 -> 1.2 HP solicitados antes de HEALING_RECEIVED. Tags stock e gate não permitem generalizar a todo dano ou projétil; sem cooldown próprio.

Cadeia causal, produtores, consumidores, condições, fórmulas, persistência e fronteiras no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-GENERIC-MELEE-ABSORPTION-KNOCKBACK.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack; não cria cast, fonte de dano ou projétil independente. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/vampiric`; codec `apotheosis:attribute`, tipo stat. [vampiric.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/vampiric.json) blob Git SHA-1 `5b16d7c23c7f998ba9c17866c1dc56169aa40883`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `apothic_attributes:life_steal`, operação `add_value`, categorias `apotheosis:melee_weapon`, `apotheosis:trident`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set `apotheosis:melee/attribute/berserking`. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.05 → 0.08 / 0.01 | 0.05 | 0.07 | 0.08 | 0.11 |
| uncommon | 0.05 → 0.08 / 0.01 | 0.05 | 0.07 | 0.08 | 0.11 |
| rare | 0.05 → 0.1 / 0.01 | 0.05 | 0.08 | 0.1 | 0.15 |
| epic | 0.08 → 0.13 / 0.01 | 0.08 | 0.11 | 0.13 | 0.18 |
| mythic | 0.1 → 0.15 / 0.01 | 0.1 | 0.13 | 0.15 | 0.2 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

LIFE_STEAL base 0, [0,10], sincronizável. Na rota § Cura e absorção, se Ls>0,001, solicita heal(q×Ls), q=min(newDamage, vida anterior da vítima), direto e físico. [LivingEntity.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/LivingEntity.java.patch) heal(float): void posta LivingHealEvent via EventHooks; se retorno≤0 ignora. [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) heal(LivingHealEvent): void HIGH multiplica por HEALING_RECEIVED (base 1,[0,1000]) e cancela se resultado≤0. [LivingEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java) só cura se vida atual>0, setHealth clamp [0,maxHealth]. Cura solicitada não garante HP efetivo; não revive nem gera absorção automaticamente. Current HP aux físico pode alimentar proc; fire/cold não no stock. Sem cooldown adicional; não é efeito DoT nem mana.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
