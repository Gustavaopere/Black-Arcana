# Summoner Vision Protection

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico estático certificado**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.SummonerPetEntity.tick()V`.

Exige summoner não nulo, tickCount % 5 == 0 e horizontalDistanceSqr <400 (@5–34). Solicita NIGHT_VISION com 500 ticks se ausente ou 500-D se duração D<500; D>=500 pula aplicação. Amplificador 0, flags false/false/true. Em seguida, independentemente, testa BLINDNESS e DARKNESS e para cada efeito presente dispara animação e removeEffect (@136–203). Retornos descartados.

## Parâmetros, custos, targeting e integração

Alvo exclusivamente dono resolvido no trecho. Sem mana, item ou cooldown explícito; raio horizontal <20. Host vanilla decide merge e remoção efetiva; não declarar imunidade contínua. QA: efeitos reaplicados, duração preexistente e borda.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `2dee019a76d06e5d6bfadf83a3106b1114fc94c597b9002f838f99e7678bdb05`; corpo JVM SHA-256 `502553c0aa3f406b7ad3c17c07d1df6ab7665ca0f2ffc7397732d493d40e2727`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
