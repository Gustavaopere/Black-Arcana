# Lacerating

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/attribute/lacerating, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/attribute/lacerating.json; SHA-256 atual 5fdd39decfdfdf9ecb6ab5162af7afe7e5f433795219918268ab0d4ad890c771, histórico 5fdd39decfdfdf9ecb6ab5162af7afe7e5f433795219918268ab0d4ad890c771; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:crit_damage", "categories": ["apotheosis:melee_weapon", "apotheosis:trident", "apotheosis:bow"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.2, "min": 0.1}, "apotheosis:epic": {"max": 0.25, "min": 0.15}, "apotheosis:mythic": {"max": 0.4, "min": 0.25}, "apotheosis:rare": {"max": 0.25, "min": 0.15}, "apotheosis:uncommon": {"max": 0.2, "min": 0.1}}}.

CRIT_DAMAGE ADD_VALUE, base 1.5, [1,100], sync; melee_weapon/trident MAINHAND, bow HAND. K efetivo, não dano plano. Compartilha consumidor de Intricate: para N iterações bem-sucedidas, D=D0*(1+sum(K_i-1)), K_i=K*.85^i, com gates chance e K_i>1. Exemplo D0=10,C=2,K=2: dois sucessos nominais dão 27 HP solicitados, não 34; tentativa seguinte C=0 tem a ressalva de RNG zero. AA vanillaCritDmg(CriticalHitEvent) HIGH usa max(multiplicador atual,K) somente isVanillaCritical; não seta isCriticalHit. Player.attack posta evento com multiplicador inicial 1.5 se vanilla crítico, 1 caso contrário; se isCriticalHit final, multiplica apenas componente base já escalado e bônus Item antes de somar parcela de encantamento escalada. Incoming crítico AA atua depois, sobre valor do evento, sujeito a tags. Não presumir multiplicador único universal nem independência dos dois caminhos.

Produtores, consumidores, condições, fórmulas, atribuição e limites no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-COMBAT-ATTRIBUTES.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Afixo passivo, sem cast, custo de mana, cooldown/charges, novo owner, área ou projétil próprios. Custos nativos do ataque permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/lacerating`; codec `apotheosis:attribute`, tipo stat. [lacerating.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/lacerating.json) blob Git SHA-1 `a72fa1ec35dc8bc961d0a1c6210c60ca8f46d261`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `apothic_attributes:crit_damage`, operação `add_value`, categorias `apotheosis:melee_weapon`, `apotheosis:trident`, `apotheosis:bow`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set vazio. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.1 → 0.2 / 0.01 | 0.1 | 0.15 | 0.2 | 0.3 |
| uncommon | 0.1 → 0.2 / 0.01 | 0.1 | 0.15 | 0.2 | 0.3 |
| rare | 0.15 → 0.25 / 0.01 | 0.15 | 0.2 | 0.25 | 0.35 |
| epic | 0.15 → 0.25 / 0.01 | 0.15 | 0.2 | 0.25 | 0.35 |
| mythic | 0.25 → 0.4 / 0.01 | 0.25 | 0.33 | 0.4 | 0.55 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

CRIT_DAMAGE base 1,5, [1,100], sincronizável. ADD_VALUE m; isolado K=1,5+m, não +m de dano plano. Compartilha consumidor apothCriticalStrike com Intricate (§ Críticos), incluindo overcrits aditivos com K×0,85 sucessivo, exclusão de tag e owner atual. Também [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) vanillaCritDmg(CriticalHitEvent): void HIGH, se e.isVanillaCritical() usa max(multiplicador existente,K). [Player.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/player/Player.java.patch) fireCriticalHit antes de multiplicar componente f de dano, só se isCriticalHit; evento inicial vanilla 1,5 ou 1. Não forja crítico vanilla onde ele não ocorreu. Pode coexistir com proc de incoming damage; não simplesmente somar duas porcentagens nem assumir independência. Sem multiplicador em toda cura/status.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
