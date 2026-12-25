# VenomEffect — `ars_elemental:venom`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Solicita dano periódico do tipo [poison](../damage/poison.md).

## Gatilho e fluxo nativo

`ModPotions.<clinit>` registra `VenomEffect` em MOB_EFFECT. `EffectSpores` e `EffectEnvenom` são consumidores e produtores. `VenomEffect.applyEffectTick` @2–22 chama hurt com `2 + 0,25 × amplificador`. O retorno é descartado.

## Parâmetros e condições

`shouldApplyEffectTickThisTick` escolhe intervalo 20 para amp 0, 10 para 1 e `32 >> amp` nos demais. Com intervalo zero ou duração restante divisível pelo intervalo aplica o tick. Não há passagem explícita de um atacante ao helper de fonte.

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O portador e a duração restante vêm da instância ativa. A origem define a duração quando o estado não fixa tempo próprio. O host conduz atualização, sincronização e expiração. Referências adicionais não são prova de restauração após mudança de dimensão. N/A cooldown, projétil e cast autônomos do status. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve testar amp 0, 1, 2 e 6, morte e crédito em dano periódico.
