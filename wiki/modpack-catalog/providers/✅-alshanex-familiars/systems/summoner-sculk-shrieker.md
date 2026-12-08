# Summoner Sculk Shrieker

**✅ Contrato técnico estático certificado — Alshanex Familiars 5.1.**

## Identidade e ativação

SummonerPetEntity.registerGoals()V, prioridade 3; binding @20 aponta AbstractSpellCastingPet.getSummoner()LivingEntity; radius=10. Método `SummonerPetEntity.registerGoals()V`, class SHA-256 `2dee019a76d06e5d6bfadf83a3106b1114fc94c597b9002f838f99e7678bdb05`, code SHA-256 `880057cb2165d50a1ec99996a944b352fd0370d414b8bde4cf4b73ebc3a32d23`. [Inventário do publisher](../PUBLISHER-5.1-INVENTORY.md). Mecânica nativa independente de perks.

## Cadeia causal, parâmetros e alvo

Construtor armazena controlador, supplier e radius, flags vazias. canUse exige supplier não nulo, pet apto a executar goals na casa, não stunned, pet e alvo vivos; canContinueToUse repete canUse e gate da casa. tick obtém blockPosition do summoner e varre offsets x,y,z de -10 a +10 inclusivos (21³=9261 posições, cubo, não esfera). No level do controlador, filtra Blocks.SCULK_SHRIEKER com SHRIEKING=true. Anima pet e solicita partículas firefly (50, UPWARD, argumentos 0.5,0,0) no level do alvo; chama Level.setBlock com SHRIEKING=false e flags 3 @186. Retorno descartado. Não altera CAN_SUMMON, não prova cancelamento de tick agendado, Warden ou warning tracker vanilla.

## Custos, autoridade e integração

Não há mana, item ou cooldown próprio no corpo. Cadência de tick do Goal depende do scheduler; sem garantia de execução a cada tick de mundo. Nenhum bypass de proteção demonstrado; não atribuir supressão efetiva de Warden à simples tentativa.

O provider/host continua autoridade. NO_MUTATION, fail-closed; mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não creditar Mastery por tentativa ou mera observação de evento. Identidade física instalada não verificada.

## Evidência reproduzível

Publisher 5.1, CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; consumidor FamiliarsLib 2.1 (CF 9681334) quando aplicável. [Replay 47891099803 / job 146881264135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135), success, saída ALSHANEX_51_NEXT, incluindo anchors e bindings. Classe `net/alshanex/familiarslib/util/familiars/FamiliarGoals$DisableSculkShriekerGoal` SHA-256 `9f591ee19277c3469892ddeabe987da0194a0a77204fa99884e3307d38cbb8d2`.

| Método JVM | SHA-256 do corpo |
|---|---|
| `<init>(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Ljava/util/function/Supplier;I)V` | `b330781fa88f6986a26c9e046e05bdc19506a19ec06fa199ba4d05afa8c3b9e2` |
| `canUse()Z` | `e58898664327aad1ffa2956c9e3a7021414a819ddc77f2b534d2a5b667d5561e` |
| `tick()V` | `95a231082f5a7fd7b56509b330aceef58626512872a1d43d030e853d77e4271c` |
| `canContinueToUse()Z` | `f127093e8b7729a32672d856bf53203626ae10a2f4869dd01753df8bbfa856fd` |
