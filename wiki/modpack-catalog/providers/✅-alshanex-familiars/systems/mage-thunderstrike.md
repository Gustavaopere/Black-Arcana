# Mage Thunderstrike

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `MagePetEntity.registerGoals()V`, class SHA-256 `c034d3e9df52dc483daf17df2ff32cc881252549dc7a3be0c1f4daadf17fb4a1`, code SHA-256 `b438afa897be097ffa7d14dfe0d6736b5392f1ffb986f54ffb0d5773503da7d4`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@54–67 registra FamiliarGoals$ThunderstrikeGoal(AbstractSpellCastingPet), prioridade 10. Distinto de ApplyRandomEffectGoal e do ataque mágico normal. Consumidor FamiliarsLib 2.1 ainda não inspecionado; não inventar condição meteorológica, dano, raio, owner, chance ou cooldown.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.
