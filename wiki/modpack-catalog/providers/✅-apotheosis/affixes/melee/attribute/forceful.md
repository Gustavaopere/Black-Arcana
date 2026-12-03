# Forceful

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/forceful`; codec `apotheosis:attribute`, tipo stat. [forceful.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/forceful.json) blob Git SHA-1 `6cfb7b7de58e0c35102ee631dbe338c19a5d8150`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `minecraft:generic.attack_knockback`, operação `add_value`, categorias `apotheosis:melee_weapon`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set vazio. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 0.5 → 1 / 0.25 | 0.5 | 0.75 | 1 | 1.5 |
| uncommon | 0.5 → 1.5 / 0.25 | 0.5 | 1 | 1.5 | 2.5 |
| rare | 0.75 → 2.5 / 0.25 | 0.75 | 1.75 | 2.5 | 4.25 |
| epic | 1 → 2.5 / 0.25 | 1 | 1.75 | 2.5 | 4 |
| mythic | 1.5 → 3 / 0.25 | 1.5 | 2.25 | 3 | 4.5 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

Amplifica knockback de ataque, não resistência do portador. ATTACK_KNOCKBACK base de registro 0, [0,5]. [LivingEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/LivingEntity.java) getKnockbackAgainst(Entity,DamageSource): float lê atributo e no servidor aplica EnchantmentHelper.modifyKnockback. [PlayerEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java) attack(Entity): void após hurt bem-sucedido calcula k=resultado+1 se sprint forte elegível, chama knockback em living com força k/2 e direção de yaw; não living recebe impulso horizontal k/2 e vertical 0,1. Atacante tem velocidade horizontal ×0,6 e deixa sprint nesse ramo. [MobEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/MobEntity.java) tryAttack(Entity): boolean usa mesmo atributo/encantamento e força k/2 em alvo living, sem bônus de sprint do player. [LivingEntity.java.patch](https://github.com/neoforged/NeoForge/blob/327897179428559b4dd7fd29ef3f9f83aa40452f/patches/net/minecraft/world/entity/LivingEntity.java.patch) knockback(double,double,double): void posta LivingKnockBackEvent, pode cancelar/alterar força/direção antes de multiplicar por 1−resistência. Host: se força>0, vetor horizontal normalizado, velocidade anterior horizontal/2 menos impulso, vertical em chão min(0,4,vY/2+força); fora do chão mantém vY. Não converter magnitude do afixo em blocos fixos de deslocamento; colisão/física/host governam. Sem dano separado nem AOE próprio.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
