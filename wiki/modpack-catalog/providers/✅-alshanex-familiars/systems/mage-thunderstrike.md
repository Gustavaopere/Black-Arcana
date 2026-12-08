# Mage Thunderstrike

**✅ Contrato técnico estático certificado — Alshanex Familiars 5.1.**

## Identidade e ativação

MagePetEntity.registerGoals()V, prioridade 10. Método `MagePetEntity.registerGoals()V`, class SHA-256 `c034d3e9df52dc483daf17df2ff32cc881252549dc7a3be0c1f4daadf17fb4a1`, code SHA-256 `b438afa897be097ffa7d14dfe0d6736b5392f1ffb986f54ffb0d5773503da7d4`. [Inventário do publisher](../PUBLISHER-5.1-INVENTORY.md). Mecânica nativa independente de perks.

## Cadeia causal, parâmetros e alvo

`canUse`: exige referência de creeper ainda nula, movimento habilitado, pet não imóvel e `canExecuteGoalsInHouse()`. Consulta Creeper na AABB do pet inflada em 15 blocos; predicado exclui powered; mínimo por `Entity.distanceTo` (bindings @68 e @90). `canContinueToUse`: alvo vivo, não powered e autorização de goals na casa. `start` navega ao alvo a velocidade 1; `stop` limpa a referência. Em `tick`, distância <8, look 10/10; se alvo ainda não powered e level é ServerLevel, anima interação, cria LIGHTNING_BOLT, marca visualOnly=true e damage=0, posiciona nas coordenadas do creeper, solicita addFreshEntity (retorno descartado) e chama `Creeper.thunderHit(ServerLevel,LightningBolt)` diretamente @156. Se distância >=8, retoma navegação a velocidade 1. Não é ataque de magia de raio contra inimigos genéricos: é a solicitação nativa de eletrificação do creeper.

## Custos, autoridade e integração

Não há débito de mana, consumível, sorteio ou cooldown explícito nesse goal. O resultado de thunderHit e spawn pertence ao vanilla; nenhuma garantia de sucesso físico.

O provider/host continua autoridade. NO_MUTATION, fail-closed; mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não creditar Mastery por tentativa ou mera observação de evento. Identidade física instalada não verificada.

## Evidência reproduzível

Publisher 5.1, CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; consumidor FamiliarsLib 2.1 (CF 9681334) quando aplicável. [Replay 47891099803 / job 146881264135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135), success, saída ALSHANEX_51_NEXT, incluindo anchors e bindings. Classe `net/alshanex/familiarslib/util/familiars/FamiliarGoals$ThunderstrikeGoal` SHA-256 `c80743e9b8dccebbf4815b8f56ab7696dbaab9f087b9fb0d8f7e3dc9010b3cf0`.

| Método JVM | SHA-256 do corpo |
|---|---|
| `<init>(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;)V` | `9f1a57dcbdbb733971214952219b6cc20419be07b9fbc92226d0c1f1b4124a00` |
| `canUse()Z` | `a6fd787f362c047e6b6794b6d357dc704cb0b984ee63ab21eeb39d482e24719d` |
| `canContinueToUse()Z` | `5443d30ac02231f1bc181122fee1bcdb3cac4bc26e8f4ed620736c5343af9ee5` |
| `start()V` | `4163c71d094e5a1869aae93fc4cf21c333ad47d905a4394a666ba5ab5991aee2` |
| `tick()V` | `33b78b2311b1813f566f89e259b95d9fb16ed89b38102fb4d995f85e0bc88565` |
| `stop()V` | `d81642081cd1e942ed477ea5bcf174db938ab2164866f2b8cc8fe36a2d3328b6` |
| `lambda$canUse$0(Lnet/minecraft/world/entity/monster/Creeper;)Z` | `14eb201da082d7da98674fe25d236ead2e8588ace30d39a607f31fb754c51879` |
