# Straddleboard

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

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
