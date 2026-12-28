# EnthrallEffect — `ars_elemental:enthralled`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Liga uma criatura ao dono transportado pelo efeito.

## Gatilho e fluxo nativo

`ModPotions.<clinit>` registra `EnthrallEffect` em MOB_EFFECT. `EffectCharm` produz `EntityCarryMEI`. `onEffectAdded` @7–34 usa o owner para `EnthrallUtil.permanentEnthrall`. O helper de Sauce escreve o UUID em `sauce:thrall` e para Mob marca persistência.

## Parâmetros e condições

`shouldApplyEffectTickThisTick` pede processamento em duração restante 1. `applyEffectTick` remove a chave. O listener `onRemove` remove a chave nos dados da entidade consultada sem testar o tipo do efeito removido neste método. Não há limpeza explícita de `setPersistenceRequired`. [Condições de Charm](../glyphs/charm.md).

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O portador e a duração restante vêm da instância ativa. A origem define a duração quando o estado não fixa tempo próprio. O host conduz atualização, sincronização e expiração. Referências adicionais não são prova de restauração após mudança de dimensão. N/A cooldown, projétil e cast autônomos do status. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve remover outro efeito, salvar e reabrir o mundo, comparar dono e UUID.
