# LightningLureEffect — `ars_elemental:static_charged`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Pede relâmpagos na expiração do efeito.

## Gatilho e fluxo nativo

`ModPotions.<clinit>` registra `LightningLureEffect` em MOB_EFFECT. `EffectDischarge`, `EffectSpark` e `ShockPerk` são produtores. `shouldApplyEffectTickThisTick` exige duração restante 1. `applyEffectTick` @0–19 pede amp + 1 relâmpagos. `fallLightning` @0–56 cria LightningBolt, retorna se nulo, move ao centro inferior do bloco da vítima e tenta inserção.

## Parâmetros e condições

A causa é o próprio portador se for ServerPlayer, caso contrário nula. O raio mantém a mecânica nativa. `ModPotions.addBrewingRecipes` @35–66 usa Flashpine Pod com Awkward e depois Glowstone Dust. As fábricas de Shock e Long Shock aplicam, respectivamente, 600 e 400 ticks. Não inverter pela nomenclatura.

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O portador e a duração restante vêm da instância ativa. A origem define a duração quando o estado não fixa tempo próprio. O host conduz atualização, sincronização e expiração. Referências adicionais não são prova de restauração após mudança de dimensão. N/A cooldown, projétil e cast autônomos do status. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar dispel com expiração, quantidade de raios, dono e proteção do mundo.
