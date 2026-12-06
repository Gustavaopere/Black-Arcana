# Plague Poison Cleansing

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico estático certificado**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.PlaguePetEntity.tick()V`.

A cada 8 ticks (@5–11), se summoner resolvido com horizontalDistanceSqr <400 e POISON presente, solicita removeEffect(POISON) no dono (@15–61). Depois chama removeEffect(POISON) no próprio familiar sem esse gate (@63–69). Retornos descartados. Não há teste explícito de lado nessa rotina.

## Parâmetros, custos, targeting e integração

Raio horizontal estritamente inferior a 20 blocos, sem limite vertical explícito nesse cálculo. Sem mana ou item explícito. Não é imunidade absoluta entre ticks. Separado de Spider Aspect e da retaliação. Host decide remoção efetiva; QA: borda, reaplicação e imunidades.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `137165ab7bea8d36a77a4672fa2c355123b64ccc2724635240604e9d77c8ce51`; corpo JVM SHA-256 `29fe2f0809c98e9eae0944bdda0f86dc00dc8ae1e9d793354868755fcda45a2e`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
