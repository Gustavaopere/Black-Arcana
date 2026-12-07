# Rock Shell Chestplate

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:rocky_chestplate`.
- Registro binário: AMItemRegistry.<clinit> @2150–2161; factory $108.
- Classes/declaracões relevantes: RockyChestplateUtil a77834a4bfa0ec2421736dd043d3130330e9b534485eecb65bfe56accc0380f1; rollFor, getRollingTicksLeft, isWearing, isRockyRolling, tickRockyRolling, canRollAgain.

## Comportamento e escopo

Dossiê §6.4: rolamento ao correr, alteração de movimento/hitbox, dano e fome. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver ativação e input, intervalos, dano, seleção, fome, hitbox e fim do estado. Distinto do Rocky Roller mob. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.


## Complemento SHA-exato — consumidor de equipamento

Reutilização de old-consumers.json (artifact 16003330039, CI 47685366215/job 146195559160 SUCCESS, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, JSON SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, recalculados), publisher 2.1.13. ServerEvents class SHA-256 4f13bb5d1a6cadf465a549e674c9899a059986a5bbf5555cef3809eed954e634, onLivingUpdate(Lnet/minecraft/world/entity/LivingEntity;)V, 446/446 instruções retidas, instruction_sha256 5a182fbd1dbc07d760785969e0a7aede7b8777cb475bc62429e8f009c2ab63fd (digest da projeção de instruções, não Code cru). Reproduzir --old-consumer-output.

onLivingUpdate @1002–1013 invoca RockyChestplateUtil.isWearing(LivingEntity)Z e, somente se true, tickRockyRolling(LivingEntity)V. @0–31, para Player, se eyeHeight < 0.5*bbHeight solicita refreshDimensions, mas não testa explicitamente o equipamento nessa janela; não atribuir esse ramo exclusivamente à rolagem. Falta corpo dos métodos de roll e acionamento, seleção, custo, dano, hitbox e saída. PARTIAL.

Sem novo certificado neste complemento. NO_MUTATION.

### Rolamento: estado, dano e movimento observados

Factory `$108` Code `d734034e921a25d5c2c700b0d7324467142b9814db23cde2dfc3750a5929e088`: ItemModArmor ROCKY chestplate. `rollFor` Code `44fad36f718f21ea978d6540083dc80edbf1041378a832ab1380a0e3c6ffc935` grava RockyRollTicksAlexsMobs em tag Citadel; quando duração==30 grava RockyRollTimestampAlexsMobs=tickCount. Sincroniza PropertiesMessage pelo lado correspondente. `canRollAgain` Code `91336d2c372a6ba318a5642de500083c646d3a7c686d968ec1882ea6cc3c1eff`: d=tickCount-timestamp; aceita d>=20 OU abs(d)>100 (não 100 ticks fixos).

`tickRockyRolling` Code `e1d609d1c809ea184205e471f55ab8f0e382e45bcac3673e9a439fc0a0fe73f9`: aplica -0.014999999664723873 ao deltaY na água/bolha inclusive sem rolar. Se ticks==0, sprint, !shift, não Player em voo, canRollAgain e !passenger, solicita rollFor(30); limpa forcedPose SWIMMING de Player no ramo inativo. Se ativo, forcedPose SWIMMING de Player; servidor consulta LivingEntity na AABB própria inflada em 1, exclui self e alianças recíprocas, solicita hurt(mobAttack(usuário),2+randomFloat), ignora retorno. Sem deduplicação por alvo no corpo. Se fallDistance>3, subtrai 0.5; refreshDimensions. Velocidade base mantém X/Z no chão e multiplica X/Z por 0.9 no ar; soma (-sin(yawRad)*a,0,cos(yawRad)*a), a=0.05 na água/bolha ou 0.15 fora; novo vy=-0.10000000149011612 na água/shift, senão 0.27 quando ticks>=30, senão vy base. Decrementa se ticks>1 ou !sprint; pode manter ticks=1 durante sprint. Se voo Player ou shift e canRollAgain, encerra rollFor(0). Não presumir duração rígida 30 ticks. Não aparece débito de fome nesse utilitário; restam callsites que alterem exaustão/hitbox, material e segurança de mensagens. Separar o portador do chestplate da entidade Rocky Roller.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.
