# Scorcher Fire Retaliation

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico estático certificado**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.event.ServerEvents.onDamageTaken(Lnet/neoforged/neoforge/event/entity/living/LivingDamageEvent$Pre;)V`.

Ramo @1–43 de LivingDamageEvent.Pre: vítima ScorcherPetEntity, DamageSource.getEntity não nula e LivingEntity. Chama setRemainingFireTicks(100) na entidade causadora. Sem teste de dano positivo, facção ou dono nesse ramo.

## Parâmetros, custos, targeting e integração

Solicita 100 ticks de fogo (5 segundos nominais), não soma 100 ao contador nem garante dano. Sem chance, custo, mana ou cooldown explícito. Host vanilla e outros eventos determinam dano/aceitação. QA: fogo anterior, imunidade, atacante indireto, evento cancelado.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `e4f58cad4b57043ecf89b5692d98dd61315464528a633ecbb06a26647304d9fa`; corpo JVM SHA-256 `599eedc520f2c123c344b04e7709efb288f90e3e417c27ba2f009467c3e066a4`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
