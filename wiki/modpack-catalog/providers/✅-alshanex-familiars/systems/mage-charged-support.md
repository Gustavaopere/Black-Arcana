# Mage Charged Support

**⚠️ Contrato técnico parcial — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `MagePetEntity.registerGoals()V`, class SHA-256 `c034d3e9df52dc483daf17df2ff32cc881252549dc7a3be0c1f4daadf17fb4a1`, code SHA-256 `b438afa897be097ffa7d14dfe0d6736b5392f1ffb986f54ffb0d5773503da7d4`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@10–50 registra FamiliarGoals$ApplyRandomEffectGoal(AbstractSpellCastingPet,Supplier,List,int) prioridade 2, supplier via invokedynamic, lista unitária MobEffectInstance(CHARGED,200,1,false,false), argumento final 600. Efeito Iron's; não interpretar 600 como cadência real até verificar canUse/tick. Faltam supplier resolvido, filtros, lado, refresh, custos e comportamento do efeito no host; não atribuir dano elétrico ao tick.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.
