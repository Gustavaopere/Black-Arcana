# Graceful

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/graceful`; codec `apotheosis:attribute`, tipo stat. [graceful.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/graceful.json) blob Git SHA-1 `a35129ac4ff5a2d1be84cb7b7964f2e800ce024e`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `minecraft:generic.attack_speed`, operação `add_multiplied_total`, categorias `apotheosis:melee_weapon`, `apotheosis:trident`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set vazio. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.15 → 0.25 / 0.01 | 0.15 | 0.2 | 0.25 | 0.35 |
| uncommon | 0.2 → 0.3 / 0.01 | 0.2 | 0.25 | 0.3 | 0.4 |
| rare | 0.2 → 0.35 / 0.01 | 0.2 | 0.28 | 0.35 | 0.5 |
| epic | 0.25 → 0.5 / 0.01 | 0.25 | 0.38 | 0.5 | 0.75 |
| mythic | 0.4 → 0.85 / 0.01 | 0.4 | 0.63 | 0.85 | 1.3 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

ATTACK_SPEED base de registro/jogador 4, [0,1024], tracked. ADD_MULTIPLIED_TOTAL m multiplica valor após aditivos e multiplicadores base por 1+m. [PlayerEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java) getAttackCooldownProgressPerTick(): float =20/S (S atributo efetivo); getAttackCooldownProgress(float): float =clamp((lastAttackedTicks+offset)/(20/S),0,1). attack usa offset 0,5, dano base ×(0,2+0,8h²), parcela bônus de encantamento ×h; h>0,9 participa de crítico/sprint/sweep. [Player.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/player/Player.java.patch) move reset do ticker ao fim e permite hooks de crítico/sweep. Não reduz genericamente cooldowns de magias, duração de animação Epic Fight ou IA; não altera dano base por golpe. Efeito indireto via força de ataque, incluindo dano auxiliar. Se S=0, expressão float divide por zero (não definir taxa positiva).

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
