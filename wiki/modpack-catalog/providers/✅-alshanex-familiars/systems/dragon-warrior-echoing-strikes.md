# Dragon Warrior Echoing Strikes

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico parcial**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.DragonWarriorPetEntity.tick()V`.

A cada 5 ticks (@97–102), consulta ECHOING_STRIKES próprio. Ausente: solicita efeito 500 ticks, amplificador 0, flags false/false/false. Presente com duração D < 500: solicita 500-D; D >= 500 não solicita. Retorno addEffect descartado (@106–188). Não há gate de lado explícito nesse trecho.

## Parâmetros, custos, targeting e integração

Sem mana ou item explícito. A duração solicitada não é garantia de renovação cumulativa. Falta consumidor do efeito do Iron’s, fórmula de dano adicional e semântica de merge; não promover a contrato completo.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `0caee62f1146c91db9519150cbfc700c4d9d1072c9c85df92b5d8b1b52404c97`; corpo JVM SHA-256 `fd2104a0e19b1a53d69bdf9c09f72699c75e5ac83559aae24a58b5757378694b`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
