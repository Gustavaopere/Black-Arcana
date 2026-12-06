# Enderman Teleport Suppression

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade, produtor e parâmetros observados

Método `net/alshanex/alshanex_familiars/event/ServerEvents.onEnderTeleport(Lnet/neoforged/neoforge/event/entity/EntityTeleportEvent$EnderEntity;)V`, class SHA-256 `e4f58cad4b57043ecf89b5692d98dd61315464528a633ecbb06a26647304d9fa`, code SHA-256 `982b149973485e17fa2366e31d80a38d048c88310b233b345d4208c9b9a3db48`. @1–20 exige EnderMan. @22–61 obtém nível, blockPosition e centro do bloco, AABB.ofSize com três dimensões de 20 blocos (10×2), não esfera nem alcance euclidiano. @64 consulta entidades por classe, @71–81 cancela evento se lista não vazia. Falta classe literal passada ao query; não atribuir a um pet particular sem a prova complementar. Não há débito de mana ou item demonstrado. Cancelamento de teleporte não equivale a dano, cast ou kill.

## Limites e validação

[Publisher 5.1](../PUBLISHER-5.1-INVENTORY.md) · [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), saída ALSHANEX_51_NEXT/RESOURCE e inventário de classes. Sem hook mutador, NO_MUTATION, fail-closed; QA físico não testado. Manter parcial até resolver consumidores e condições indicados.
