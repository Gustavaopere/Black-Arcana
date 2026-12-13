# Spell Reaping · retenção, retorno e lançamento

**Habilidade inata condicional de Epic Fight** · `apprenticecodex:spell_reaping`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** A ação da [Spell Reaper Scythe](../spellcasting/spell-reaper-scythe.md) decide entre recuperar uma entidade ativa, usar a integração Malum e preparar o lançamento padrão.

## Ativação e consumidores

`EpicFightSpellReaperScytheCompat.register` expõe `SPELL_REAPING` sob Epic Fight 21.17.3.1. `EpicFightSpellReapingSkill.isExecutableState` exige modo de combate, jogador vivo e não espectador, item na mão principal e estado de lançamento, sessão ativa do servidor ou permissão normal de uso. `startHolding` decide na ordem retorno (`recall`), `triggerEpicFightAscension` do Malum 1.8.2, `launchRebound` e carga normal. Os três primeiros são decididos no início. O último usa a animação de carregamento.

## Parâmetros e custos

`HELD`, recurso `NONE` e consumo JSON 0. `updateContainer` fixa o stack de habilidade em 1. Esse número não mede itens gastos. O framework expõe carga mínima 0, plena 30 e tolerância 60 ticks. `onStopHolding` chama `ScytheThrowManager.launchNormal` apenas entre 6 e 60 ticks inclusivos. Para tempo de mundo decorrido t, `distance(t) = 2,5 + clamp(t − 6,0,24) × 7,5/24` em blocos. São 2,5 no tick 6, 6,25 no 18 e 10 a partir do 30. Distância pedida ao gerenciador, sem garantia de acerto. Custos do efeito, alvo efetivo e dano pertencem ao caminho do item.

## Autoria e ciclo de vida

`holdings` guarda por jogador, com chaves fracas, referência à stack, slot escolhido, hora de início e modo normal. `validateHolding` pode abortar por troca, perda de elegibilidade, dano recebido, uso de item ou excesso de tempo na retenção normal. A liberação exige a mesma referência e slot sem conversão para as variantes. `executeOnServer` tardio sem retenção não relança. `resetHolding` e `onRemoved` separam limpeza local e cancelamento. O gerenciador de lançamento detém a sessão resultante.

## Contrato de integração

Observar jogador, slot e sessão até o desfecho no servidor. Um retorno ou uma animação não constitui um segundo lançamento para Mastery. Uma alteração de curva de distância não se estenderia automaticamente a Ascension ou Rebound. Nenhuma escrita externa autorizada. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[EpicFightSpellReapingSkill](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/epicfight/EpicFightSpellReapingSkill.java) · `97a356be047d1b36` · [EpicFightSpellReaperScytheCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/epicfight/EpicFightSpellReaperScytheCompat.java) · `342c11375ede6c0d` · [ScytheThrowManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellreaperscythe/ScytheThrowManager.java) · `40550a92a1159bd6` · [MalumSpellReaperScytheBridge](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/malum/MalumSpellReaperScytheBridge.java) · `a88cd363eb8dca68`

- `data/apprenticecodex/skill_parameters/spell_reaping.json` · SHA-256 `79d812ad7d18995dd128ffb5bcf94db282166624e9f7922ebbbccd2b953441f8`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.compat.epicfight.EpicFightSpellReapingSkill`

**NÃO VERIFICADO em jogo.** Comparar 5, 6, 30, 60 e 61 ticks. Trocar por stack igual, interromper por dano e repetir o pedido com sessão ativa. Conferir os ramos opcionais e a autoria em multiplayer.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
