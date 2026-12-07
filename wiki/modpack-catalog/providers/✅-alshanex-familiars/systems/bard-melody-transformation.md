# Bard Melody Transformation

**✅ Contrato técnico estático — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `TunesCompatEvents.handleBardSpellCast(Lio/redspace/ironsspellbooks/api/events/SpellOnCastEvent;Lnet/minecraft/server/level/ServerPlayer;)V`, class SHA-256 `8d92359421dbc7d852fc07c5de50d1af41b22cdd7683f5334979b553444cd63f`, code SHA-256 `176a3107d618038bdcd0c7757f3d17c73e67dd15eae35e2a65df064101063625`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@0–21 resolve escola tunes_n_tomes:melody e holder BARD_PET; @23–46 exige BARD_HARP na mão principal e identidade de escola. @49–104 consulta AABB posição do jogador ±4 em três eixos; predicado lambda$handleBardSpellCast$0 (hash 15e2d22ce03cf1c48555afa5051bc23a57d2ef76b8fe4763489e1829cf0d2498) exige AbstractSpellCastingPet sem summoner e distância horizontal quadrática <16. @114 itera todos os resultados. lambda$handleBardSpellCast$1 (hash f43ed98707dae134b856da0646b07d2d6c5932f4d265bfb85620d1f5c452c012) cria BardPetEntity no nível do jogador, copia XYZ e yaw, chama addFreshEntity e descarta retorno, emite Blastwave e remove a entidade original com DISCARDED @96–99. Não há rollback demonstrado; não equivale a domesticação ou transferência de owner/atributos. Classe literal e inscrição do handler demonstradas no fechamento abaixo. Dispatcher exato demonstrado no complemento abaixo. Custo adicional de mana/item não aparece no método; custo original do cast pertence ao host.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Contrato estático limitado à transformação original, sem garantia de spawn aceito.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.

## Dispatcher do evento

`ServerEvents.onSpellCasted(Lio/redspace/ironsspellbooks/api/events/SpellOnCastEvent;)V`, class SHA-256 `e4f58cad4b57043ecf89b5692d98dd61315464528a633ecbb06a26647304d9fa`, code SHA-256 `6a222cf8ebe8e449e39a7a9a8a08eb962a06642945dc422c1749cf513afecea8`: @1–13 obtém player e exige ServerPlayer, @18–24 exige lado servidor, @27–30 exige Tunes instalado, @35 delega a TunesCompatEvents.handleBardSpellCast. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523). Não atribuir ao cliente nem a magia de outra escola. As duas lacunas foram fechadas pelo replay abaixo.

## Fechamento estático — publisher 5.1

@56 `ldc` resolve `net/minecraft/world/entity/LivingEntity`. @99–104 usa predicado `lambda$handleBardSpellCast$0`: exige `AbstractSpellCastingPet`, getSummoner()==null e distância horizontal² <16; não é teste de ownerUUID vazio nem prova de que o familiar nunca foi domesticado. @50–53 do consumidor descarta o retorno do spawn; a remoção original @99 não é condicionada a sucesso. Anotações JVM de `ServerEvents`: `RuntimeVisibleAnnotations` EventBusSubscriber(modid=alshanex_familiars), `onSpellCasted` SubscribeEvent; `TunesCompatEvents` não é inscrito autonomamente. Partícula Blastwave usa cor da escola, escala 2 e Y+0,16500000655651093, sem dano nesse caminho. Estado de ownership não é copiado explicitamente. A integração é condicional a Tunes, sem hook homologado.

[Replay SHA-exato 47891099803 / job 146881264135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135), success. Reproduzir com `python3 docs/qa/alshanex_51_switcheroo.py --alshanex <publisher-5.1.jar> --irons <publisher-3.16.4.jar> --familiarslib <publisher-2.1.jar> --verify`; consultar `ALSHANEX_51_NEXT`, `ALSHANEX_51_RESOURCE` e `ALSHANEX_51_EVENT_METADATA`. Versão Minecraft 1.21.1, NeoForge, Java 21; modlist declarada, hash físico instalado não demonstrado. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
