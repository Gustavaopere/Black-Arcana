# Giant Slaying

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/giant_slaying`; codec `apotheosis:attribute`, tipo stat. [giant_slaying.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/giant_slaying.json) blob Git SHA-1 `390c67a512a3e8ef0529471a8c7eb008970a42ec`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `apothic_attributes:current_hp_damage`, operação `add_value`, categorias `apotheosis:melee_weapon`. Pinnacle: peso 15, qualidade 0,75; demais tiers sem definição (peso zero). Exclusive set vazio. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | inelegível | — | — | — | — |
| uncommon | inelegível | — | — | — | — |
| rare | inelegível | — | — | — | — |
| epic | 0.1 → 0.2 / 0.01 | 0.1 | 0.15 | 0.2 | 0.3 |
| mythic | 0.1 → 0.25 / 0.01 | 0.1 | 0.18 | 0.25 | 0.4 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

Atributo CURRENT_HP_DAMAGE base 0, [0,1], sincronizável. Exclusivo de geração Pinnacle (peso 15/qualidade 0,75), Epic/Mythic; demais tiers sem peso base. Na rota de dano auxiliar, pedido bruto q=H×C, H=vida **atual** da vítima no início da cadeia, não vida máxima, C=atributo efetivo. Tipo apothic_attributes:current_hp_damage, exhaustion 0,3, scaling never. Tags stock physical e cannot_critically_strike, sem inclusão no bypasses_armor aqui. Pode sofrer armor/protection e alimentar lifesteal/overheal por ser físico direto. Rota executa antes de fire/cold, com gate q>0,001 e força≥0,55; multiplicação por força e ajuste de sweep (§ Dano auxiliar). Não confundir com golpe crítico ou dano verdadeiro. Pode matar antes do ataque original, que é cancelado para evitar morte duplicada.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
