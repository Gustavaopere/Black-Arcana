# Graceful

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/attribute/graceful, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/attribute/graceful.json; SHA-256 atual 129141b840b6e44b751c39e6182157b49972db83a293eda8e5e5e6e9e009fa62, histórico 129141b840b6e44b751c39e6182157b49972db83a293eda8e5e5e6e9e009fa62; JSON semanticamente igual. Definição stock: {"attribute": "minecraft:generic.attack_speed", "categories": ["apotheosis:melee_weapon", "apotheosis:trident"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_multiplied_total", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 0.25, "min": 0.15}, "apotheosis:epic": {"max": 0.5, "min": 0.25}, "apotheosis:mythic": {"max": 0.85, "min": 0.4}, "apotheosis:rare": {"max": 0.35, "min": 0.2}, "apotheosis:uncommon": {"max": 0.3, "min": 0.2}}}.

ATTACK_SPEED ADD_MULTIPLIED_TOTAL, melee_weapon/trident MAINHAND, base registro/jogador 4, [0,1024], sync. Multiplica o valor composto pelo fator 1+m, não soma m ataques por segundo. Player.getCurrentItemAttackStrengthDelay=20/S em ticks (float final); getAttackStrengthScale(offset)=clamp((ticker+offset)/delay,0,1), ataque usa .5F. Player.tick incrementa ticker e o host pode resetá-lo; attack reseta no fim do caminho normal. Dano base escalado por .2+.8*h*h, bônus de encantamento por h. h>.9 participa dos gates sprint/crítico/sweep; AA trackAttackStrength também usa .5 e dano auxiliar exige h>=.55. Exemplo S=2, m=.5 isolado -> S=3, atraso 6.667 ticks; não garante frequência real nem altera cooldown genérico de habilidade, animação de Epic Fight ou dano base. S=0 resulta atraso infinito pela divisão float/double.

Produtores, consumidores, condições, fórmulas, atribuição e limites no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-COMBAT-ATTRIBUTES.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Afixo passivo, sem cast, custo de mana, cooldown/charges, novo owner, área ou projétil próprios. Custos nativos do ataque permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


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
