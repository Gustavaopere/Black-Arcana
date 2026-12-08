# Mimicube

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro entity: `alexsmobs:mimicube`.
- Registro binário: AMEntityRegistry.<clinit> @457–468.
- Classes/declaracões relevantes: EntityMimicube ab4e08be20955531f44b12858830d106ecf0096efa373caeedde90030e2f6922; mimicStack, setItemSlot, setCombatTask, doHurtTarget, performRangedAttack, tick.

## Comportamento e escopo

Dossiê §3: imitação de equipamento e ataques. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver cópia de stack, filtros, loot, melee/ranged e condições de troca. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Cópia, cura e ataque observados

`mimicStack` Code `1fc187b0aecf458691ab33f56f259d51a6939b95c5c34321edaf8f3ba800a8f5`: copia stack e, se danificável, setDamageValue(maxDamage), sem assumir possibilidade de equipar item quebrado em todas as condições. `setItemSlot` Code `dd0b43ed78657449bba481a80860e6d3604020f7595b8ae7cb1a117f255abbe2`: quando troca identidade de item HEAD/MAINHAND/OFFHAND, progresso=5 e eventos 45/46/47; delega Monster.setItemSlot e, no servidor, setCombatTask.

`doHurtTarget` Code `2cd473e7d8bcc8c1f37271c93d6a196b3f832a1495c7580c2ebbf99604c003a6`: escreve ATTACK_TICK=5 e retorna true, sem hurt direto. `tick` Code `d795ea387ed46be1e006fc5a139b261a3713518cd07f4ddab978f010eea1dde7` @1070–1196: se contador>0, quando ==2 e target != null e distância<2.3, chama Monster.doHurtTarget no target atual, não necessariamente argumento original; decrementa contador. @364–1006, item comestível em offhand priorizado quando HP abaixo do máximo; contador de alimentação progride até 100, shrink(1), heal(5) e reset. Ramo análogo para mão principal quando offhand não elegível; sem food eligible, eatingTicks=0. @341–364 adiciona 0.05 Y na água. `performRangedAttack` Code `faf41ec2f429655148dbc0952ee3d82bd90d7ad5a2f789740afaa9143b6569c1`: se tridente, delega método específico; senão getProjectile/fireArrow, customArrow se BowItem, vetor para targetY(1/3) com correção horizontal*0.20000000298023224, speed 1.6, inaccuracy 14-4*difficultyId, spawn e evento PROJECTILE_SHOOT. Restam gatilho efetivo de copiar (hurt), habilidades de guarda, dano e projéteis, drops/economia, atributos e dispatch.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. PARTIAL / NO_MUTATION.

### Consumidor da cópia e guarda
hurt Code `fe6ab8442b211a68b1c0ea92e3f06f329c6faae86a06334279dad2976137db50`: DamageSource.getEntity instanceof LivingEntity; copia stacks não vazios de HEAD, OFFHAND, MAINHAND por mimicStack/setItemSlot, antes de Monster.hurt. Não testa aceitação de dano antes da imitação, não limpa slot quando atacante tem stack vazio, não consome item original. getEquipmentDropChance Code `76790b5c8ead87f989332851cf78efea9767f8e7cdfef2fcbdd616a92d5ae24c` retorna 0; não é prova de ausência de todo loot. shouldShoot Code `cc30bdb5ec6d1e6b7bfc6985f3758b1f74cc2c275f6435c5b03b706a8c0773`: MAINHAND ProjectileWeaponItem ou TridentItem. isBlocking Code `f0e2b9df4c41b96f0a36a12afbe1634a1f8be9abbdca0a570f8917f1f62f254c` OR de AMCompat.canShieldBlock em main/offhand, não exige use duration própria de Player. Host isDamageSourceBlocked Code `1836af66f93e7b5ce6bf14dcfeb360fca503fc2810d6670bf28d651bf67d6271` exclui BYPASSES_SHIELD e flecha com pierce>0; exige posição de origem e dot horizontal<0. bakeAttributes Code `2b18bb02d76238adeb517cc4fa554f01b403577ab8d049c7f9dad455c14aab52`: HP30, follow32, attack2, move0.44999998807907104. Restam AMCompat.canShieldBlock, setCombatTask e tridente/consumidores de munição. PARTIAL.

**Reprodução:** CI 47890804971, jobs 146880210628/146880211227 SUCCESS; artifact 16091644451, interoperability-followup.json SHA-256 `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`, ZIP `3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26`; host artifact 16090294334, host-followup.json SHA-256 `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`, ZIP `b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745`. Publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, host NeoForge 21.1.250; hashes recalculados. Reproduzir --interoperability-followup-output / --host-followup-output. NO_MUTATION; QA físico NOT_TESTED.

### Despacho de combate e projéteis

setCombatTask Code `499d566c1517c7954a74c7641a3a9257818fd57bba9245bf26a83eb2a5278c4b`: servidor remove os dois goals; arma ProjectileWeaponItem ou TridentItem seleciona ranged goal prioridade 4 com cooldown HARD=10, restante=30; senão melee. attackEntityWithRangedAttackTrident Code `dbc4ad903a77599739fee27b81a43b598c5bc83443baf1bd5f2f344fc57449a2`: novo ItemStack Items.TRIDENT, não copia componentes da arma equipada; ThrownTrident com shooter this, ajuste 0.2×distância horizontal, speed1.6 e inaccuracy 14−4*difficultyId, solicita spawn. fireArrow Code `6de197ad7880220588d6054b232af3efa899f92efc2011f91494865ec7a0c120` chama ProjectileUtil.getMobArrow(shooter,stack,charge,mainhand). AMCompat.canShieldBlock Code `ba0d6c6d46a8d2709a05b00aa2b938bceb05a71ca30710d980e763e99f63f1c6` delega ItemStack.canPerformAction(SHIELD_BLOCK). registerGoals Code `9311b717d0ce9cbb05ae5f9651c2bd9c54be4958f684305cd10a9ca17d76c83f`: targetSelector HurtByTargetGoal prioridade1; nearest Player prioridade2 e AbstractVillager prioridade3. Resta consumer de configuração mimicubeDamageMultiplier (dossiê 2.1.13), obtenção/impacto de munição e cadeia de dano; sem certificar dano efetivo.

**Proveniência complementar SHA-exata:** CI 47918608043, jobs 146975207595 e 146975206938 SUCCESS em 9983081318997e2204aa4949ca704208eb137bb5; artifact 16103377590, interoperability-followup.json SHA-256 `89a86501f1e246c94eb11ca1bbfeae2f80e71aa09a1b52898d7e60890020f52b`, ZIP `bad9c659ac0093dc8bf0ca85b47e70400bb2af7f554fb30e5e444c9a06e44418`; artifact host 16104243280, host-followup.json SHA-256 `85379e98f3231c94b4e4fe21c4202e2c00b553cce2c694f1197880f655851394`, ZIP `0c2ac50ccb03d7af4e7df628613c5b7b0c290ccf687284f3bd90451adf7c17ce`. Hashes conferidos. Publisher 2.1.13 e host NeoForge 21.1.250; reproduzir --interoperability-followup-output / --host-followup-output no HEAD citado. PARTIAL, NO_MUTATION, QA NOT_TESTED.


### Multiplicador de dano configurável e consumidor

CommonConfig.<init> Code `d755b2b14f83001d4d4dd78fb8f9a313898d8915daaa1e568a42e530846e4cf8` @217–233 define mimicubeDamageMultiplier, default 1, min 0, max 100. AMConfig.bake Code `b89468d06d8df2a9b46a400a2d51e6999bea76170216f03fcaf4d8f15b096066` @3477–3489 lê e copia double. ServerEvents.onLivingDamageEvent(LivingIncomingDamageEvent)V Code `bf6c9480377e4598381948b289a9c51137394f995af9bc34d2303926849c92c1` @0–44 cancela e retorna se preventSelfHarm, source.getEntity()==vítima e nome da classe da vítima começa com pacote de entidades Alex's Mobs; @45–80 se multiplicador !=1 e source.getEntity() instanceof EntityMimicube, setAmount((float)((double)amount*m)). Não implica dano final após outras modificações nem valor efetivo do pack. MimiCubeAIRangedAttack.tick Code `412f8f64c5384e58cf2cc0d5cfcd3b01c50738c1c4c0e0979615d66bb29c51c5` @29–176 usa distância quadrada e LOS, seeTime>=20 e dist²<=maxAttackDistance interrompem navegação, senão moveTo; @176–262 a cada 20 ticks de strafe duas chances independentes de 0.3 de inverter sentidos; @270–344 dist²>0.75*maxAttackDistance desativa recuo, dist²<0.25*maxAttackDistance ativa recuo, strafe ±0.5. Ainda faltam obtenção de munição e fronteira de impacto, PARTIAL.

**Reprodução SHA-exata:** CI 47954261456, jobs 147100069365 e 147100069925 SUCCESS em `480dabbd09aace386169acf0d141bde3c3cad0a1`; artifact 16119989835, interoperability-followup.json SHA-256 `c2ba55a34c271805c3146e9b585a2f2c0894b3cf98093d20151ef1dcd5f32c9f`, ZIP `0a3275c218a63dcb1fb837392f1f20e854bce6c4c2f517e7fb4ead4220437e23`; host artifact 16121505312, host-followup.json SHA-256 `7ae911aee9a75715ac74ff58e01de4510f00905d675de9bacf9dd3a25218a6a0`, ZIP `7bc0325c54f64a885c56b47a29359f96a3bf19c361e3db41d34ba501b31c5ff8`. Hashes ZIP/JSON recalculados; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, host NeoForge 21.1.250. Reproduzir --interoperability-followup-output / --host-followup-output. QA NOT_TESTED, hook NOT_VERIFIED, NO_MUTATION.
