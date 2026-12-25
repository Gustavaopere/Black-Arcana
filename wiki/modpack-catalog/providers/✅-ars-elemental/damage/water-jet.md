# Water_Jet — `ars_elemental:water_jet`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Tipo de dano declarado em `data/ars_elemental/damage_type/water_jet.json`.

## Gatilho e fluxo nativo

`EffectWaterJet.buildDamageSource` @1–24 escolhe WATER_JET.

## Parâmetros e condições

[Water Jet](../glyphs/water-jet.md) fornece os parâmetros do jato. A tag de bypass de armadura não garante ausência de outras reduções. Exaustão 0.1, mensagem `water_jet` e escala `when_caused_by_living_non_player`. Inclusões declaradas pelo addon em `minecraft:bypasses_armor`, `neoforge:is_magic`, `sauce:water_damage`.

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

As tags são resolvidas após reload. O registro não possui projétil, raio, custo ou estado de cast. O produtor usa o seu próprio valor. Em buildDamageSource com substituição por ANFakePlayer para não jogador, o crédito de combate requer confirmar o owner real. [Reduções](../HOST-CONSUMERS.md). A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar jogador e fonte indireta, tags, bypass, mitigação e morte.
