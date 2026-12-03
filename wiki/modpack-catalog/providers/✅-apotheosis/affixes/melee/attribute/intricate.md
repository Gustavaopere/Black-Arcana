# Intricate

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/intricate`; codec `apotheosis:attribute`, tipo stat. [intricate.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/intricate.json) blob Git SHA-1 `be63889195b483d0b2cbc62e547bfb2d402c98cc`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `apothic_attributes:crit_chance`, operação `add_value`, categorias `apotheosis:melee_weapon`, `apotheosis:trident`, `apotheosis:bow`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set vazio. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.1 → 0.2 / 0.01 | 0.1 | 0.15 | 0.2 | 0.3 |
| uncommon | 0.1 → 0.2 / 0.01 | 0.1 | 0.15 | 0.2 | 0.3 |
| rare | 0.1 → 0.25 / 0.01 | 0.1 | 0.18 | 0.25 | 0.4 |
| epic | 0.15 → 0.35 / 0.01 | 0.15 | 0.25 | 0.35 | 0.55 |
| mythic | 0.25 → 0.55 / 0.01 | 0.25 | 0.4 | 0.55 | 0.85 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

CRIT_CHANCE base 0,05, [0,10], sincronizável. ADD_VALUE m eleva chance efetiva de proc; isolado 0,05+m. No evento LivingIncomingDamageEvent HIGH, attacker=source.getEntity() se LivingEntity, não direct entity; lê atributos **no momento do dano**, não snapshot da arma de origem. Exclui tag cannot_critically_strike. Usa RNG da vítima, compara nextFloat()≤C, decrementa C por 1 por crítico e reduz multiplicador crítico por 15% por iteração; cada incremento usa dano original do evento, não compõe multiplicativamente. Ver § Críticos. Em C>1 há overcrit, sujeito a multiplicador>1; não limitar chance arbitrariamente a 100%. Pode afetar projéteis com atacante living e origem elegível; não significa crítico garantido de toda flecha disparada usando esse item. Não altera CriticalHitEvent vanilla por si.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
