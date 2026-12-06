# Frostling Frost Protection

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico parcial**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.FrostlingPetEntity.tick()V`.

Cadência de 8 ticks; summoner presente com horizontalDistanceSqr <400 recebe remoção de CHILLED, chamada applyFrostWalkerEffect, setTicksFrozen(0) e setIsInPowderSnow(false). O próprio familiar também recebe remoção de CHILLED, reset de congelamento e chamada applyFrostWalkerEffect.

## Parâmetros, custos, targeting e integração

Sem mana explícita. Falta corpo de applyFrostWalkerEffect, incluindo geometria, filtros de bloco, duração e autoridade de alterações do mundo. Não deduzir equivalência com encantamento Frost Walker vanilla.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `f9ef78454736cd87dc35723bc527b0d0e3ab174a8de2f700d776b6c28ef2203c`; corpo JVM SHA-256 `c73e8c8dd3bc266da5bd87ef27724ca0be964ee0f3efbdf14825bae4ee98b717`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
