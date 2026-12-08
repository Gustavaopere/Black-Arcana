# Straddleboard

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:straddleboard`.
- Registro binário: AMItemRegistry.<clinit> @1506–1517; factory $62; AMEntityRegistry.<clinit> @831–842.
- Classes/declaracões relevantes: ItemStraddleboard 2ee2dec2838adb859fb335aee900de273e2ab92350fdf739bc3267adc1c30e23; use; EntityStraddleboard fef46eed6191b19786f2a89837a81a65b5b6e9bee23b804a0feee612c1eebf13.

## Comportamento e escopo

Veículo com mobilidade própria; distinto dos quatro encantamentos já catalogados. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver aquisição do veículo, colocação, movimento nativo, dano/colisão, controle e retorno sem duplicar efeitos dos encantamentos. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

## Complemento causal SHA-exato 2.1.13 — entidade do veículo

Reutilização de `remaining.json` (artifact 15967068079, SHA-256 `72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee`), `old.records.EntityStraddleboard` (chave completa sob `com/github/alexthe666/alexsmobs/entity/`). Não é nova coleta. Os seguintes corpos estão integralmente retidos:

| Método e descritor JVM | SHA-256 do Code |
|---|---|
| `tick()V` | `c60b5302856d4f0a9bab58ca5f2dd3d634fd9a7e777dd977b3cbad5132105045` |
| `tickMovement()V` | `d376ad7b7a0330dc06e8baf970ab4f5247aa7ea0db12acd010cb6033bd1a86c5` |
| `hurt(Lnet/minecraft/world/damagesource/DamageSource;F)Z` | `5f2a227daa373a985bbfef1e9a0f00c586f68105f5a7a31a214d1b61c913caa9` |
| `interact(Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResult;` | `92fa91e9419b425031f085c4539ff042d5f75cfbfe375c5a6f5e447a984e67a7` |
| `addAdditionalSaveData(Lnet/minecraft/nbt/CompoundTag;)V` | `384d3c234d70568864201d5dd49b82e899003db115db4e2400f917c63d83760f` |
| `readAdditionalSaveData(Lnet/minecraft/nbt/CompoundTag;)V` | `42b89bb82a0281c701a0a6efa7d1b0964f56be6bca111ad87133a1944703afb1` |

- `interact` @0–42: uso secundário retorna PASS; servidor chama `Player.startRiding(this)` e retorna CONSUME ou PASS conforme sucesso; cliente retorna SUCCESS. Não é garantia de que o host aceitará a montaria.
- `tickMovement` @5–169: (f=min(boardForwards,1)); direção horizontal ((-sin(yaw*0.017453292f),0,cos(yaw*0.017453292f))); soma impulso (f) nessa direção a (0.9750000238418579) da velocidade anterior. Componente Y é 0 sobre lava, 0.1f dentro de lava, -1.0f caso contrário. Se jumpFor>0, soma 2*min(jumpFor/5.0f,1). Não confundir com força de salto do encantamento: ver [Straddle Jump](../enchantments/straddle-jump.md).
- `tick` @385–442: servidor verifica colisões, executa tickMovement, move SELF pela velocidade resultante e multiplica os três componentes por 0.05f se água/bolha ou chão; senão 0.98f. O atrito é escolhido antes do movimento. @482–856: passageiro jogador torna-se returnToPlayer, incrementa rideForTicks, aproxima yaw do jogador em até 6 graus por tick, boardForwards=0 para riderForward negativo, senão riderForward*0.115f; sem passageiro jogador zera rideForTicks. A leitura de boardForwards ocorre antes da atualização desse tick. A rotação visual usa delta de yaw ±3, ajuste ±10, aproximação de 5 e clamp [-25,25]. Se jogador agachado, veículo morto ou REMOVE_SOON, ejeta passageiros; se jogador dentro de parede, ejeta e chama hurt(generic,100). Isso não prova 100 de dano efetivo ao jogador.
- `tick` @560–580: se passageiro está queimando e extinguishTimer==0, chama clearFire(), sem gate Lavawax nessa janela. A resistência periódica do encantamento está isolada na ficha [Lavawax](../enchantments/lavawax.md).
- `hurt` @0–44: invulnerabilidade via AMCompat retorna false; servidor e entidade ainda não removida marca REMOVE_SOON=true e retorna true; demais caminhos retornam true. Não há leitura do parâmetro de dano para subtrair HP nesse corpo. `tick` @60–204 decrementa removeIn quando REMOVE_SOON e, em servidor, ao chegar <=0, tenta retorno/drop e descarta a entidade; ver [Board Return](../enchantments/board-return.md) para o ramo encantado. Não duplicar retorno ou drop.
- NBT: `IsDefColor` boolean, `Color` int e `BoardStack` via AMCompat.saveInto/loadItem, apenas grava BoardStack se stack não vazio. A leitura restaura cor/estado e item se a chave está presente. Não pressupor que jumpFor, rideForTicks, returnToPlayer ou removeIn sejam persistidos por esses dois corpos.

Ainda falta a ativação do item `ItemStraddleboard.use`, a factory (identidade item-entidade), o caminho de entrada do riderForward e a fronteira de criação/consumo. Portanto PARTIAL, sem novo certificado. O ciclo material de veículo permanece autoridade do provider; NO_MUTATION.

### Colocação, controle e persistência observados

ItemStraddleboard.use Code `edb1868ee5d89f7e229cdfd2299794f38847c18e8657ff1a39b8b5a466cd28d3`: POV ray com Fluid.ANY; MISS→pass. Consulta entidades na AABB do Player expandida por viewVector*5 e inflada em 1; se olho dentro de AABB do candidato inflada pelo pickRadius, pass. BLOCK cria EntityStraddleboard no ponto de impacto, copia stack/cores e yaw do jogador; noCollision com AABB inflada em -0.1, falha se colisão. Servidor solicita addFreshEntity e shrink(1) se !instabuild (sem verificar retorno booleano do spawn), contabiliza ITEM_USED e sidedSuccess. Distância 5 nessa consulta não prova alcance do ray de bloco. EntityStraddleboard.interact Code `92fa91e9419b425031f085c4539ff042d5f75cfbfe375c5a6f5e447a984e67a7`: secondaryUse→PASS; servidor startRiding, CONSUME se aceita, senão PASS; cliente SUCCESS.

`tickMovement` Code `d376ad7b7a0330dc06e8baf970ab4f5247aa7ea0db12acd010cb6033bd1a86c5`: F=min(boardForwards,1), θ=yaw*0.017453292f, X/Z do novo delta = 0.9750000238418579*delta antigo + F*(-sin θ,cos θ); Y base =0 se isOnLava, 0.1 se isInLava, -1 fora. Se jumpFor>0 acrescenta 2*t, t=min(jumpFor/5.0,1); escreve delta e hasImpulse=true. Não é velocidade final do veículo após colisão/atrito externo. `hurt` Code `5f2a227daa373a985bbfef1e9a0f00c586f68105f5a7a31a214d1b61c913caa9`: recusa invulnerable; no servidor !removed marca REMOVE_SOON, sem dano cumulativo explícito no corpo. NBT `IsDefColor`, `Color`, `BoardStack` via AMCompat.saveInto/loadItem; save Code `384d3c234d70568864201d5dd49b82e899003db115db4e2400f917c63d83760f`, load `42b89bb82a0281c701a0a6efa7d1b0964f56be6bca111ad87133a1944703afb1`. Faltam produtor de input/jumpFor, remoção/drop e custo/controle de passageiros integral, hooks host. Reutilizar fichas de encantamentos certificadas, sem contar seus componentes novamente.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. PARTIAL / NO_MUTATION.

## Complemento causal — início do salto e remoção

`canJump()Z` Code `e0a14024bd6a8fda775a1b0b496aea8446101595110b45855f3a19ac260a1d19` retorna isOnLava. `handleStartJump(I)V` Code `57004b6e4cdbb111dca297fbe0e4f9a863a3e2cbe30858132b960016e961ba36` seta hasImpulse mesmo antes do gate canJump; se aceito, jumpFor=5+trunc(input*(0.075f+0.05f*nível STRADDLE_JUMP)). Ver ficha do encantamento; não inferir limite de input pela fórmula. `onPlayerJump(I)V` e `handleStopJump()V` são corpos vazios. `onSyncedDataUpdated` Code `734f97e48a69b6fd156d62bcb27bb1bf2fd6af1081053b7f2f26e2bcead74120` chama super e, quando accessor REMOVE_SOON, define removeIn=5. `isRemoveLogic` Code `594e917fab83899b291edec5c259a1facb02352b584c4b30b74dcd3588af5185` retorna REMOVE_SOON || isRemoved. Restam produtor host do input, ciclo de passageiros e aquisição.


**Evidência complementar:** [CI 47890804971](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47890804971), jobs 146880210628/146880211227, artifacts 16091644451 e 16090294334. SHA-256 JSON do provider `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`; JSON host `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`. Publisher e NeoForge fixados na coleta; hashes recalculados. PARTIAL / NO_MUTATION.

## Fechamento N2 — evidência causal SHA-exata (07/12/2026)

Estados PARTIAL anteriores são históricos no escopo fechado.

- **identity:** alexsmobs:straddleboard item e entidade, AMItemRegistry.<clinit> @1506–1517 factory $62, AMEntityRegistry.<clinit> @831–842. EntityStraddleboard(Level,DDD)V Code 6bcb886c5ac9ae1dd40bdffb1efd66cf818d6e35b88540d9f09c4f9ad21e0d1d resolve AMEntityRegistry.STRADDLEBOARD, posição e delta ZERO. Classes SHA na ficha.
- **behavior:** ItemStraddleboard.use edb1868ee5d89f7e229cdfd2299794f38847c18e8657ff1a39b8b5a466cd28d3: ray Fluid.ANY, MISS/pass, obstrução do olho e colisão da caixa do board, solicita spawn servidor e débito. interact 92fa91e9419b425031f085c4539ff042d5f75cfbfe375c5a6f5e447a984e67a7 solicita startRiding, secondaryUse PASS. getControllingPlayer ddedcfd916a46b4500de8c7ded22726aef869c046b35c06cf2cc5e5719a3498a primeiro Player da lista ou null; getControllingPassenger delega. Tick controla movimento, atrito, ejeção e descarte; remoção e Board Return descritos na ficha do encantamento. Não presumir garantia de entrega.
- **parameters:** tickMovement d376ad7b7a0330dc06e8baf970ab4f5247aa7ea0db12acd010cb6033bd1a86c5: XZ=0.97500002384*v anterior + min(boardForwards,1)*direção yaw; Y 0 sobre lava, 0.1f dentro, -1 fora +2*min(jumpFor/5,1) se positivo. isOnLava f4b4fe3130b701000704dbbad58d5e096718542db10211b59e099ae5a670f07a exige lava em getOnPos e ausência de lava em floor(x,y+0.40000000596,z). handleStartJump 57004b6e4cdbb111dca297fbe0e4f9a863a3e2cbe30858132b960016e961ba36, hasImpulse=true, gate canJump e jumpFor=5+trunc(input*(0.075f+0.05f*level)). Não atribuir limite de input sem host. tick usa riderForward*0.115f (negativo vira zero), yaw até 6°/tick, atrito 0.05f chão/água, 0.98f restante. getDimensions 6d219614604508a72160f8b86f92dead8dc6fa97a2ea246ff48305aa6b77dd70 delega dimensões do EntityType e usa altura como eyeHeight.
- **targeting:** Controlador é primeiro Player passageiro, não owner persistente. canVehicleCollide 31aad6c73e1dec56ad869d395f494e6705226d426129be86ad210ca3f4ea3e26 exige canBeCollidedWith ou pushable e não mesmo veículo. Tick expulsa nas condições da ficha, pede hurt(generic,100) se passageiro dentro de parede. Estado sincronizado defineSynchedData 208c32d94c24f0f5b352ccb665be895f0370b073e2140827d57169e5c63ed2b4: TIME_SINCE_HIT=0, ITEMSTACK=novo board, DEFAULT_COLOR=true, COLOR=0, BOARD_ROT=0f, REMOVE_SOON=false. NBT BoardStack/Color/IsDefColor. shouldBeSaved 52922f91ab9b9bceaf159434e160c9c82e3880462c929f4e6213e1ee1b2b42b3 = !isRemoveLogic.
- **costs:** Receita SHA 4e44d8ebbe063103c7b90a444776f77af55ad22873d52b49aea56143a3f3e55a: 4 straddlite + 3 c:ingots/netherite → 1. Colocação shrink(1) se !instabuild, retorno/drop nativo condicionado, sem mana; removeIn=5 após atualização de REMOVE_SOON. Não repetir settlement nem equiparar custo de encantamento a cast.
- **integration:** N2 do veículo stock, callbacks de entrada, parâmetros de movimento, criação, remoção e dados. Host de input/montaria e colisão física mantém autoridade, não implementar bridge. Ver fichas Board Return, Lavawax, Serpentfriend, Straddle Jump; não contar novamente. NO_MUTATION.
- **validation:** CI 47918608043 em 9983081318997e2204aa4949ca704208eb137bb5, jobs 146975207595/146975206938 SUCCESS; artifact 16103377590 ZIP bad9c659ac0093dc8bf0ca85b47e70400bb2af7f554fb30e5e444c9a06e44418, interoperability-followup.json SHA-256 89a86501f1e246c94eb11ca1bbfeae2f80e71aa09a1b52898d7e60890020f52b; host artifact 16104243280 ZIP 0c2ac50ccb03d7af4e7df628613c5b7b0c290ccf687284f3bd90451adf7c17ce, host-followup.json SHA-256 85379e98f3231c94b4e4fe21c4202e2c00b553cce2c694f1197880f655851394. Hashes conferidos; reproduzir auditor docs/qa/alexsmobs_230_differential.py --interoperability-followup-output / --host-followup-output; publisher 2.1.13, NeoForge 21.1.250. Evidências anteriores vinculadas na ficha permanecem aplicáveis. Sem QA física.
