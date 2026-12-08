# Rocky Roller

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro entity: `alexsmobs:rocky_roller`.
- Registro binário: AMEntityRegistry.<clinit> @1392–1403.
- Classes/declaracões relevantes: EntityRockyRoller 37a85e81c1856978dda0f673f981c68b2c8d85baaad3655b81ac0de84e6dde84; handleRoll()V, launch(Entity,Z)V, tick()V.

## Comportamento e escopo

Dossiê §3: rolamento ofensivo, distinto do efeito Earthquake (câmera). A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver isTarget/isMoving, AI de ativação, limites e custos. Prova parcial já retida: tick do servidor testa alvo vivo e distância² <400; AABB.inflate(0.3000000119), dano mobAttack (isTarget?5:2)+nextFloat()*2, launch independente do retorno de hurt. handleRoll incrementa contador, impulso inicial horizontal .2 filhote/.35 adulto, vertical .27; cooldown de fim 10+nextInt(10). Evidência remaining.json do lote anterior. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Estado de rolagem observado

`rollFor(I)V` Code `c7e27205be790c700edaf7802fd0f8ed2bf8c4680528200a3fe5192833db56df`: somente rollCooldown==0, maxRollTime=argumento, earthquakeCooldown=0, setRolling(true). `isMoving` Code `16b9b63b9cafb041d3bca7aa4e5150f1c34907ed086c9914857645520ddc12f1`: deltaMovement.lengthSqr()>0.02. `isTarget` Code `59192601afe3200d9acc4a5f3b5d2062bfe9ae9b50b79d808e8df6f15043d6f`: target não nulo e identidade igual à entidade. Não transferir a duração e dano do Rock Shell Chestplate ao mob. Restam análise do consumidor handleRoll/tick/earthquake e launch, gates de colisão, imunidades, AI e lifecycle; foram selecionados para coleta focal, sem inventar números de dano.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. PARTIAL / NO_MUTATION.

## Complemento causal — terremoto e lançamento

- `bakeAttributes` Code `9ca2acf2704a1653ea6407fbf55fbac588616711701c9207b5259affd229569b`: MAX_HEALTH 10, ARMOR 20, FOLLOW_RANGE 20, KNOCKBACK_RESISTANCE 0.699999988079071, ATTACK_DAMAGE 2, MOVEMENT_SPEED 0.25; não substituir o dano explícito de rolagem por ATTACK_DAMAGE.
- `launch(Entity,Z)V` Code `613928d9db23c9ddd623c69ac733b13e1642f39c1e60ef8efdf08ab47e8979d2`: apenas alvo no chão. dx/dz = alvo menos mob, divisor max(dx²+dz²,0.001), multiplicador horizontal 1 se flag true, senão 0.35f; Y respectivamente 0.5 ou 0.20000000298023224. Chama push; não confundir com velocidade final.
- `earthquake()V` Code `99fe81a90b72d19ccdaf4d7131bfd72530c4057d2da88d2250e5904b577da162` @2–107: consulta LivingEntity em AABB.inflate(6,8,6), exclui Rocky Roller e entidades não vivas; solicita Earthquake por 20 ticks, amp 0, flags false,false,true. @110–511: ramo ambiental exige !canSeeSky e regra MOB_GRIEFING; procura teto desde posição+2Y, dimensões de busca independentes 2+nextInt(2), distância² <= ((a+b+c)*0.333f+0.5f)², seleciona Fallable. Ramo isHangingDripstone sobe na coluna, solicita FallingBlockEntity.fall, destroyBlock(false), addFreshEntity; demais Fallable recebem scheduleTick(2). Resultados booleanos descartados; não afirmar sucesso ou quantidade final de blocos. @511–545: evento ENTITY_ACTION e som se encontrou candidato de efeito ou bloco. Ver [Earthquake](../effects/earthquake.md), sem duplicar ficha do efeito.
- `canPassThrough` Code `8424e7b2091a7403884aa5fdb4693970d7c39e12a73f4491cdc1cbd2da72b35a` retorna instanceof PointedDripstoneBlock; `causeFallDamage(FF)Z` retorna false. `isInvulnerableTo` Code `ef3dab9f3cc26e755f1a0f5b02397cc73d69644431ad4f87d7e46d433f92e298` compara DamageSource por Object.equals com String fallingStalactite ou delega à superclasse; não interpretar a comparação como imunidade comprovada a estalactite. Restam AI e persistência/consumidores ambientais, inclusive isHangingDripstone.


**Evidência complementar:** [CI 47890804971](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47890804971), jobs 146880210628/146880211227, artifacts 16091644451 e 16090294334. SHA-256 JSON do provider `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`; JSON host `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`. Publisher e NeoForge fixados na coleta; hashes recalculados. PARTIAL / NO_MUTATION.

### Dano de rolagem, impulso e contra-ataque

EntityRockyRoller.tick Code `e4ba2911a70ddf69a466edf6ff40bf7e36adf39b59e7f5b998e0ddff07f73595`: servidor setAngry(target!=null && alive && distance²<400). Rolling e rollCooldown<=0 executa handleRoll; se angry e vivo consulta LivingEntity na AABB.inflate(0.30000001192092896), exclui self e aliados; pede mobAttack (isTarget?5:2)+2*randomFloat, ignora retorno, chama launch; alvo atual ajusta maxRollTime=rollCounter+10. Se counter>2 e !moving, ou morto, encerra rolling; maxUpStep=1 nesse ramo, senão 0.66 e counter=0; decrementa cooldowns positivos. launch Code `613928d9db23c9ddd623c69ac733b13e1642f39c1e60ef8efdf08ab47e8979d2`: somente onGround do alvo, dx/dz alvo−mob, denominador max(dx²+dz²,0.001), push(dx/denom*s,Y,dz/denom*s), s=1 para target e 0.35f restante, Y=0.5 ou 0.20000000298023224. Não normalizar como vetor unitário.

handleRoll Code `3bebd7704ac6711cbd8f27b5fa9eb06d4acf811f66a7b4d295f61ed945126663`: incrementa counter; servidor, colisão + angry + earthquakeCooldown=0 solicita earthquake, cooldown=maxRollTime; fim counter>maxRollTime desativa, cooldown10+nextInt(10), counter=0, delta ZERO. Primeira rolagem soma à velocidade X/Z impulso yaw 0.2f baby ou 0.35f adulto, Y=0.27; depois fixa X/Z do rollDelta e preserva Y corrente. hurt Code `c5e030d6fa8a62dd8bdcec0175f801a9dae043654f4251c09a0579ac045956ea`: imóvel, não MAGIC, direct LivingEntity que não RockyRoller, não EXPLOSION, !hurtMarked do atacante, solicita 2 thorns antes de Monster.hurt. Resta fechar produtor do rollFor, earthquake/terreno e seus gates. Não fundir com chestplate.

**Proveniência complementar SHA-exata:** CI 47918608043, jobs 146975207595 e 146975206938 SUCCESS em 9983081318997e2204aa4949ca704208eb137bb5; artifact 16103377590, interoperability-followup.json SHA-256 `89a86501f1e246c94eb11ca1bbfeae2f80e71aa09a1b52898d7e60890020f52b`, ZIP `bad9c659ac0093dc8bf0ca85b47e70400bb2af7f554fb30e5e444c9a06e44418`; artifact host 16104243280, host-followup.json SHA-256 `85379e98f3231c94b4e4fe21c4202e2c00b553cce2c694f1197880f655851394`, ZIP `0c2ac50ccb03d7af4e7df628613c5b7b0c290ccf687284f3bd90451adf7c17ce`. Hashes conferidos. Publisher 2.1.13 e host NeoForge 21.1.250; reproduzir --interoperability-followup-output / --host-followup-output no HEAD citado. PARTIAL, NO_MUTATION, QA NOT_TESTED.
