# Beheading — `ars_elemental:beheading`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Tipo de dano declarado em `data/ars_elemental/damage_type/beheading.json`.

## Gatilho e fluxo nativo

`CutMixin.attemptDamage` @2–87 seleciona `ModRegistry.CUT` em `CompatUtils.airCheck` e usa `ANFakePlayer.getOrFakePlayer`.

## Parâmetros e condições

`DamageEvents.vorpalCut(SpellDamageEvent.Post)` exige vítima viva por tipo, vida ≤0 e fonte CUT. Para Player prepara cabeça com perfil e chance bruta 20. Nos demais usa a primeira receita `head_cut` do mob. Padrões 10 para Creeper, Skeleton e Zombie, 20 para Ender Dragon e 5 para Wither Skeleton. @204–260 testa `nextInt(100) ≤ chance` e sai no primeiro sucesso. O índice inicia −1 e avança enquanto menor que `min(3,luck)`, até quatro sorteios nos níveis usuais. Exaustão 0.1, mensagem `cut` e escala `when_caused_by_living_non_player`. Inclusões declaradas pelo addon em `minecraft:always_hurts_ender_dragons`, `neoforge:is_magic`, `sauce:air_damage`.

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

As tags são resolvidas após reload. O registro não possui projétil, raio, custo ou estado de cast. O produtor usa o seu próprio valor. Em buildDamageSource com substituição por ANFakePlayer para não jogador, o crédito de combate requer confirmar o owner real. [Reduções](../HOST-CONSUMERS.md). A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar jogador e fonte indireta, tags, bypass, mitigação e morte.
