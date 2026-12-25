# SlipFeetEffect — `ars_elemental:slip_feet`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Aumenta a fricção devolvida ao cálculo de movimento.

## Gatilho e fluxo nativo

`ModPotions.<clinit>` registra `SlipFeetEffect` em MOB_EFFECT. `EffectSlipper.onResolveEntity` aplica `ICE_SLIDE`. `LivingEntityMixin.wrapFriction` @23–59 consulta a operação original e testa a presença do efeito.

## Parâmetros e condições

Com status, para fricção f usa `clamp(f + 0,38, f, 1,075)`. O ramo não lê o amplificador. O valor não é a velocidade final da entidade. [Aplicação](../glyphs/sliding.md).

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O portador e a duração restante vêm da instância ativa. A origem define a duração quando o estado não fixa tempo próprio. O host conduz atualização, sincronização e expiração. Referências adicionais não são prova de restauração após mudança de dimensão. N/A cooldown, projétil e cast autônomos do status. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve medir piso comum, gelo, desaceleração e posição sincronizada.
