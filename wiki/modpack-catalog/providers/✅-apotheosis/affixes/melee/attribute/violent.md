# Violent

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/attribute/violent, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/attribute/violent.json; SHA-256 atual 25a8ab1e8e0e773e5f70bf77809ae58d6701a57e9651f83b064c715c84a72d22, histórico 25a8ab1e8e0e773e5f70bf77809ae58d6701a57e9651f83b064c715c84a72d22; JSON semanticamente igual. Definição stock: {"attribute": "minecraft:generic.attack_damage", "categories": ["apotheosis:melee_weapon", "apotheosis:trident"], "definition": {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:common": {"max": 3.0, "min": 2.0, "step": 0.25}, "apotheosis:epic": {"max": 6.0, "min": 4.0, "step": 0.25}, "apotheosis:mythic": {"max": 8.0, "min": 5.0, "step": 0.25}, "apotheosis:rare": {"max": 5.0, "min": 3.0, "step": 0.25}, "apotheosis:uncommon": {"max": 3.0, "min": 2.0, "step": 0.25}}}.

ATTACK_DAMAGE ADD_VALUE, base registro 2, jogador 1, faixa [0,2048]; melee_weapon/trident MAINHAND. Soma m na etapa d=base+sum(ADD_VALUE), depois multiplicadores base e total e sanitização. Não há exclusão stock com Murderous; o ganho final pode exceder m devido aos outros multiplicadores. Consumidores Player.attack e Mob.doHurtTarget e escala de força demonstrados no mesmo dossiê; autoSpinAttackDmg substitui a leitura de ATTACK_DAMAGE no ramo de giro do Player. Não garante m HP adicionais finais, não modifica automaticamente projétil/magia, não cria novo tipo de dano ou proc.

Produtores, consumidores, condições, fórmulas, atribuição e limites no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-COMBAT-ATTRIBUTES.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). AFFIXES/RARITY persistem na stack. Afixo passivo, sem cast, custo de mana, cooldown/charges, novo owner, área ou projétil próprios. Custos nativos do ataque permanecem. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks externos, coexistência e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/violent`; codec `apotheosis:attribute`, tipo stat. [violent.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/violent.json) blob Git SHA-1 `6bbb6fb5c42bb8f2dbdca69b1ebb23a65cc5c992`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `minecraft:generic.attack_damage`, operação `add_value`, categorias `apotheosis:melee_weapon`, `apotheosis:trident`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set vazio. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

## Parâmetros stock

| Raridade | Min → max / passo | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | 2 → 3 / 0.25 | 2 | 2.5 | 3 | 4 |
| uncommon | 2 → 3 / 0.25 | 2 | 2.5 | 3 | 4 |
| rare | 3 → 5 / 0.25 | 3 | 4 | 5 | 7 |
| epic | 4 → 6 / 0.25 | 4 | 5 | 6 | 8 |
| mythic | 5 → 8 / 0.25 | 5 | 6.5 | 8 | 11 |

Magnitude do modificador, não valor final. StepFunction com float32, passo default 0,01 quando omitido; nível normal [0,1), persistido [0,2]; L=2 extrapolado, não obtenção normal garantida. Fórmula e grupo de slots em [dossiê compartilhado](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md).

## Ativação, efeito, consumidores e condições

ATTACK_DAMAGE base registro 2, jogador 1, [0,2048]. ADD_VALUE m soma ao d=base+ΣADD_VALUE antes de multiplicadores base/total e clamp. Sem exclusividade com Murderous no JSON (geração ainda sujeita a regras); o ganho efetivo pode diferir de m por outros multiplicadores. Consumidores player attack e mob tryAttack descritos § Dano base, mesma carga/encantamentos/crítico/mitigação, não dano final fixo nem aumento de todo feitiço ou flecha. Sem dano separado, tipo novo, cast, cooldown, mana ou projétil.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
