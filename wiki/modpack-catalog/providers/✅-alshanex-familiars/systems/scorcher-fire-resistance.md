# Scorcher Fire Resistance

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico estático certificado**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.ScorcherPetEntity.tick()V`.

A cada 5 ticks, summoner resolvido com horizontalDistanceSqr <400 recebe solicitação de FIRE_RESISTANCE com 500 ticks se ausente ou 500-D se presente com D<500; D>=500 pula aplicação. O próprio familiar recebe solicitação de 20 ticks. Amplificador 0, flags false/false/true, retorno descartado (@5–156). Não há gate explícito de lado no trecho.

## Parâmetros, custos, targeting e integração

Sem mana ou consumível explícito; efeito vanilla de resistência a fogo, não resistência universal a dano. Não afirmar extensão aditiva: a duração efetiva depende do merge e aceitação do host. QA: duração e amplificadores preexistentes, raio horizontal, fontes de dano de fogo.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `f74ee504a9e943f570edb552f17a63c7cacc7d62d90938b134f92e49abb9000f`; corpo JVM SHA-256 `1d651c571600060720aca47b1d6ba6d59fcbe5e73360d36d720ebd868efa3585`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
