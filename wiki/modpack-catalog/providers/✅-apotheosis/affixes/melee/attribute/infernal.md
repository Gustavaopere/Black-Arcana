# Infernal

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/infernal`; codec `apotheosis:attribute`, tipo stat. [infernal.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/infernal.json) blob Git SHA-1 `8a73922f5b912febab9b02cefe9dc0641873cb89`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `apothic_attributes:fire_damage`, operação `add_value`, categorias `apotheosis:melee_weapon`, `apotheosis:trident`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set `apotheosis:melee/attribute/glacial`. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | inelegível | — | — | — | — |
| uncommon | 2 → 4 / 0.25 | 2 | 3 | 4 | 6 |
| rare | 2 → 5 / 0.25 | 2 | 3.5 | 5 | 8 |
| epic | 4 → 6 / 0.25 | 4 | 5 | 6 | 8 |
| mythic | 4 → 10 / 0.25 | 4 | 7 | 10 | 16 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

Atributo FIRE_DAMAGE base 0, [0,1000], sincronizável; q=atributo efetivo, escala por força/sweep (§ Dano auxiliar). Tipo apothic_attributes:fire_damage (exhaustion 0,1, scaling when_caused_by_living_non_player), magic e bypasses_armor stock; não adicionado a is_fire. Não presumir bloqueio do dano direto por Fire Resistance; outros filtros podem agir. Após hurt=true, applyPostFireDamage(LivingEntity,LivingEntity,DamageSource,float,float): void soma int(10×D) a remainingFireTicks; D=valor enviado a hurt, não HP perdido. [Entity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/Entity.java) setFireTicks grava ticks; tick de fogo no host pode infligir 1 de on_fire a cada múltiplo de 20 ticks fora de lava, desconta 1 por tick; imune ao fogo desconta 4 e extingue se negativo. Queima subsequente é distinta do dano mágico inicial, sujeita à imunidade/resistência e ambiente. Sem owner novo da queima ou projétil/AOE próprios.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
