# Necromancer Witherify

**✅ Contrato técnico estático certificado — Alshanex Familiars 5.1.**

## Identidade e ativação

NecromancerPetEntity.registerGoals()V, prioridade 10. Método `NecromancerPetEntity.registerGoals()V`, class SHA-256 `7dda952d7bd05bedfc5ea0d27691542f609d82e87618052603d0a5361e6728b8`, code SHA-256 `0032abad776ef558a50e9162020b11cfc2bd093d42c18f2dec38110229a01cc1`. [Inventário do publisher](../PUBLISHER-5.1-INVENTORY.md). Mecânica nativa independente de perks.

## Cadeia causal, parâmetros e alvo

`canUse`: referência skeleton nula, movimento habilitado, não imóvel, canExecuteGoalsInHouse; consulta Skeleton em AABB do pet inflada em 15, exclui SummonedSkeleton do Iron’s e seleciona mínimo por Entity.distanceTo (bindings @76, @95). `canContinueToUse`: skeleton vivo e autorização da casa. Navegação speed 1 em start e enquanto distância >=3. Em tick, distância <3: look 10/10, anima interação, instancia WitherSkeleton, copia XYZ do skeleton, chama finalizeSpawn com ServerLevel, dificuldade local em getOnPos, MOB_SUMMONED e SpawnGroupData nulo. Solicita addFreshEntity @143, ignora retorno; partículas eldritch e remove original com DISCARDED @217. Não copia atributos, equipamentos ou dono explicitamente no corpo; não é aplicação de debuff Wither. stop limpa referência.

## Custos, autoridade e integração

Nenhum débito explícito de mana/item, chance ou cooldown. A chamada de spawn não é transação atômica com a remoção; não garantir preservação do original se spawn rejeitado. O corpo faz cast a ServerLevel, não guarda explícita instanceof.

O provider/host continua autoridade. NO_MUTATION, fail-closed; mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não creditar Mastery por tentativa ou mera observação de evento. Identidade física instalada não verificada.

## Evidência reproduzível

Publisher 5.1, CurseForge 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; consumidor FamiliarsLib 2.1 (CF 9681334) quando aplicável. [Replay 47891099803 / job 146881264135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135), success, saída ALSHANEX_51_NEXT, incluindo anchors e bindings. Classe `net/alshanex/familiarslib/util/familiars/FamiliarGoals$WitherifyGoal` SHA-256 `259b520024660763495752b817ea06ebc1aea8895c9a949a3797acc432015f77`.

| Método JVM | SHA-256 do corpo |
|---|---|
| `<init>(Lnet/alshanex/familiarslib/entity/AbstractSpellCastingPet;)V` | `9f1a57dcbdbb733971214952219b6cc20419be07b9fbc92226d0c1f1b4124a00` |
| `canUse()Z` | `0f21ba81993abd911b2e7bf4908b1f1119915cb1e7e3c3b9e1d8537eca3808ae` |
| `canContinueToUse()Z` | `a04cc48b061a815cf94974d7afa9b34316988ba7b9c88da35e397d35169fe006` |
| `start()V` | `ea266a38c99194786bf19137e78719b38c41c170f1b13aefea85cbbb5c0a7bd2` |
| `tick()V` | `58e80eb8e9aeba589903132fa5e19acec42c330fe521a30e4c258fb7cb9ba331` |
| `stop()V` | `d81642081cd1e942ed477ea5bcf174db938ab2164866f2b8cc8fe36a2d3328b6` |
| `lambda$canUse$0(Lnet/minecraft/world/entity/monster/Skeleton;)Z` | `68ba48042bd660c4ab8931e4dde46f4ecc8b810be6d8753a26183e6f26ea5f9b` |
