# Druid Bonemeal

**✅ Contrato técnico estático — Alshanex Familiars 5.1.**

## Identidade, ativação e comportamento

registerGoals prioridade 8, supplier getSummoner, intervalo 300 chamadas de tick do goal. MOVE flag. canUse exige alvo Player vivo, familiar vivo, movimento habilitado e canExecuteGoalsInHouse; canContinueToUse delega. tick incrementa contador, quando >=300 zera, anima e percorre offsets inteiros −5..5 em X/Y/Z: 11³=1331 posições, não esfera. applyBonemeal cria ItemStack BONE_MEAL e dispara EventHooks.fireBonemealEvent com dono; se evento cancelado retorna isSuccessful. Caso não cancelado exige tag DRUID_GROWABLES e BonemealableBlock; se ServerLevel e isBonemealSuccess retorna true, chama performBonemeal; retorna true nesse ramo mesmo se isBonemealSuccess false. tick emite levelEvent 1505 com parâmetro 15 se retorno true no servidor.

## Custos, limites e integração

Nenhum débito de item do inventário ou mana no caminho; consumo local do evento não equivale a inventário do dono. A tag stock e a unidade de cadência do contador são documentadas no fechamento abaixo. Não assumir toda posição como crescimento aceito, preservar autoridade de BonemealEvent e bloco.

`NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. O provider permanece autoridade.

## Evidência exata

Publisher CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; classe de goal SHA-256 `6d17df50ab889ef0242969581114bb4876ddd55a945df3bd3e47d5e4da708654`; classe do pet SHA-256 `b2b5135d86b37abe7450286685c1ed2020f5a30f47e34cd603e20b4971e12302`. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), linhas ALSHANEX_51_NEXT.

| Método JVM | SHA-256 do corpo |
|---|---|
| `DruidPetEntity.registerGoals()V` | `f17a38318473f4d6f4e39fde668dc5693bb8e12f7cc2f1a718eac2e17bd40f2e` |
| `AlshanexFamiliarGoals$ApplyBonemealGoal.<init>(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;Ljava/util/function/Supplier;I)V` | `4fde3971e65251defe23151cc0fe049f5d2e865e67312d0344ec4c0beab22ec5` |
| `AlshanexFamiliarGoals$ApplyBonemealGoal.canUse()Z` | `007956f7f35ee9564cfe3d548ce08026b014d56bd48c45bbb773f8e8349b5ce2` |
| `AlshanexFamiliarGoals$ApplyBonemealGoal.tick()V` | `d5e6f8e998d23e91f40b317fa783f8e51241b417f590b9b900063ca8204dc7e8` |
| `AlshanexFamiliarGoals$ApplyBonemealGoal.applyBonemeal(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/player/Player;)Z` | `523dd9c3212c77ff9638f22fa1f35af6c297359e071d177b0f6b3659c010396f` |
| `AlshanexFamiliarGoals$ApplyBonemealGoal.canContinueToUse()Z` | `9c4307fd17f46b36569c2ecdd98a657eee7fd9c775cde53ba302f41b6c9ec179` |

Identidade física instalada não verificada.

## Fechamento estático — publisher 5.1

Recurso `data/alshanex_familiars/tags/block/druid_growables.json`, SHA-256 `4be515f07d9dcbe728630dd115fa4265e60ce7a85d0f9d366878bb4d930e2115`, `replace=false`, valores `#minecraft:bee_growables`, `#minecraft:saplings`. Resolver tags efetivas no datapack, não uma lista fechada de IDs. `ApplyBonemealGoal.tick()V` @2–23 incrementa o contador, compara ao intervalo e zera; unidade comprovada = chamadas de tick do goal enquanto executado, não assumir 15 segundos de tempo real ou intervalo fixo de mundo. Scheduler, evento NeoForge, tags e sucesso específico do bloco são fronteiras originais; nenhum resultado garantido para as 1331 posições. Ficha de comportamento do provider, não de crescimento de cada planta vanilla.

[Replay SHA-exato 47891099803 / job 146881264135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135), success. Reproduzir com `python3 docs/qa/alshanex_51_switcheroo.py --alshanex <publisher-5.1.jar> --irons <publisher-3.16.4.jar> --familiarslib <publisher-2.1.jar> --verify`; consultar `ALSHANEX_51_NEXT`, `ALSHANEX_51_RESOURCE` e `ALSHANEX_51_EVENT_METADATA`. Versão Minecraft 1.21.1, NeoForge, Java 21; modlist declarada, hash físico instalado não demonstrado. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
