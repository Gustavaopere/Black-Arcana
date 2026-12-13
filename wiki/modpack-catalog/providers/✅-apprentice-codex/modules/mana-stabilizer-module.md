# Mana Stabilizer Module

**Módulo de interoperabilidade condicional** · `apprenticecodex:mana_stabilizer_module`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Relaciona movimento, estado visual da câmera e gasto periódico de mana na integração opcional.

## Ativação e consumidores

A modlist não relaciona `irons_artifice`. Para esse cenário, `ItemRegistry.<clinit>` @221 associa o ID a `IronsArtificeCompat.createManaStabilizerModule()`. A consulta `ModList.isLoaded` @0–3 da fábrica seleciona o caminho da dependência. Sem ela, os offsets 12–30 devolvem um `Item` comum de pilha unitária. A receita exige `neoforge:mod_loaded` e o registro de eventos no `FMLCommonSetupEvent` depende da mesma presença. Resultado para o conjunto declarado — identidade preservada, sem ação do módulo, alvo, custo ou efeito ativo.

**Ramo opcional compilado.** Com a dependência presente a fábrica usa `IronsArtificeCompat$Loaded`. `ManaStabilizerModuleModifier.apply(ShotComponentMap)` incrementa `MODULE_COUNT`, inicialmente zero. `ManaStabilizerClientEvents.aiming` verifica jogador local sem tela ou pausa, tecla de uso e elegibilidade. `ClientManaStabilizerInputPacket` chega a `ManaStabilizerModuleEvents.input`. O servidor exige jogador vivo, não espectador, pilha principal `GunItem` com n > 0 módulos, sem `GunItem.hasGunSpyglass`, `BayonetAttachmentModifier` nem `ReloadState`. `active` exige também a mesma referência de pilha, indicação de uso e menos de dez ticks desde a entrada.

## Parâmetros e custos

`movement` cancela corrida e pede modificador transitório `apprenticecodex:mana_stabilizer_ads_movement` de `MOVEMENT_SPEED`, `ADD_MULTIPLIED_TOTAL` com valor 0,7 − 1 uma vez por jogador. `onCompose` registra no perfil `CAMERA_RECOIL_MULTIPLIER` com `MULTIPLY_TOTAL` de 0,75ⁿ − 1 e `SPREAD` com `ADD` de −0,5n. Fatores de movimento e câmera configuráveis em [0,1], ajuste aditivo em [−`Double.MAX_VALUE`,0]. `ComputeFovModifierEvent` no cliente multiplica o FOV pela interpolação de 1 até 0,85 segundo a opção de intensidade.

Em `PlayerTickEvent.Post` LOWEST, com modo ativo e sinal do cliente, recupera a orientação por passo S = 0,75n graus por tick, custo n de mana por tick. Ambos os coeficientes são configuráveis de zero a `Double.MAX_VALUE`. Para S > 0 e magnitude r = `hypot(pitch,yaw)` até 0,5 + 0,000001 grau, zera o desvio sem custo. Acima disso, exige materiais infinitos, custo zero ou saldo suficiente. Com pagamento autorizado multiplica o vetor por `max(0, 1 − S/r)`, senão preserva. Pede débito com piso zero só na via paga e sincroniza mana para jogador real. Alvo externo, dano próprio e duração de cast são N/A.

## Autoria e ciclo de vida

O estado transitório em `WeakHashMap` acompanha `ServerPlayer`. Mudança de dimensão desativa o modo e retira o modificador. Logout limpa a entrada. A correção usa `DataAttachmentRegistry.RECOIL` e `SyncManaStabilizerRecoilPacket` com revisão e sequência reconhecida enquanto há sinal e não há `PendingShot` para jogador real. `ManaStabilizerMixinPlugin` condiciona a adaptação de câmera à ABI do cliente externo. O cliente anuncia sinal por até dois ticks desde o callback.

## Contrato de integração

O evento de tick é real no ramo habilitado. Alterar o custo por atributo seria hipótese de perk. Não duplicar pagamento na previsão visual ou contar uma ação de Mastery por tick de rede. A hipótese depende da integração opcional. Não atribuir Mastery a IDs inativos. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[IronsArtificeCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/IronsArtificeCompat.java) · `e0b2cc1db1d0aefd` · [ManaStabilizerModuleModifier](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/modifier/manastabilizermodule/ManaStabilizerModuleModifier.java) · `5690218be0e4926e` · [ManaStabilizerModuleEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsartifice/ManaStabilizerModuleEvents.java) · `3e37331da53e6baf` · [ManaStabilizerModuleServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ManaStabilizerModuleServerConfig.java) · `0657be1e71c8b9be` · [ManaStabilizerRecovery](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/modifier/manastabilizermodule/ManaStabilizerRecovery.java) · `8423a5cfcfec1d35` · [ManaStabilizerClientEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/client/ManaStabilizerClientEvents.java) · `83e97826df4778df` · [ManaStabilizerMixinPlugin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/ManaStabilizerMixinPlugin.java) · `097dd688674dfb9e` · [MultipurposeStaffrifle](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/multipurposestaffrifle/MultipurposeStaffrifle.java) · `1b1b039f6e20853d`

- `data/apprenticecodex/recipe/mana_stabilizer_module.json` · SHA-256 `585b42b7eeea1ba106beaa25ea1c841b0ead86b181fe2e4c26bbe073f0bf8248`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.compat.ironsartifice.IronsArtificeCompat`

**NÃO VERIFICADO em jogo.** Comparar inatividade, tolerância angular, saldo insuficiente, cliente sem callback, troca de pilha e limpeza por dimensão. Os parâmetros descrevem chamadas do Codex. A execução no host opcional e a configuração efetiva ficam fora desta prova.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
