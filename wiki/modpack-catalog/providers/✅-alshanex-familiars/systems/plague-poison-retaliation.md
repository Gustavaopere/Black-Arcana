# Plague Poison Retaliation

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico estático certificado**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.event.ServerEvents.onDamageTaken(Lnet/neoforged/neoforge/event/entity/living/LivingDamageEvent$Pre;)V`.

Ramo @46–119 de LivingDamageEvent.Pre: vítima PlaguePetEntity, DamageSource.getEntity não nula e LivingEntity. Solicita POISON por 100 ticks, amplificador 2 (nível III), construtor de dois inteiros; retorno descartado. Dispara animação block. Não existe gate explícito de valor de dano, dono ou facção nesse ramo.

## Parâmetros, custos, targeting e integração

Alvo é a entidade causadora da fonte, não necessariamente projétil direto. Sem consumo, mana, chance ou cooldown explícitos. Efeito vanilla decide aceitação, duração e dano; não atribuir kill antes de resultado. QA: fontes indiretas, imunidades e cancelamento posterior.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `e4f58cad4b57043ecf89b5692d98dd61315464528a633ecbb06a26647304d9fa`; corpo JVM SHA-256 `599eedc520f2c123c344b04e7709efb288f90e3e417c27ba2f009467c3e066a4`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
