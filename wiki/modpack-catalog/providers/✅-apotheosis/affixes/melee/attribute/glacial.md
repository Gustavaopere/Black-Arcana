# Glacial

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Atualização diferencial da versão instalada (04/12/2026)

Registry apotheosis:affix, ID apotheosis:melee/attribute/glacial, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. Recurso data/apotheosis/affixes/melee/attribute/glacial.json; SHA-256 atual f067ff94348e84d1aea4b672bd05d333348325ba07b907825f81208642cc59b0, histórico f067ff94348e84d1aea4b672bd05d333348325ba07b907825f81208642cc59b0; JSON semanticamente igual. Definição stock: {"attribute": "apothic_attributes:cold_damage", "categories": ["apotheosis:melee_weapon", "apotheosis:trident"], "definition": {"affix_type": "stat", "exclusive_set": ["apotheosis:melee/attribute/infernal"], "weights": {"quality": 0.1, "weight": 25}}, "operation": "add_value", "type": "apotheosis:attribute", "values": {"apotheosis:epic": {"max": 6.0, "min": 4.0, "step": 0.25}, "apotheosis:mythic": {"max": 10.0, "min": 4.0, "step": 0.25}, "apotheosis:rare": {"max": 5.0, "min": 2.0, "step": 0.25}, "apotheosis:uncommon": {"max": 4.0, "min": 2.0, "step": 0.25}}}.

COLD_DAMAGE, RangedAttribute base 0, faixa [0,1000], sync, ADD_VALUE; melee_weapon/trident MAINHAND, Uncommon–Mythic; exclusão bilateral com Infernal na seleção. q=atributo efetivo vivo (HP), D=q*s ajustado por sweep. Tipo apothic_attributes:cold_damage, exhaustion .1, scaling when_caused_by_living_non_player; stock magic, bypasses_armor, não is_freezing, não is_fire nem physical. Não excluído do crítico AA pelo tag stock. Não presumir imunidade de congelamento. Após hurt retornar true, callback applyPostColdDamage usa D solicitado, não delta real de HP: duração int(min(150,15*D)) ticks, A=max(0,Mth.log2(round(D/5))); para inteiro positivo log2 é floor(log2), zero limitado a 0. addEffect(MobEffectInstance(MOVEMENT_SLOWDOWN,duração,A)) sem source explícito; retorno ignorado. Slowness usa MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL -0.15000000596046448*(A+1) antes de composição/sanitização; merge, imunidade, eventos e outros modificadores do host continuam aplicáveis. Exemplo D=10: 150 ticks, A=1 (Slowness II), modificador nominal -30%; D=6: 90 ticks, A=0 (-15%). Sem gelo em blocos, projétil, dano periódico de congelamento ou AOE próprios.

Cadeia compartilhada: LivingIncomingDamageEvent LOWEST (servidor, vítima viva, fonte direta LivingEntity e física, noRecurse) -> AuxDmgTracker.executeWith/attackWith -> hurt. Gate q>0.001 e força s>=.55, D=q*s, no sweep min(D,1+r*D); janela por tipo de dano/vítima, callback somente hurt true, restaura estado original de invulnerabilidade. Dano auxiliar pode cancelar ataque original se matar; tipos, autoria, persistência, gates, mitigação, custos e fórmulas no [dossiê físico](../../../EVIDENCE-8.9.0-MELEE-AUXILIARY-DAMAGE.md) e [delta compartilhado](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Sem cast, custo, cooldown, AOE ou projétil próprios; custos nativos do ataque permanecem. AFFIXES/RARITY persistem na stack. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Datapacks e QA física não verificados.

## Registro histórico preservado — versão 8.8.0

As seções seguintes mantêm a evidência histórica de fonte pinada. Em divergência prevalece a seção atual.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e elegibilidade

Provider apotheosis; registry dinâmico `apotheosis:affix`; ID `apotheosis:melee/attribute/glacial`; codec `apotheosis:attribute`, tipo stat. [glacial.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/melee/attribute/glacial.json) blob Git SHA-1 `b7a0beba3a54d8eb8d12c3fe29dd2c864646d0b5`. JAR Apotheosis-1.21.1-8.8.0.jar SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, modlist #30 de 22/09/2026; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; JAR não relido. Atributo `apothic_attributes:cold_damage`, operação `add_value`, categorias `apotheosis:melee_weapon`, `apotheosis:trident`. Peso 25, qualidade 0,1 em todos os tiers. Exclusive set `apotheosis:melee/attribute/infernal`. Elegibilidade exige categoria/raridade; exclusividade bilateral na geração; não inferir chance absoluta.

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

Atributo COLD_DAMAGE base 0, [0,1000], sincronizável; q=atributo efetivo, escala por força de ataque e sweep na rota § Dano auxiliar. Tipo apothic_attributes:cold_damage (exhaustion 0,1, scaling when_caused_by_living_non_player), magic e bypasses_armor stock; não é freezing por declaração desses recursos. Não excluído do crítico pelo tag stock cannot_critically_strike (salvo extensão do pack). Após hurt=true, callback applyPostColdDamage(LivingEntity,LivingEntity,DamageSource,float,float): void usa D=valor enviado a hurt (não delta de vida), duração int(min(150,15D)) ticks, amplificador max(0,log2(round(D/5))) (Mth.log2 inteiro). Aplica Minecraft Slowness (MOVEMENT_SLOWDOWN em Mojang) via addEffect. [StatusEffects.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/effect/StatusEffects.java) Slowness usa MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL −0,15×(amplificador+1); merge/resistência do host, sem garantir aplicação nem dano final. Não congela blocos, não cria projétil, sem AOE próprio.

Afixo passivo da stack; [AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) addModifiers via [AdventureEvents.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) affixModifiers(StackAttributeModifiersEvent); ID por afixo e grupo de slot. MAINHAND para melee/trident, HAND para bow quando elegível. Estado AFFIXES/RARITY, sem owner independente. Alvo primário do modificador é portador; efeitos de combate dependem do host e do alvo de ataque. Não há cast, mana, consumo próprio, cooldown/charges ou projétil novo; custos e condições do ataque nativo continuam. Duração do modificador enquanto equipamento elegível; efeitos secundários quando aplicáveis acima. AOE não criado por este afixo (sweep existente pode consumir atributo). Descrição funcional derivada das fontes, não tradução oficial.

## Interoperabilidade e prova

[MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](../../../MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) reúne cadeia causal e fórmulas compartilhadas, com links imutáveis, limitações e reprodução. Manter autoridade do pipeline nativo e atribuição do dano; não duplicar procs/mitigação/cura. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` (proveniência, não paridade binária), `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Sem prova de configuração instalada, outros mods ou hooks mutadores.
