# WaterGraveEffect — `ars_elemental:watery_grave`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Empurra verticalmente e reduz o ar do alvo.

## Gatilho e fluxo nativo

`ModPotions.<clinit>` registra `WaterGraveEffect` em MOB_EFFECT. `EffectWaterGrave.onResolveEntity` fornece o estado. `applyEffectTick` @1–85 em cada tick usa o ramo especial se não está no chão e `isInWaterRainOrBubble`.

## Parâmetros e condições

Nesse ramo preserva X/Z, define `vy=min(−0,5,vy−0,03)` e pede `ar=max(−19,ar−5×(1+amp))`. Fora dele pede `ar−5` sem o mesmo piso. O dano posterior segue o host. [Duração](../glyphs/watery-grave.md).

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O portador e a duração restante vêm da instância ativa. A origem define a duração quando o estado não fixa tempo próprio. O host conduz atualização, sincronização e expiração. Referências adicionais não são prova de restauração após mudança de dimensão. N/A cooldown, projétil e cast autônomos do status. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve testar chão, coluna de bolhas, chuva, respiração e queda rápida.
