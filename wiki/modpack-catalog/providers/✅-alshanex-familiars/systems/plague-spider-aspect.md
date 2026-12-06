# Plague Spider Aspect

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico parcial**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.PlaguePetEntity.tick()V`.

A cada 8 ticks, summoner resolvido com horizontalDistanceSqr <400 recebe SPIDER_ASPECT: duração 500 se ausente ou 500-D se D<500. D>=500 não solicita. Próprio familiar recebe duração 15 ticks. Amplificador 0 e flags false/false/true; retorno descartado (@71–213).

## Parâmetros, custos, targeting e integração

Sem custo explícito. Falta verificar consumidor de SPIDER_ASPECT do Iron’s e merge de efeito; não afirmar escalada, movimento ou renovação cumulativa apenas pelo nome.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `137165ab7bea8d36a77a4672fa2c355123b64ccc2724635240604e9d77c8ce51`; corpo JVM SHA-256 `29fe2f0809c98e9eae0944bdda0f86dc00dc8ae1e9d793354868755fcda45a2e`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
