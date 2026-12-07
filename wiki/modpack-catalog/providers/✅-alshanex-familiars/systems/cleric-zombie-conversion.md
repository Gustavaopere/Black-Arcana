# Cleric Zombie Conversion

**✅ Contrato técnico estático — Alshanex Familiars 5.1.**

## Identidade e comportamento

`net.alshanex.alshanex_familiars.entity.ClericPetEntity.tick()V`.

Exige summoner resolvido, cadência de 40 ticks, AABB própria inflada em 10. Consulta ZombieVillager com predicado lambda$tick$2, escolhe mínimo por Entity.distanceTo (bindings @38 e @52), mira com parâmetros 10/10, anima e solicita SLOWNESS por 400 ticks, amplificador 5, flags false/false/true, seguida de startConverting(ownerUUID,400).

## Parâmetros, custos, targeting e integração

Sem débito explícito nesse caminho. Conversão vanilla e seu resultado final não equivalem a kill. Predicado e parâmetros exatos demonstrados no fechamento; resultado final da conversão pertence ao vanilla.

O comportamento pertence ao provider/host original. Não implementar hook mutador, não atribuir Mastery automaticamente. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`.

## Evidência reproduzível

Publisher 5.1 CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe SHA-256 `34199d69981a9ab9ebb27a85da0b5762bbb16bf6a02cdf6bce93eec00e467b67`; corpo JVM SHA-256 `50ea60b839eafb92fc6722cef3d7d9b3493356c66946aa516f9096936f34ca6f`. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523) (`ALSHANEX_51_NEXT`, classe/método acima). A identidade da cópia instalada não foi verificada.

## Fechamento estático — publisher 5.1

`ClericPetEntity.lambda$tick$2(Lnet/minecraft/world/entity/monster/ZombieVillager;)Z`, code SHA-256 `115289a07d150cb63ba647cbcefc211027e81412eca41774f18d5dd2df9efd62`: @1 isConverting, @4–12 devolve !isConverting. @25 de tick resolve literal ZombieVillager; não exige Weakness, Golden Apple nem outro filtro nesse método. @119 addEffect tem retorno descartado @122; @125 getOwnerUUID alimenta startConverting(UUID,400) @131, sem débito. Não há guarda explícita de lado no trecho após super.tick; não declarar que a rotina é chamada exclusivamente no servidor. Resultado final, progressão da conversão e eventuais alterações por outros mods são da mecânica vanilla; não atribuir cura/dano final pela solicitação.

[Replay SHA-exato 47891099803 / job 146881264135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135), success. Reproduzir com `python3 docs/qa/alshanex_51_switcheroo.py --alshanex <publisher-5.1.jar> --irons <publisher-3.16.4.jar> --familiarslib <publisher-2.1.jar> --verify`; consultar `ALSHANEX_51_NEXT`, `ALSHANEX_51_RESOURCE` e `ALSHANEX_51_EVENT_METADATA`. Versão Minecraft 1.21.1, NeoForge, Java 21; modlist declarada, hash físico instalado não demonstrado. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
