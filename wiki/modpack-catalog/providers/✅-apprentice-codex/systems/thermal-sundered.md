# Thermal Sundered · redução de resistência ao fogo

**Status de resistência compartilhado** · `apprenticecodex:thermal_sundered`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Vincula o golpe de [Thermal Slice](../fire/thermal-slice.md) a uma janela de vulnerabilidade que pode ser renovada por outras fontes.

## Ativação e consumidores

`ThermalSunderedLogic.applyFromThermalSlice` recusa alvos com `FIRE_RESISTANCE` ou `fireImmune()`. `extendFromSuccessfulFireDamage` exige o status existente. A rota explícita de [Catch Flame](../fire/catch-flame.md) chama essa extensão. `ThermalSunderedEvents.onLivingDamage(LivingDamageEvent.Post)` a chama no servidor com dano positivo da chave `ON_FIRE`. Nem toda tag de fogo satisfaz esse predicado. O perfil de [Emberstained Netherite](../jewelry/emberstained-netherite.md) também oferece a chave como efeito negativo. O consumidor da joia decide se a aplica.

## Parâmetros e custos

`ThermalSundered` usa `ADD_VALUE` sobre `FIRE_MAGIC_RESIST`. Para amplificador a, delta `−0,1 × (clamp(a,0,4)+1)` de −0,1 até −0,5. A interface calcula 10 a 50 por cento. Não se trata de um multiplicador direto do dano final. `updateEffect` mantém o maior amplificador limitado e o maior entre duração restante e duração solicitada. Slice pede 60 ticks e a extensão pede 100. Com 80 restantes, o pedido de extensão leva a 100. Com 120, conserva 120. Sem dano periódico próprio, pois `shouldApplyEffectTickThisTick` devolve falso.

## Autoria e ciclo de vida

O efeito pertence à vítima e passa por `addEffect`. Os consumidores podem renovar a mesma janela. Não há raio, mana, projétil ou cooldown adicionais no status. Verificar a precedência efetiva de efeitos e o atributo final no servidor.

## Contrato de integração

Uma perk de duração precisaria distinguir criação e renovação. Deduplicar Mastery quando vários consumidores prolongarem a mesma instância. A alteração do atributo é nativa. Não aplicar um segundo fator de vulnerabilidade. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ThermalSundered](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/effect/ThermalSundered.java) · `5f13be24adcfa9e3` · [ThermalSunderedLogic](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/thermalslice/ThermalSunderedLogic.java) · `bda5319136b282d9` · [ThermalSunderedEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/thermalslice/ThermalSunderedEvents.java) · `92ab843e179566a6` · [CombatTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/CombatTools.java) · `f292b25c085ba664` · [CatchFlame](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/catchflame/CatchFlame.java) · `a3c477a0e74e7bb9`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.effect.ThermalSundered`

**NÃO VERIFICADO em jogo.** Testar resistência ao fogo na criação, renovação sem efeito, dano cancelado, durações acima de 100 e amplificadores superiores ao limite.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
