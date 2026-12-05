# Murderous

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/attribute/murderous, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/attribute/murderous.json; SHA-256 atual af290dcbb57dc4969f754cdb0deb848bbc90205d5157ca9534423a54272c5f54, histórico af290dcbb57dc4969f754cdb0deb848bbc90205d5157ca9534423a54272c5f54; JSON semanticamente igual. Definição stock: {"attribute": "minecraft:generic.attack_damage", "categories": ["apotheosis:melee_weapon", "apotheosis:trident"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_multiplied_base", "type": "apotheosis:attribute", "values": {"apotheosis:epic": {"max": 0.48, "min": 0.18}, "apotheosis:mythic": {"max": 0.55, "min": 0.25}, "apotheosis:rare": {"max": 0.43, "min": 0.15}}}.

ATTACK_DAMAGE ADD_MULTIPLIED_BASE, base de registro 2, jogador 1, faixa [0,2048]; melee_weapon/trident MAINHAND, Rare–Mythic. AttributeInstance.calculateValue: d=base+sum(ADD_VALUE); e=d+sum(d*m_base); total=e*product(1+m_total), sanitizeValue. Murderous aplica m*d sobre base pós-aditivos, não só base de registro; pode combinar com Violent (sem exclusão stock). Exemplo d=10 e m=.3, sem outros multiplicadores: 13; com Violent +4, 18.2. Player.attack lê ATTACK_DAMAGE exceto isAutoSpinAttack usa autoSpinAttackDmg, getEnchantedDamage-Dbase, escala base por .2+.8*h² e bônus encantado por h, depois Item.getAttackDamageBonus, CriticalHitEvent e soma bônus encantado, hurt. ServerPlayer.getEnchantedDamage delega EnchantmentHelper.modifyDamage com arma atual; base Player retorna D inalterado. Mob.doHurtTarget lê atributo, aplica EnchantmentHelper.modifyDamage em ServerLevel, fonte mobAttack e hurt. Sem novo dano, tipo, alvo ou garantia de dano final; não generalizar a outros mods.

Produtores, consumidores, condições, fórmulas, atribuição e limites no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-COMBAT-ATTRIBUTES.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Afixo passivo, sem cast, custo de mana, cooldown/charges, novo owner, área ou projétil próprios. Custos nativos do ataque permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/murderous`; codec `apotheosis:attribute`, tipo stat. [murderous.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/murderous.json) blob Git SHA-1 `23613af17b6fb69e7b8507bf28d989b7b8dd52c8`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `minecraft:generic.attack_damage`, operação `add_multiplied_base`, categorias `apotheosis:melee_weapon`, `apotheosis:trident`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set vazio. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | inelegível | — | — | — | — |
| uncommon | inelegível | — | — | — | — |
| rare | 0.15 → 0.43 / 0.01 | 0.15 | 0.29 | 0.43 | 0.71 |
| epic | 0.18 → 0.48 / 0.01 | 0.18 | 0.33 | 0.48 | 0.78 |
| mythic | 0.25 → 0.55 / 0.01 | 0.25 | 0.4 | 0.55 | 0.85 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

ATTACK_DAMAGE base de registro 2, jogador override 1; [0,2048]. ADD_MULTIPLIED_BASE m: d=base+ΣADD_VALUE; e=d+d×ΣADD_MULTIPLIED_BASE; depois produto ADD_MULTIPLIED_TOTAL e clamp. A parcela Murderous é m×d antes de multiplicadores totais, não só m×1 nem multiplicador separado de dano final. Pode combinar com Violent (exclusive_set vazio, regras de geração ainda aplicáveis). [PlayerEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/player/PlayerEntity.java) attack lê valor efetivo exceto riptide usa riptideAttackDamage; aplica carga h via f×(0,2+0,8h²) e bônus encantado ×h, bônus de item, crítico e chamada hurt. [MobEntity.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/mob/MobEntity.java) tryAttack lê efetivo, aplica EnchantmentHelper.getDamage no servidor, mobAttack e hurt; não inferir que todo mob use atributo. § Dano base contém limites/causalidade. Sem novo tipo de dano, alvo ou custo.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
