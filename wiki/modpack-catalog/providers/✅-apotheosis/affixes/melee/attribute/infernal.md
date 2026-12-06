# Infernal

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/attribute/infernal, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/attribute/infernal.json; SHA-256 atual 75fadcbc14398a5853d2075d6bf4f60b7537029caff46caf0ed4f237cbda058a, histórico 75fadcbc14398a5853d2075d6bf4f60b7537029caff46caf0ed4f237cbda058a; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:fire_damage", "categories": ["apotheosis:melee_weapon", "apotheosis:trident"], "definition": {"affix_type": "stat", "exclusive_set": ["apotheosis:melee/attribute/glacial"], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:epic": {"max": 6.0, "min": 4.0, "step": 0.25}, "apotheosis:mythic": {"max": 10.0, "min": 4.0, "step": 0.25}, "apotheosis:rare": {"max": 5.0, "min": 2.0, "step": 0.25}, "apotheosis:uncommon": {"max": 4.0, "min": 2.0, "step": 0.25}}}.

FIRE_DAMAGE, RangedAttribute base 0, faixa [0,1000], sync, ADD_VALUE; melee_weapon/trident MAINHAND, Uncommon–Mythic; exclusão bilateral com Glacial na seleção. q=atributo efetivo vivo, D=q*s ajustado por sweep. Tipo apothic_attributes:fire_damage, exhaustion .1, scaling when_caused_by_living_non_player; stock magic e bypasses_armor, não incluído em is_fire nem physical. Não excluído de crítico AA pelo tag stock. Dano direto mágico não é automaticamente bloqueado pelo gate IS_FIRE/Fire Resistance; outras imunidades/eventos podem rejeitar. Após hurt true, applyPostFireDamage soma int(10*D) ao remainingFireTicks existente usando setter direto, não delta de HP, sem cap explícito próprio, sem ignição via igniteForTicks/BURNING_TIME. Exemplo D=6, contador 20: passa a 80 ticks (nominal 4 s restantes a 20 TPS). Contador inicial pode ser negativo; soma não garante ignição. Entity.baseTick server aplica onFire com 1 HP solicitado a cada múltiplo positivo de 20 fora de lava, decrementa 1 por tick; fireImmune decrementa 4 e clearFire se negativo; ambiente/estado host pode apagar. onFire é fonte separada sem novo owner explícito do afixo, sujeita à resistência ao fogo. Entity.saveWithoutId persiste Fire como short (conversão i2s), load usa getShort; não garantir persistência exata de inteiro fora de faixa short. Sem novo projétil ou AOE.

Cadeia compartilhada: LivingIncomingDamageEvent LOWEST (servidor, vítima viva, fonte direta LivingEntity e física, noRecurse) -> AuxDmgTracker.executeWith/attackWith -> hurt. Gate q>0.001 e força s>=.55, D=q*s, no sweep min(D,1+r*D); janela por tipo de dano/vítima, callback somente hurt true, restaura estado original de invulnerabilidade. Dano auxiliar pode cancelar ataque original se matar; tipos, autoria, persistência, gates, mitigação, custos e fórmulas no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-AUXILIARY-DAMAGE.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Sem cast, custo, cooldown, AOE ou projétil próprios; custos nativos do ataque permanecem. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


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
