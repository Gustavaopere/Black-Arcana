# Thread Spore — `ars_elemental:thread_spore`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Thread de armadura que tenta aplicar um status na resolução de dano.

## Gatilho e fluxo nativo

`ArsNouveauRegistry.registerPerks` @0 → `SporePerk.INSTANCE`. `PerkEvents.preEffectResolve` @1–13 do host itera `PerkUtil.getPerksFromLiving(shooter)` e despacha cada `IEffectResolvePerk.onEffectPreResolve`. No callback @1–99 exige `IDamageEffect`, `EntityHitResult` e vítima viva do tipo LivingEntity diferente do shooter. A solicitação de efeito antecede a resolução, sem exigir acerto final confirmado.

## Parâmetros e condições

Se `IDamageEffect.canDamage` recusa, somente `EffectSpores.INSTANCE` pode seguir por `simplifiedCanDamage` (saúde positiva e sem aliança). @129–174 escolhe Hunger para cura/dano invertidos ou Poison nos demais. Duração `100 × slot.value` ticks e amplificador `slot.value − 1`.

`data/ars_elemental/recipe/thread_spore.json` · `ars_nouveau:enchanting_apparatus`. Centro `ars_nouveau:blank_thread`, pedestais 2 × `ars_nouveau:earth_essence` + `minecraft:spore_blossom` + `minecraft:spider_eye`. Source de fabricação `0`. `keepNbtOfReagent=false`.

## Estado e interoperabilidade

O host guarda instâncias em `ARMOR_PERKS` por pilha e resolve o slot equipado. N/A nova mana, cooldown, alcance ou projétil. O ataque original fornece a vítima e autoria. Observar slot, evento e aplicação efetiva, respeitando imunidades e cancelamento. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar slots 1, 2, 3, duas peças, imunidade e evento cancelado.
