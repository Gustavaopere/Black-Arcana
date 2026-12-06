# Illusionist — invisibilidade de emergência do invocador

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade

Passiva independente de `net/alshanex/alshanex_familiars/entity/IllusionistPetEntity.tick()V`; não é Invisibility Robes (que aplica efeito ao familiar), nem o talismã (que troca o goal de ataque). Class SHA-256 `203cf5a066ebbb3c95eccc2d5ce1f7607e13dbdb9e36d8d583d325d5ea4f0c2e`, code SHA-256 `ef527a05a4f76cbdd8017652435bf79cec1bacd1ff4a3491561c6fe9e81496a3`. [Publisher 5.1](../PUBLISHER-5.1-INVENTORY.md).

## Gatilho, alvo, parâmetros

[Replay SHA-exato 47685863463](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47685863463/job/146197109098) success. @1 chama super.tick; @5–17 exige summoner não nulo e tickCount % 5 == 0; @21–41 exige HP do dono estritamente inferior a 25% do máximo; @45–58 exige horizontalDistanceSqr(dono,position)<400 (limiar quadrático horizontal, não raio esférico); @62–90 testa TRUE_INVISIBILITY e duração. Sem efeito prévio, solicita 500 ticks @136–156, amplifier 0 e flags false,false,true. Com efeito e duração D<500, solicita 500−D ticks @94–128 com os mesmos flags; se D≥500 não solicita. Não somar aritmeticamente duração existente à nova: merge/refresh de MobEffectInstance é autoridade do host/vanilla. Retorno addEffect descartado. Sem custo de mana, item, cooldown autônomo, cast ou dano explícito. Nenhum gate explícito de lado neste override; não inferir dupla aplicação ou execução física.

## Consumidor, limites e integração

[True Invisibility](../items/invisibility-curio.md) contém consumidores já localizados de cancelamento de alvo, limpeza de goals e remoção por dano causado. Falta fechar merge/refresh e autoridade visual para não prometer 500 ticks contínuos. Fonte binária distingue a passiva do familiar do efeito homônimo do equipamento. Perks devem observar o resultado, não o tick ou tentativa. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
