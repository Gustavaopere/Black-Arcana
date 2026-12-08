# Frostling Frost Protection

**✅ Contrato técnico estático certificado — Alshanex Familiars 5.1.**

## Identidade e ativação

FrostlingPetEntity.tick()V, tickCount % 8 == 0. Classe SHA-256 `f9ef78454736cd87dc35723bc527b0d0e3ab174a8de2f700d776b6c28ef2203c`; corpo JVM SHA-256 `c73e8c8dd3bc266da5bd87ef27724ca0be964ee0f3efbdf14825bae4ee98b717`. [Inventário do publisher](../PUBLISHER-5.1-INVENTORY.md). Mecânica nativa independente de perks.

## Cadeia causal, parâmetros e alvo

A cada oito ticks, se summoner não nulo e horizontalDistanceSqr <400 (distância horizontal <20), remove CHILLED se presente, chama applyFrostWalkerEffect, seta frozen ticks=0 e isInPowderSnow=false. O pet também remove CHILLED, seta frozen ticks=0 e aplica Frost Walker; não chama setIsInPowderSnow no pet nesse corpo. `applyFrostWalkerEffect(LivingEntity)V`: exige onGround, percorre 5×5 posições sob blockPosition do alvo (x/z -2..2, y=-1), filtra closerToCenterThan(position,2.0), WATER com LiquidBlock.LEVEL=0, bloco acima vazio, BlockState.canSurvive do estado original WATER (slot 7 carregado @140, chamada @148) e Level.isUnobstructed do estado FROSTED_ICE com CollisionContext.empty. Solicita setBlockAndUpdate, ignora retorno, agenda tick de FROSTED_ICE com Mth.nextInt(random,60,120) @198–201. O delay é de atualização agendada, não promessa de derretimento exato.

## Custos, autoridade e integração

Nenhum débito de mana/item. Não há guarda explícita isClientSide nessa cadeia. A execução de mutação e sobrevivência do gelo é responsabilidade do level/vanilla; não assumir equivalência completa ao encantamento ou imunidade absoluta.

O provider/host continua autoridade. NO_MUTATION, fail-closed; mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não creditar Mastery por tentativa ou mera observação de evento. Identidade física instalada não verificada.

## Evidência reproduzível

Publisher 5.1, CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; consumidor FamiliarsLib 2.1 (CF 9681334) quando aplicável. [Replay 47891099803 / job 146881264135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135), success, saída ALSHANEX_51_NEXT, incluindo anchors e bindings. Classe `net/alshanex/alshanex_familiars/entity/FrostlingPetEntity` SHA-256 `f9ef78454736cd87dc35723bc527b0d0e3ab174a8de2f700d776b6c28ef2203c`.

| Método JVM | SHA-256 do corpo |
|---|---|
| `tick()V` | `c73e8c8dd3bc266da5bd87ef27724ca0be964ee0f3efbdf14825bae4ee98b717` |
| `applyFrostWalkerEffect(Lnet/minecraft/world/entity/LivingEntity;)V` | `0d096ab1866316639cc9aaa72c4917e64ba57e67bdcfdda67cc9896a65c9f62f` |

## Complemento de imunidade ao congelamento

`FrostlingPetEntity.canFreeze()Z` retorna false constante @0–1, Code SHA-256 42ca1f85243342bd41983ab86f2235408fa46ded7466d4525196f66b9dbb5f3e. É condição própria do pet, distinta da limpeza periódica de frozen ticks/CHILLED do dono. Não declara imunidade a toda magia Ice ou dano tag freeze; não confundir condição de congelamento com dano aceito. [Replay 48102643856/job 147605795650](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48102643856/job/147605795650), SUCCESS, mesmo class SHA-256. NO_MUTATION.
