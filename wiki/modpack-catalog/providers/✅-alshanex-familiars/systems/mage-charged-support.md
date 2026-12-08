# Mage Charged Support

**✅ Contrato técnico estático certificado — Alshanex Familiars 5.1.**

## Identidade e produtor

Mecânica independente dos talismãs e do cast comum, observada no publisher 5.1. Método `MagePetEntity.registerGoals()V`, class SHA-256 `c034d3e9df52dc483daf17df2ff32cc881252549dc7a3be0c1f4daadf17fb4a1`, code SHA-256 `b438afa897be097ffa7d14dfe0d6736b5392f1ffb986f54ffb0d5773503da7d4`. [Artefato e versão](../PUBLISHER-5.1-INVENTORY.md).

## Cadeia causal e parâmetros comprovados

@10–50 registra FamiliarGoals$ApplyRandomEffectGoal(AbstractSpellCastingPet,Supplier,List,int) prioridade 2, supplier via invokedynamic, lista unitária MobEffectInstance(CHARGED,200,1,false,false), argumento final 600. Efeito Iron's; não interpretar 600 como cadência real até verificar canUse/tick. Faltam supplier resolvido, filtros, lado, refresh, custos e comportamento do efeito no host; não atribuir dano elétrico ao tick.

## Limites e integração

Não confundir registro ou tentativa com execução aceita. Não atribuir proc ou Mastery pela mera observação do goal/evento. Sem hook mutador homologado; NO_MUTATION, fail-closed. QA físico não testado. Pendência material indicada acima; não promover o contrato até sua resolução.

## Evidência reproduzível

[Replay SHA-exato 47708945519 / job 146269860523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523), success. Conferir método, offsets e hashes na saída ALSHANEX_51_NEXT. Sonda ampliada no mesmo PR para consumidores ainda ausentes.

## Consumidor do goal — replay 47891099803

Binding @20 de registerGoals aponta AbstractSpellCastingPet.getSummoner. ApplyRandomEffectGoal.canUse()Z (`ebee8610f3b1f08f7dd796b643eaf7a67f0be1d4910c28b931bae3f812233622`) exige não stunned, alvo resolvido, canExecuteGoalsInHouse e distância horizontal²≤400; incrementa contador apenas após gates, retorna true se >=interval=600. start()V (`3b77bb10ec3e30680f5d705ee8b4d604b21472aee3a6d3d209de2d702ff552be`) zera, anima, resolve supplier, sorteia índice com ThreadLocalRandom.nextInt(size) e chama addEffect diretamente com instância da lista, sem cópia explícita ou verificação do boolean; lista unitária CHARGED. canContinueToUse repete gate e canUse. 600 avaliações elegíveis não é 600 ticks garantidos. Sem débito explícito. Falta factory registrada do CHARGED e seus modificadores/consumidores, além de comportamento host de atualização da instância. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47891099803/job/146881264135).

## Factory CHARGED — replay 47897813014

`MobEffectRegistry.<clinit>` @100–111 registra CHARGED, binding @103 para lambda$static$5, corpo SHA-256 `c53b4acb43d57db44b90db04731d567e5e9b348750024f32f9a51d2b56f40fab`: ChargeEffect BENEFICIAL, cor 3311322; ATTACK_DAMAGE, MOVEMENT_SPEED, LIGHTNING_SPELL_POWER recebem ADD_MULTIPLIED_TOTAL, base double 0,05000000074505806, id irons_spellbooks:mobeffect_charged. Não inferir escala final do amplificador 1 ou refresh sem consumidor. A classe real chama-se ChargeEffect, sem d. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47897813014/job/146905013251).

## Cadeia do tipo CHARGED — replay 47916229905

`ChargeEffect` (classe SHA-256 `7cb795cd603a4d915cb38eaecd950ac118e3433bd0b15a1204925b836bf08054`) estende MagicMobEffect; o único corpo recuperado é o construtor `(MobEffectCategory,I)V`, `6f2f4a08b450faed0343ea558f222260e434fbd83ba79df8b86d1d750cf8e9a4`, @3 delega a MagicMobEffect. Esta classe (SHA `9b01bfb99ba726a267b27218c3fb6b9e8b7c893c229b91153a7c8cfe6645ca87`) por sua vez delega MobEffect.<init>, applyEffectTick (`8e97dc9c8204f99be67a4573340936fec97659537e9c5dd6a2ab708a2a7e8987`), onEffectStarted (`566936eb3880c62655290af3738b670afaf28223e3c4407ae5ba4f8863e74dcc`) e onEffectAdded (`670a263f4f9357ca3554ac42d10b1457861d4a6f56758c1735536f1080ea6673`); onEffectRemoved (`149488d869cbef080602a371ab0d39d97af103fb726aaeb02ccd36c06f494e5d`) retorna sem ação. Não há dano elétrico próprio demonstrado nesses corpos. A instância da lista é reutilizada; é material provar se o motor armazena a mesma instância, decrementa sua duração e como decide merge, reativação e modificador por amplificador. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47916229905/job/146966757200). A documentação pública [NeoForge 1.21.1](https://docs.neoforged.net/docs/1.21.1/items/mobeffects/) corrobora a existência de eventos/efeitos, mas não substitui corpo exato do motor instalado. Permanece parcial por esse boundary; NO_MUTATION.

## Complemento — instância compartilhada e cálculo de atributo

LivingEntity.addEffect (`1392f459d6eb4e5745b7d971b0deb43948af52984e7ef440909748ffe4c6c5be`) armazena a própria instância recebida quando ausente, não clone; update com a mesma referência compara seus próprios campos. LivingEntity.tickEffects (`df1eb2d3630bd7b87d195188bc7b847c54aae675c5bde3f8e316f1569afcd8c2`) obtém a instância do mapa e chama tick @57; MobEffectInstance.tick (`4a9bfe8ef97ab026e65c3ad8eb95e5c3e859c5f49ce2fe25909758590b989b25`) chama tickDownDuration @82; tickDownDuration (`caee198e71dd209819f6a000ca9c78378174b674fb7a6d3f8fbc1ab9e44241c2`) escreve duration @26 via mapDuration e invokedynamic. A reutilização pelo goal é, portanto, material: não assumir nova instância de duração inicial a cada execução. Falta extrair mapDuration e binding da função de decremento para quantificar duração remanescente e reaplicação esgotada.

MobEffect.addAttributeModifier overload double (`4950e3eec3f4a57549099b121ed1c61a9a79d146dd482b6d71d9c95898e59b82`) cria template sem curva customizada; AttributeTemplate.create (`0c68a618e51944cc72fff9acadecf4d7dc3583bbd4c2003ba3a33552bd105d48`) calcula amount×(amp+1). Amp1: 0,10000000149011612 em cada ATTACK_DAMAGE, MOVEMENT_SPEED e LIGHTNING_SPELL_POWER, ADD_MULTIPLIED_TOTAL. AttributeInstance.calculateValue (`5501cb230450ff3e46b08c64dc26553474911cdbaf31188316a9ee80cb1f9e35`) multiplica por 1+amount e sanitiza; aplicação só quando atributo existe, substituindo mesmo ID. Não inferir dano final. [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47962920814/job/147129596875), [evidência extraída](../EXACT-5.1-ENGINE-EFFECT-LIFECYCLE.json). Artefato de desenvolvimento NeoForge 21.1.250 gerado para Minecraft 1.21.1; não equivale a verificar a cópia instalada.

## Fechamento — decremento, expiração e reutilização (47967685831)

MobEffectInstance.mapDuration(Int2IntFunction)I, corpo SHA-256 `390c7dbad2ec90facdf75722149dd72f8df8134f1ac7aba619dc801842710ae3`, preserva -1 (infinito) e 0; nos demais valores aplica a função @19. tickDownDuration @17 possui bootstrap LambdaMetafactory com REF_invokeStatic MobEffectInstance.lambda$tickDownDuration$3(I)I, corpo `aba4e485cd1aa5876f2d37530004b1c3417e8fc21e2769b5c4513f12c62d62c4`: D−1, armazenado @26. hasRemainingDuration()Z (`eea3e81e9684ca035b4386f5c3b419f792b714eac9357e87a58b81a641bc1da6`) exige D>0 ou infinito. Sem efeito oculto ou intervenção externa, a instância inicial de 200 ticks, inserida por referência no mapa do dono, chega a 0 após 200 ticks processados; LivingEntity.tickEffects @73–107 posta Expired e remove se não cancelado. A referência retida no goal continua em D=0: uma nova inserção admitida, sem efeito já existente, pode aplicar os modificadores até o próximo processamento de expiração, mas não restaura os 200 ticks. Com efeito existente, update compara as durações/amplificadores; mesma referência não produz refresh por si. Se houver efeito oculto, o tick @93–120 copia seus detalhes e promove a cadeia; não generalizar a duração a esse caso. ChargeEffect não sobrescreve shouldApplyEffectTickThisTick; MobEffect retorna false (`42ca1f85243342bd41983ab86f2235408fa46ded7466d4525196f66b9dbb5f3e`), portanto não há dano periódico próprio. onEffectStarted delega ao retorno sem ação do motor; a aplicação/remoção de atributos pertence ao lifecycle do host. O parâmetro 600 permanece avaliações elegíveis, não duração ou cooldown garantido. Sem custo explícito, sem novo cast, sem garantia de proc.

[Publisher replay 47967685831/job 147145506254](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47967685831/job/147145506254) e [engine job 147145505661](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47967685831/job/147145505661), ambos success. As lacunas históricas de supplier, targeting, factory, escala e lifecycle estão resolvidas pelas seções posteriores. Identidade instalada não verificada; NO_MUTATION, fail-closed, sem QA física.
