# Mimic Octopus

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro entity: `alexsmobs:mimic_octopus`.
- Registro binário: AMEntityRegistry.<clinit> @1171–1182.
- Classes/declaracões relevantes: EntityMimicOctopus 78d5572450364a94c8bbc2b45ad5386b1ebe0b11881d7e94aa90463a60fc15df; mobInteract, tick, mimicEnvironment, isActiveCamo, setUpgraded, travel.

## Comportamento e escopo

Dossiê §3: camuflagem, imitação de formas/ataques. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver state machine, formas, ativação, cooldown e dano; subdividir apenas se raízes independentes forem comprovadas. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Camuflagem e interação observadas

`isActiveCamo` Code `28370f102142147b392add6c0df098437aebec7f9f87be94f6c50f34078661b0`: state OVERLAY e mimickedBlock não nulo. `mimicEnvironment` Code `d0e2f0c873908ca5333fb02a781bd77b082fdf31c3805fc34f650bd6051dba1c`: se !stopChange, obtém getPositionDown; se bloco não vazio, seta OVERLAY e BlockState observado; stopMimicCooldown=nextInt(2200), mesmo sem bloco. Não confundir camuflagem visual com invisibilidade ou invulnerabilidade.

`mobInteract` Code `b58b5db7ba101cfcac0cb54ae391867e43d7d04b73da2147e392689a4969a859`: ramos por getStateForItem e tags MIMIC_OCTOPUS_TOGGLES_MIMIC (toggle stopChange), MIMIC_OCTOPUS_TAMEABLES (inclui cura de 5 no ramo domesticado/ferido), MIMIC_OCTOPUS_MOISTURIZES (se moisturization<24000, valor 48000), MIMIC_OCTOPUS_ATTACK_FOODS (ramo domesticado ainda não upgraded: sucesso de upgrade depende do contador/alimentação e chance; seta MIMICUBE, upgraded=true, stopChange=false e limpa bloco). Ramo de comando exige domesticação e isOwnedBy; ciclo de três comandos 0–2 e sentar conforme comando 2. Não atribuir todos os ramos a isOwnedBy: testar os gates individualmente. Restam mapa de itens/formas, consumo e probabilidades por ramo, consumidores de AI/laser/explosão, visibilidade e persistência; não certificar mecânicas ofensivas apenas pelo nome do estado.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. PARTIAL / NO_MUTATION.

## Condições, custos e tags de interação fechados (07/12/2026)

`mobInteract(Player,InteractionHand)` Code `b58b5db7ba101cfcac0cb54ae391867e43d7d04b73da2147e392689a4969a859`, 2.1.13: @0–24 lê stack, resolve getStateForItem e invoca super antes dos ramos próprios. @26–92, forma reconhecida e isTame: se mimicCooldown=0, troca estado, cooldown=20; stopMimicCooldown e camoCooldown=120 se upgraded, senão 1200, limpa mimickedBlock; retorna SUCCESS mesmo quando cooldown impede troca. Não há débito direto nessa janela. @93–162, domesticado e tag TOGGLES_MIMIC: inverte stopChange; quando desativa chama mimicEnvironment, sem shrink direto. @163–295, não domesticado e tag TAMEABLES: solicita usePlayerItem, evento EAT e som, incrementa fishFeedings; só OVERLAY sem mimickedBlock permite tame. Se contagem>5 e random.nextInt(2)==0 **ou** contagem>8, chama tame(player) e event7; 6–8 alimentações 50% por tentativa elegível, a partir de 9 determinístico se gates passam, não uma chance cumulativa universal. @296–365 domesticado + TAMEABLES: HP<max → usePlayerItem, heal(5), SUCCESS; HP cheia → PASS sem débito explícito. @366–438 domesticado: tenta bucketMobPickup antes da hidratação; tag MOISTURIZES e moistness<24000 → seta 48000, solicita uso de item. @439–548 não upgraded, tag ATTACK_FOODS: incrementa mimicreamFeedings; sucesso se >5 ou (>2 e nextInt(2)==0). Assim 3–5 têm 50% por tentativa, a partir de 6 determinístico sob gates; sucesso muda para MIMICUBE, upgraded=true, stopChange=false, limpa bloco, stopMimicCooldown=40; solicita usePlayerItem inclusive em falha de upgrade. Não tratar comentário da tag como fórmula. @549–761 chama interactLivingEntity; se nem interação do item nem super forem SUCCESS, tame e isOwnedBy, shift permite colocar cópia count=1 na mão vazia do pet com shrink(1) explícito sem gate creative local, ou solicita drop da mão atual e limpa; sem shift e !isFood cicla command 0..2, senta no 2. Nenhuma guarda isClientSide própria visível no corpo; não inferir aplicação duplicada ou efetiva. `usePlayerItem` é solicitação ao host, não débito físico provado.

Tags `replace=false`, conteúdo idêntico por SHA-256 entre source oficial e JAR:

| Recurso publisher (`data/alexsmobs/tags/…`) | Membros | SHA-256 | Blob oficial |
|---|---|---|---|
| item/mimic_octopus_attack_foods.json | alexsmobs:mimicream | f163dabca751cf5949fd5503a6e3e33d1999cc3439720cd97e2e7c0ef1fa8507 | 82706dff31758c6a0b790ee793d8fb1098f0adca |
| item/mimic_octopus_tameables.json | alexsmobs:lobster_tail, alexsmobs:cooked_lobster_tail | 614f1aa40748ddd05e2b6a3dc3f7687cac81720ca97b84fc9bafa5a71f75d29d | efb962e809da8cb9f2641d1157de35ce39dcc4f5 |
| item/mimic_octopus_breedables.json | minecraft:tropical_fish | 649f7a5752fd55f6945e7fcef81f900acf10ea10fe350117d5d1d38a2a1ca338 | 6325b184ebfd693f72f8f5ab6f7adce2639d3d0a |
| item/mimic_octopus_creeper_items.json | minecraft:gunpowder, minecraft:creeper_head | f4ae6e69838611e9129456612ac68f502420ea63bc5536126b452b2953b3ca77 | ef3cae9e23041c7f2fed953d7c3a4e338a1f0659 |
| item/mimic_octopus_guardian_items.json | minecraft:prismarine_shard, minecraft:prismarine_crystals | 6e0ab37642ea0a580c7aca9aca1167f3522eed635b963b86b9c99452b0de777a | a819318cdfbcf5e7f19bdf2889894dc4046ed18b |
| item/mimic_octopus_moisturizes.json | minecraft:slime_ball | 7ed758bca6722f521932c25e47522bbd6d2d019baff791d07eb270f9bab02c61 | b3ab5923235a0d344fb461db04bafe8f786dbea8 |
| item/mimic_octopus_pufferfish_items.json | minecraft:pufferfish, minecraft:pufferfish_bucket | b65aaba6bc297fdcba85a3a0663a5c855cff14d83ee9cca5004a19bd4d47f7f2 | fe6d0c09b7eb09972079a98a94ba3d50e1f33706 |
| item/mimic_octopus_toggles_mimic.json | minecraft:ink_sac | 6bc8e350d823801b73e0469459cec93ff1a6423deae28adb12686ca70d2fb396 | 3be13ed492db8bf123c30ba9da8065683e0e9cf9 |
| entity_type/mimic_octopus_fears.json | minecraft:drowned, minecraft:dolphin, alexsmobs:orca, alexsmobs:hammerhead_shark, alexsmobs:mantis_shrimp, alexsmobs:cachalot_whale, alexsmobs:frilled_shark, alexsmobs:catfish, alexsmobs:caiman | b4f3f0e0da56c9390d4a629473fc297313657cc37ea5f2c88a180412fbe82f1d | aa06cb6375274dcbc9b1bea1664f477cdecd468f |

Correspondência individual do recurso (não do código-fonte integral): origem oficial [Codx-org/AlexsMobsContinued@e0dda181](https://github.com/Codx-org/AlexsMobsContinued/tree/e0dda181b999b3df09c4a4f7fd41e55f1b621ed8/src/main/resources/data/alexsmobs), conteúdo UTF-8 recuperado pelo blob e SHA-256 recalculado igual ao `resource_hashes` do publisher 2.1.13 em residual.json (artifact 16015359633, CI 47713944491, ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61; JSON SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd). Caminhos legados source `tags/items` e `tags/entity_types` correspondem aos recursos publisher `tags/item` e `tags/entity_type` somente quando o conteúdo SHA-256 coincide. Config/datapack efetivo não inferido.

Ainda falta fechar getStateForItem e consumidores de combate/AI, efeito de cada forma, persistência e gate de autoridade. A prova de membros não prova que os consumidores usem todos eles da mesma forma; não afirmar efeito ofensivo, medo universal ou comportamento instalado.

Evidência exata reutilizada: CI [47728885449](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47728885449), job 146333409508 SUCCESS, artifact 16021416851, ZIP SHA-256 c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0, interoperability.json SHA-256 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b. Ambos recalculados nesta sessão. Publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Contrato parcial; NO_MUTATION.

### Seleção de forma, visibilidade e estado
getStateForItem Code `0be981b8bd785eff9583e92c54e21a9b806441d6f386ddf4ff0c732c00df5f31`: ordem tags CREEPER_ITEMS→GUARDIAN_ITEMS→PUFFERFISH_ITEMS, senão null. getVisibilityPercent Code `bd74a39d8e062a5ea4c3aa99e9d753f90d036119da37b1564c0d85a4e8f0cfc4` multiplica resultado herdado por 0.10000000149011612 se isActiveCamo, senão delega. Não equivale à invisibilidade absoluta. hasGuardianLaser Code `9e7f51a08831a1b4503bd8eb233ce2468b2c9d4a660af2622d6595b6cabf9244`: entity ID !=-1, upgraded e água/bolha. getGuardianLaser Code `75e341faf0cd19b1af6f4caeb1077a3dce04ccd711e1b6a6f328712db30f42c1`: servidor retorna target; cliente resolve/cacheia LivingEntity por ID. isTargetBlocked Code `b02604677d5eacd18394f71d5f5ac95a0eddc8661f6a1d01edf0f7ec9e1fcf26`: clip COLLIDER/NONE de eye position ao ponto, não MISS bloqueia. creeperExplode Code `26d35b16cc0638d4ede746ace6714cb0d412c76149b9df81343461d0919e2346`: cria Explosion com source this, DamageSources.mobAttack(this), raio/parâmetro potência 1+nextFloat, sem fogo, KEEP; chama explode/finalizeExplosion(true); preventSelfHarm preserva/restaura delta anterior, não prova imunidade a todo dano. Save/load `012918607b52b19b4a1bf75a18a39d9547e6f7713a772cb4624028edc7fa33a9` / `950045d74df9e9b0282d31bc5d6afc29e92e35e7564bedf6ddf2222fa64cd10c` persistem MimicState ordinal, Upgraded, Sitting, OctoCommand, Moistness, FromBucket, StopChange, MimickedBlockState (se não null; leitura air→null), CamoCooldown, MimicCooldown, StopMimicCooldown, FishFeedings, MimicreamFeedings. setMimicState `677fbb75977193e6e4a8a7b6a20df67f6b34a68e4d1166b21f207a9e23a4ecf5` preserva ordinal anterior quando diferente e escreve novo. Restam produtores das formas no AI e fórmulas de ataque, sobretudo laser e pufferfish. PARTIAL.

**Reprodução:** CI 47890804971, jobs 146880210628/146880211227 SUCCESS; artifact 16091644451, interoperability-followup.json SHA-256 `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`, ZIP `3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26`; host artifact 16090294334, host-followup.json SHA-256 `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`, ZIP `b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745`. Publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, host NeoForge 21.1.250; hashes recalculados. Reproduzir --interoperability-followup-output / --host-followup-output. NO_MUTATION; QA físico NOT_TESTED.
