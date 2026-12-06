# Cleric Zombie Conversion

**Alshanex Familiars 5.1 · mecânica nativa independente · contrato técnico parcial**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.ClericPetEntity.tick()V`.

Exige summoner resolvido, cadência de 40 ticks, AABB própria inflada em 10. Consulta ZombieVillager com predicado lambda$tick$2, escolhe mínimo por Entity.distanceTo (bindings @38 e @52), mira com parâmetros 10/10, anima e solicita SLOWNESS por 400 ticks, amplificador 5, flags false/false/true, seguida de startConverting(ownerUUID,400).

## Parâmetros, custos, targeting e integração

Sem débito explícito nesse caminho. Conversão vanilla e seu resultado final não equivalem a kill. Falta corpo do predicado lambda$tick$2 e verificação da elegibilidade e conversão efetiva; não presumir filtro de fraqueza ou estado anterior.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `34199d69981a9ab9ebb27a85da0b5762bbb16bf6a02cdf6bce93eec00e467b67`; corpo JVM SHA-256 `50ea60b839eafb92fc6722cef3d7d9b3493356c66946aa516f9096936f34ca6f`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.
