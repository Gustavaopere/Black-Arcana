# Bard Melody Transformation

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `TunesCompatEvents.handleBardSpellCast(Lio/redspace/ironsspellbooks/api/events/SpellOnCastEvent;Lnet/minecraft/server/level/ServerPlayer;)V`, class SHA-256 `8d92359421dbc7d852fc07c5de50d1af41b22cdd7683f5334979b553444cd63f`, code SHA-256 `176a3107d618038bdcd0c7757f3d17c73e67dd15eae35e2a65df064101063625`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@0–21 resolve escola tunes_n_tomes:melody e holder BARD_PET; @23–46 exige BARD_HARP na mão principal e identidade de escola. @49–104 consulta AABB posição do jogador ±4 em três eixos; predicado lambda$handleBardSpellCast$0 (hash 15e2d22ce03cf1c48555afa5051bc23a57d2ef76b8fe4763489e1829cf0d2498) exige AbstractSpellCastingPet sem summoner e distância horizontal quadrática <16. @114 itera todos os resultados. lambda$handleBardSpellCast$1 (hash f43ed98707dae134b856da0646b07d2d6c5932f4d265bfb85620d1f5c452c012) cria BardPetEntity no nível do jogador, copia XYZ e yaw, chama addFreshEntity e descarta retorno, emite Blastwave e remove a entidade original com DISCARDED @96–99. Não há rollback demonstrado; não equivale a domesticação ou transferência de owner/atributos. Falta resolver classe literal do query e ligação do evento ao dispatcher/registro condicional. Custo adicional de mana/item não aparece no método; custo original do cast pertence ao host.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.
