# Enderman Teleport Suppression

**✅ Contrato técnico estático — Alshanex Familiars 5.1.**

## Identidade, produtor e parâmetros observados

Método `net/alshanex/alshanex_familiars/event/ServerEvents.onEnderTeleport(Lnet/neoforged/neoforge/event/entity/EntityTeleportEvent$EnderEntity;)V`, class SHA-256 `e4f58cad4b57043ecf89b5692d98dd61315464528a633ecbb06a26647304d9fa`, code SHA-256 `982b149973485e17fa2366e31d80a38d048c88310b233b345d4208c9b9a3db48`. @1–20 exige EnderMan. @22–61 obtém nível, blockPosition e centro do bloco, AABB.ofSize com três dimensões de 20 blocos (10×2), não esfera nem alcance euclidiano. @64 consulta entidades por classe, @71–81 cancela evento se lista não vazia. Classe literal demonstrada no fechamento abaixo. Não há débito de mana ou item demonstrado. Cancelamento de teleporte não equivale a dano, cast ou kill.

## Limites e validação

[Publisher 5.1](../PUBLISHER-5.1-INVENTORY.md) · [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), saída ALSHANEX_51_NEXT/RESOURCE e inventário de classes. Sem hook mutador, NO_MUTATION, fail-closed; QA físico não testado. Contrato estático do cancelamento, não da execução de qualquer teleporte.

## Fechamento estático — publisher 5.1

@37 `ldc` resolve `net/alshanex/alshanex_familiars/entity/DragonWarriorPetEntity`. @64 usa `Level.getEntitiesOfClass(Class,AABB)` sem predicado adicional; @71–81 cancela `EntityTeleportEvent.EnderEntity` quando a lista não é vazia. Não há filtro explícito de owner, domesticação ou cooldown; não atribuir o cancelamento ao dono. `ServerEvents` tem RuntimeVisibleAnnotations EventBusSubscriber(modid=alshanex_familiars), método onEnderTeleport com SubscribeEvent. Esse evento não é todo teleporte de qualquer entidade: exige EnderMan e o tipo de evento nativo. Não cancelar outras rotas por analogia.

[Replay SHA-exato 47891099803 / job 146881264135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135), success. Reproduzir com `python3 docs/qa/alshanex_51_switcheroo.py --alshanex <publisher-5.1.jar> --irons <publisher-3.16.4.jar> --familiarslib <publisher-2.1.jar> --verify`; consultar `ALSHANEX_51_NEXT`, `ALSHANEX_51_RESOURCE` e `ALSHANEX_51_EVENT_METADATA`. Versão Minecraft 1.21.1, NeoForge, Java 21; modlist declarada, hash físico instalado não demonstrado. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
