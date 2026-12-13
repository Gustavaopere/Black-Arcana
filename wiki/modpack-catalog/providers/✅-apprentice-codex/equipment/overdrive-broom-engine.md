# Overdrive Broom Engine

**Ajuste de calibração** · `apprenticecodex:overdrive_broom_engine`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

Nome oficial de `item.apprenticecodex.overdrive_broom_engine` em `assets/apprenticecodex/lang/en_us.json`. **Leitura técnica em português.** Modifica a mobilidade e o orçamento de mana de duas montarias. O efeito depende do modelo que recebe a calibração.

## Ativação e consumidores

`OverdriveBroomEngine` fornece o item. `FloatmountBroomItem` e `HoverrideBroomItem` aceitam respectivamente `overdrive_engine_floatmount` e `overdrive_engine_hoverride` como regras únicas. `AbstractBroomItem.isOverdriveEnabled(ItemStack)` exige vassoura válida e uma ocorrência de `ItemRegistry.OVERDRIVE_BROOM_ENGINE` entre os três espaços de `CalibrationAdjustmentStorage`. O resultado booleano não acumula com repetições. `AbstractBroomEntity.isOverdriveEnabled` consulta a pilha embarcada, sem exigir o motor avulso no inventário do piloto.

## Parâmetros e custos

- [Floatmount](floatmount-broom.md) usa `FloatmountBroomMovement`. Aceleração horizontal 0,04 → 0,056 bloco/tick² e teto horizontal normal 0,35 → 0,49 bloco/tick. O fator de 1,4 no teto não entra na emergência (0,1). Água e bolhas ainda podem reduzir esses valores. `movementManaCost` em `AbstractBroomEntity` seleciona os campos `overdriveHorizontalManaCostPerTick` (42 na rota combinada para `overdriveHorizontalAscendingManaCostPerTick`, 67 na horizontal) e `overdriveAscendingManaCostPerTick`. Configuração `Items.FloatmountBroom`. Padrões horizontal, subida e ambos 1 / 1 / 1,5 passam a 1,75 / 1 / 2,5 de mana por tick. Sem entrada cobrável, custo zero. Não muda velocidade vertical nem limiar de montagem.
- [Hoverride](hoverride-broom.md) usa `HoverrideBroomMovement` com fator 1,5. Teto 0,55 → 0,825 bloco/tick, aceleração 0,04 → 0,06 e frenagem 0,055 → 0,0825 por tick. `HoverrideBroomEntity.sendReleaseResult` fixa razão mínima em `max(0,8, inertiaReleaseMinimumSpeedRatio)` em vez do padrão 0,5. Mínimo padrão enviado passa de 0,275 para 0,66 bloco/tick. A mesma velocidade máxima afeta o filtro de movimento e a intensidade potencial de contato de Twilight Gale. O motor isolado não concede esse contato.
- `Items.HoverrideBroom` seleciona `overdriveForwardManaCostPerTick`, `overdriveInertiaGlideManaCostPerTick` e `overdriveInertiaReleaseManaCost` (leituras em 8 dos três auxiliares). Frente 1 → 2, planagem 0,5 → 0,5 por tick, soltura 50 → 100 de mana por transição aceita. Este último valor também eleva o limiar para sair do esgotamento. Custos configuráveis por tick em [0, 10.000], soltura em [0,001, 10.000], razão em [0, 1]. Em ambos os modelos, instabuild dispensa a cobrança de movimento. N/A para alvo ofensivo, duração, recarga e conjuração próprios do ajuste.

## Autoria e ciclo de vida

O servidor cobra do jogador controlador. Movimento aplicado no cliente local e parâmetros da entidade sincronizados devem permanecer coerentes. A calibração está em `CUSTOM_DATA` → `ApprenticeCodexCalibrationAdjustments.Slots` e acompanha `BroomItemStack` salva e sincronizada. O ajuste persiste até mudança da pilha, sem uma carga gasta por tick.

## Contrato de integração

Os pontos observáveis são os seletores de custo e funções de movimento, sem API exclusiva do motor. Uma perk de velocidade afeta o controle de deslocamento no servidor. Para Mastery contar uma transição aceita da montaria e evitar um segundo crédito pelo equipamento. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[OverdriveBroomEngine](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/OverdriveBroomEngine.java) · `51b3fbd3f4e6712d` · [AbstractBroomItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/broom/AbstractBroomItem.java) · `5d1fe0348b24ba55` · [CalibrationAdjustmentStorage](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/CalibrationAdjustmentStorage.java) · `9616ffffd43f941f` · [AbstractBroomEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/entity/broom/AbstractBroomEntity.java) · `326e47a3984a522c` · [FloatmountBroomItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/broom/FloatmountBroomItem.java) · `911899279453a0d9` · [FloatmountBroomMovement](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/entity/broom/FloatmountBroomMovement.java) · `db29e841a6d6e938` · [FloatmountBroomServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/FloatmountBroomServerConfig.java) · `e5daf118781c2e64` · [HoverrideBroomItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/broom/HoverrideBroomItem.java) · `f59f1c7a7ed6c23d` · [HoverrideBroomEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/entity/broom/HoverrideBroomEntity.java) · `aca3864b0efdd973` · [HoverrideBroomMovement](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/entity/broom/HoverrideBroomMovement.java) · `6e8b58cc40dd1cd4` · [HoverrideBroomServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/HoverrideBroomServerConfig.java) · `bd7097d1eb8bbaa3`

- `data/apprenticecodex/recipe/overdrive_broom_engine.json` · SHA-256 `a0b0985e9e06a3b9254234a016ed895167de92a6a53dd35cc1acdf5859965771`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.OverdriveBroomEngine`

**NÃO VERIFICADO em jogo.** Comparar as duas montarias antes e depois de salvar, com água, emergência, mudança de configuração e remoção do ajuste.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
