# Thread Summon — `ars_elemental:thread_summon`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Thread de armadura que altera dano de invocação e intercepta a duração da penalidade.

## Gatilho e fluxo nativo

`ArsNouveauRegistry.registerPerks` @14 → `SummonPerk.INSTANCE`. `applyAttributeModifiers` @1–25 acrescenta `SUMMON_POWER` com ID `ars_elemental:summon_power`, operação ADD_VALUE de `slot.value − 1`. Mesmo ID não assegura soma entre peças.

## Parâmetros e condições

`SummonEvents.summonPowerup(LivingDamageEvent.Pre)` @1–67 em ServerLevel, se `source.getEntity()` é `ISummon` de Player, soma o valor corrente de `SUMMON_POWER` do dono ao dano proposto. `summonSickReduction` @1–36 reconhece Summoning Sickness em `MobEffectEvent.Added` e grava `duração × (1 − maxSlot / 10)`. `PerkUtil.countForPerk` @0–117 usa o maior valor equipado. `idiv` @33 trunca, logo slots positivos até 9 deixam a duração inalterada. Não aplicar os 10% por tier descritos como intenção.

`data/ars_elemental/recipe/thread_summon.json` · `ars_nouveau:enchanting_apparatus`. Centro `ars_nouveau:blank_thread`, pedestais 2 × `ars_nouveau:conjuration_essence` + `minecraft:echo_shard` + 2 × `#ars_nouveau:wilden_drop`. Source de fabricação `0`. `keepNbtOfReagent=false`.

## Estado e interoperabilidade

O host guarda instâncias em `ARMOR_PERKS` por pilha e resolve o slot equipado. N/A nova mana, cooldown, alcance ou projétil. O ataque original fornece a vítima e autoria. Observar slot, evento e aplicação efetiva, respeitando imunidades e cancelamento. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar slots 1, 2, 3, duas peças, imunidade e evento cancelado.
