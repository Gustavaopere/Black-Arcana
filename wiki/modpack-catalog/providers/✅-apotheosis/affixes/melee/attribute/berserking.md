# Berserking

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/attribute/berserking, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/attribute/berserking.json; SHA-256 atual 17d4824df7d4b85079e74d388f565e7eae1e22ee473085d0a08b5a37495234a7, histórico 17d4824df7d4b85079e74d388f565e7eae1e22ee473085d0a08b5a37495234a7; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:overheal", "categories": ["apotheosis:melee_weapon"], "definition": {"affix_type": "stat", "exclusive_set": ["apotheosis:melee/attribute/vampiric"], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.1, "min": 0.05}, "apotheosis:epic": {"max": 0.2, "min": 0.1}, "apotheosis:mythic": {"max": 0.25, "min": 0.15}, "apotheosis:rare": {"max": 0.2, "min": 0.1}, "apotheosis:uncommon": {"max": 0.1, "min": 0.05}}}.

OVERHEAL ADD_VALUE (PercentageAttribute base 0, [0,10], sync), melee_weapon MAINHAND, exclusão bilateral com Vampiric. AttributeEvents.recordPreDamageHealth LOWEST em LivingDamageEvent.Pre grava H da vítima; lifeStealOverheal Post prioridade padrão exige source.getDirectEntity LivingEntity e AttributesUtil.isPhysicalDamage (neoforge:is_physical e não apothic_attributes:is_non_physical). q=min(Post.newDamage,H). Se O>0 e absorção total B<cap=.5*maxHealth do atacante, delta=min(cap-B,q*O), grava max(0,min(attachment anterior,B)+delta), invoca LEInvoker.apoth_setInternalAbsorption(B+delta). Não exige HP cheio, não converte cura excedente; o teto é sobre absorção total na adição, não remoção imediata de absorção acima do teto. Absorção adicional tem estado separado e consumo host, sem duração ou cooldown próprio. Exemplo q=12,O=.2,B=3,HPmax=20: delta=2.4,B=5.4. Não cria cura ou dano adicional. Rota física e estado no dossiê.

Cadeia causal, produtores, consumidores, condições, fórmulas, persistência e fronteiras no [dossiê físico deste lote](../../../EVIDENCE-8.9.0-GENERIC-MELEE-ABSORPTION-KNOCKBACK.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack; não cria cast, fonte de dano ou projétil independente. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/berserking`; codec `apotheosis:attribute`, tipo stat. [berserking.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/berserking.json) blob Git SHA-1 `5571ca964ccbdae873c3f9669e11980d156e28be`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `apothic_attributes:overheal`, operação `add_value`, categorias `apotheosis:melee_weapon`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set `apotheosis:melee/attribute/vampiric`. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.05 → 0.1 / 0.01 | 0.05 | 0.08 | 0.1 | 0.15 |
| uncommon | 0.05 → 0.1 / 0.01 | 0.05 | 0.08 | 0.1 | 0.15 |
| rare | 0.1 → 0.2 / 0.01 | 0.1 | 0.15 | 0.2 | 0.3 |
| epic | 0.1 → 0.2 / 0.01 | 0.1 | 0.15 | 0.2 | 0.3 |
| mythic | 0.15 → 0.25 / 0.01 | 0.15 | 0.2 | 0.25 | 0.35 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

Converte dano físico direto em absorção adicional. Atributo OVERHEAL base 0, [0,10], sincronizável ([ALObjects.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java)). No post de dano, q=min(newDamage, vida anterior da vítima); se O>0 e absorção B<0,5×maxHealth, B'=min(0,5×maxHealth,B+q×O). Aplica mesmo sem estar com vida cheia; não converte cura excedente. O setter interno via LEInvoker/LivingEntityMixin ignora o clamp de max absorption, mas não o teto próprio de 50% da vida máxima; a absorção permanece sujeita a consumo e outros clamps/estado do host. Não é cura, escudo com duração/cooldown próprio nem aumento de vida máxima. O gate de dano direto/físico e a etapa post são detalhados no dossiê § Cura e absorção; current_hp_damage pode alimentar a rota; fire/cold stock não.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
