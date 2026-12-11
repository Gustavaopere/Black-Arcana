# Tendon Whip

**✅ Contrato técnico estático certificado — publisher primário 2.1.13 (evidência 2.3.0 preservada) — 02/12/2026.** Tipo: ação independente de item para combate/mobilidade. Arma corpo a corpo com comportamento adicional ligado ao acerto. A métrica histórica de magias estritas excluía este objeto; sua ficha não cria novo spell/cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (mod ID `alexsmobs`), Minecraft 1.21.1 / NeoForge / Java 21. JAR publisher 2.3.0, `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`: coincide com o fingerprint de instalação registrado no dossiê; modlist publicada ainda 2.1.13. Classe `com.github.alexthe666.alexsmobs.item.ItemTendonWhip`, SHA-256 `7d0ce3e97d7470f064fa7d340f0105d0d0c7afb943ab2fdc5863c47670a5249c`. Classfile idêntico ao publisher 2.1.13, sem inferir equivalência transitiva. Recurso de receita `data/alexsmobs/recipe/tendon_whip.json`, SHA-256 `29e4a1682fecbc1c48b43dd13fe612bed97c8959178ff903737682629caaa2fb`, igual entre JARs. Registry ID confirmado: `alexsmobs:tendon_whip`; aquisição e receita demonstradas nos lotes abaixo.

## Histórico de evidências por lote

> As pendências intermediárias abaixo refletem o estado de cada coleta. O fechamento vigente está na última seção.

## Ativação, efeitos, parâmetros e custos

hurtEnemy(ItemStack,LivingEntity,LivingEntity)Z possui 12 instruções, chama launchTendonsAt(ItemStack,LivingEntity,Entity)Z @4 e depois SwordItem.hurtEnemy(ItemStack,LivingEntity,LivingEntity)Z @12. O primeiro é um seam nativo concreto, não hook mutador homologado.

O método de entrada não fecha dano, multiplicador, número/alcance dos tendões, cooldown ou desgaste. Não presumir que cada tendão represente um cast ou hit aceito.

Mana, escola, nível de magia e custo de mana próprios não aparecem na projeção de entrada; não presumir sistema de spellcasting. Valores de durabilidade, aquisição, condições de custo e parâmetros não comprovados permanecem NÃO VERIFICADOS. Solicitação ao host não equivale a efeito aceito/aplicado.

## Targeting, consumidores, autoria e estado

Consumidor launchTendonsAt ainda não analisado; seleção de alvos, cadeia, owner, dano secundário, eventos e descarte precisam prova.

## Interoperabilidade e limites

Black Arcana não deve duplicar a execução nativa. RPG Skill Tree pode futuramente avaliar parâmetros de custo, progressão/Mastery e efeito, após fechamento dos consumidores e validação da integração. Sem API/hook mutador seguro comprovado: `NO_MUTATION` / fail-closed. Ponto de intervenção é observável, não homologado.

## Validação e pendência individual

[Relatório diferencial e proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [inventário histórico](../INTERACTION-DISPOSITION-2.1.13.md) · [CI e artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46913743654). Projeções de métodos obtidas no JAR SHA-exato e relatório ZIP/JSON verificado localmente. A coleta inicial isolada não constituía certificação nível 2.

Inspecionar launchTendonsAt, suas entidades e handlers, regras de hit/escala/custos e atributos registrados; manter deduplicação de procs.

`static_technical_contract=COMPLETE`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `provider_universe_closed=false`.

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

AMItemRegistry.<clinit> @2570–2581; lambda$static$138; getMaxDamage(ItemStack)I=450. Receita: 3 dropbear_claw, 3 elastic_tendon, 1 item c:rods/wooden → 1. isCharged: Player.getAttackStrengthScale(0.5f)>0.9f. onLeftClick @1–34 exige stack correto e Player charged; clip VISUAL/NONE dos olhos por 12 blocos; Level.clip retorna BlockHitResult, não presumir alcançabilidade do ramo instanceof EntityHitResult. Alternativa @159–275 busca LivingEntity na caixa do usuário inflada 12, escolhe Mob não aliado, distinto do caster, LOS e menor distância. Alvo encontrado → desgaste 1 antes de launchTendonsAt. hurtEnemy chama launchTendonsAt antes de super.hurtEnemy, não dois casts.
TendonWhipUtil SHA-256 e4550563f4ca49d65be68ce0d6cf02b3451648af6d4a52c457e794c65db697cf: canLaunchTendons permite último ausente/removido ou distância>30; retractFarTendons remove e limpa referência. launchTendonsAt @9–124 verifica disponibilidade, retract, servidor e alvo; cria segmento, tenta spawn, depois escreve creator UUID, from/to IDs, progresso 0, glint e última referência.
EntityTendonSegment SHA-256 7d63606d63fd1eb3b7b25ef14c74b8f1ae09f4bf2980a4d6d8458a26e9937f55. getDamageFor(LivingEntity,LivingEntity)D Code SHA-256 f5c3f9b6dd030bfdd172485045e53b601d99af13c6dd7bf009e3fdb170d09469: seleciona main-hand se TENDON_WHIP, senão offhand; base synced DAMAGE + AMCompat.getDamageBonus(stack,target) se stack selecionado é TENDON_WHIP. getDamageForItem consulta attackDamageOf(stack,MAINHAND). tick @249–339 servidor, hasTouched=false e progresso≥3 marca touched, creator LivingEntity e alvo distinto → mobProjectile; enchantDamageEffects apenas se hurt aceito. @346–543: servidor sem hasChained, targetsHit>3 retract; senão alvo LivingEntity e progresso≥3 consulta caixa do segmento inflada 8, exclui já tocados, isValidTarget/LOS, escolhe mais próximo. createChain preserva creator UUID, copia lista + novo alvo e targetsHit+1; isValidTarget aceita Mob não aliado em ambos sentidos ou UUID lastHurtMob/lastHurtByMob do creator. Não inferir total de hits sem defaults. Pendências: DAMAGE/contador/progresso iniciais, getDamageBonus/hurt/enchantDamageEffects, registro e lifecycle.

Esta seção registra uma etapa histórica da investigação; o fechamento vigente está no final da ficha. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Registro e consumidores — evidência complementar 02/12/2026

AMEntityRegistry.lambda$static$109, Code SHA-256 ba59052f6bf191b12e5820834dd04d4e63f9709f9c13cf40d35ca1920a7206f4, bootstrap #85 liga EntityTendonSegment, alexsmobs:tendon_segment MISC sized(0.1f,0.1f), fireImmune. ItemTendonWhip.<init> @8–60 Tier IRON, modificadores MAINHAND ADD_VALUE ATTACK_DAMAGE +4.0 e ATTACK_SPEED −3.0; não confundir com dano total. defineSynchedData Code SHA-256 ef19344c0531d6701d1f69d4024a9b013817f88e9c6d5734e810c0079e6a2d1d: CREATOR_ID vazio, FROM_ID=-1, TARGET_COUNT=0, CURRENT_TARGET_ID=-1, PROGRESS=0, DAMAGE=5.0f, RETRACTING=false, HAS_CLAW=true, HAS_GLINT=false. AMCompat.getDamageBonus(ItemStack,LivingEntity)F Code SHA-256 76790b5c8ead87f989332851cf78efea9767f8e7cdfef2fcbdd616a92d5ae24c retorna 0.0f; getDamageFor usa DAMAGE, sem adição desse helper; o default 5 é recalculado por onJoinWorld conforme a correção abaixo. tick @310–320 passa creator e sua segunda resolução a getDamageFor, não alvo atingido. AMCompat.hurt delega Entity.hurt e retorna booleano; se aceito enchantDamageEffects delega EnchantmentHelper.doPostAttackEffects em ServerLevel com mobAttack(creator), diferente do mobProjectile do dano. Progress +1/tick se <3 e não retracting; −1 se >0 e retracting (snapshot inicial); a 0 em retirada marca anterior retracting, atualiza/limpa última referência e remove. TARGET_COUNT 0, createChain incrementa 1, >3 impede nova cadeia após estágio de dano: geração normal admite índices 0..4, até cinco segmentos, não cinco hits garantidos/únicos. NBT save/load próprios vazios, não garantir reconstrução após reload. TendonWhipUtil.getLastTendon usa UUID como gate servidor mas resolve pelo ID; Citadel guarda LastTendonUUIDAlexsMobs e LastTendonIDAlexsMobs. Pendências: onJoinWorld, hasLineOfSight e dispatch relevante; separar engenharia de integração.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

### Correção material — cálculo de dano no primeiro tick

**DAMAGE=5.0f é somente default sincronizado, não o dano normal da cadeia.** EntityTendonSegment.tick @10–19 chama onJoinWorld()V quando tickCount<1, antes de Entity.tick @75. onJoinWorld Code SHA-256 c97bb2d9d26c5416edeabada78156e7c46ff0e91baa3c807e82459a9281c04a0 resolve creator (fallback Level.getPlayerByUUID), fromEntity; somente se creator Player escolhe main hand TENDON_WHIP senão offhand. @109–134, se from EntityTendonSegment, escreve max(2, from.getBaseDamage()−1); caso contrário @137–144 calcula getDamageForItem(stack). @146–158 grava DAMAGE. AMCompat.attackDamageOf(ItemStack,EquipmentSlot)D soma amount() de todos os modificadores ATTACK_DAMAGE observados por forEachModifier(MAINHAND), acumulador inicial 0, sem aplicar cálculo total de atributos do jogador; bootstrap #0 liga lambda$attackDamageOf$0. No stack padrão com modificador próprio +4, a raiz solicita base 4, segmentos subsequentes normalmente 3, 2, 2, 2, condicionado à resolução do creator/from e modificadores efetivos; se creator não Player, não entra nessa inicialização e default 5 pode persistir. getDamageBonus retorna 0.0. hasLineOfSight(Entity)Z Code SHA-256 420e341835e9904751b00b433ea5e508c9528524fe9035cda5c1f6a95b43d489 exige mesmo Level, distância de olhos<=128 e clip COLLIDER/NONE com resultado MISS; 128 não substitui busca da cadeia em AABB inflada 8. Resta localizar dispatch efetivo de ItemTendonWhip.onLeftClick e eventual ingresso em callback próprio, não presumir todos os cliques. Mantida parcial.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## ✅ Fechamento estático nível 2 — dispatch de clique e cadeia

ILeftClick SHA-256 908b1c0e6ec8fe689f37120f1c7930ed0f1a4b2716c065bc6a2e5a4a12f176cd declara onLeftClick(ItemStack,LivingEntity)Z. ServerEvents.onPlayerLeftClick(PlayerInteractEvent.LeftClickEmpty)V Code SHA-256 b70868ee4933e8f6b7b2aa6e913e2e1906ab1a67d3fc974c68a78b2d55dd72df: @2–17 lê offhand/mainhand; @19–54 testa ILeftClick na offhand e chama @47, descarta booleano; @55–92 repete mainhand @85. Se qualquer item implementa a interface e Level.isClientSide, @107–110 envia MessageSwingArm.INSTANCE ao servidor; não depende do retorno do callback. AlexsMobs.setup @186–204 registra MessageSwingArm com bootstraps #35 write, #36 read, #37 MessageSwingArm$Handler.handle. Classe Handler byte-idêntica a794d313b331c2bbd2592be1945a8ac3a57ef00a422761a5b9b45c39dabde492. Seu consumidor lambda$handle$0(AMNetContext)V Code SHA-256 f250a7bf10d8c0440bbc2da7bfcf5d70246c3e2a52722dc0c3144b44fa70dada @1–8 resolve sender ServerPlayer e retorna se null; @11–51 offhand atual → ILeftClick.onLeftClick, @52–76 mainhand atual → mesmo contrato; não recebe target, mão ou dano dessa lambda. O corpo do método externo handle não foi retido; enfileiramento exato não é inferido. O callback direto e consumidor por sender estão delimitados; launchTendonsAt possui gate servidor, portanto não duplicar a execução cliente/servidor ou considerar cada callback cast aceito. ServerEvents.onPlayerAttackEntityEvent não contém ILeftClick, caminho de acerto do item é hurtEnemy já documentado.

Atributos, cadência por ataque carregado, seleção inicial em caixa inflada 12, LOS, custos, encadeamento em caixa inflada 8, owner, progressão/retração, dano de segmentos e ausência de NBT próprio estão provados nos lotes anteriores. Dano inicial recalculado de ATTACK_DAMAGE por onJoinWorld, não default 5; decaimento max(2,prev−1); getDamageBonus=0.0; cinco segmentos possíveis, não cinco hits aceitos. Sem mana/escola/nível de spell, sem cooldown independente comprovado: gate de charge e estado do segmento são condições nativas. Aceitação de spawn/hurt, deduplicação de mensagem/replay e integração de perks não são homologadas. STATIC_TECHNICAL_CATALOG_ONLY / SHA_EXACT_BINARY_BEHAVIOR / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## ✅ Reancoragem primária 2.1.13 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. A evidência 2.3.0 permanece separada; versão física atual não inferida.

Classfile SHA-256: ItemTendonWhip 7d0ce3e97d7470f064fa7d340f0105d0d0c7afb943ab2fdc5863c47670a5249c; EntityTendonSegment 7d63606d63fd1eb3b7b25ef14c74b8f1ae09f4bf2980a4d6d8458a26e9937f55; TendonWhipUtil e4550563f4ca49d65be68ce0d6cf02b3451648af6d4a52c457e794c65db697cf.

Item registry @2570–2581 bootstrap233 → factory $138; entity registry @1868–1879 bootstrap303 → factory $109, nested #84 → EntityTendonSegment.<init>(EntityType,Level), 0.1×0.1 fireImmune. AMCompat.attackDamageOf e lambda$attackDamageOf$0 têm projeção simbólica igual (CP/Code hash não usados isoladamente). closure.json: ILeftClick e MessageSwingArm$Handler classes byte-idênticas; ServerEvents.onPlayerLeftClick 53 instruções SHA-256 Code b70868ee4933e8f6b7b2aa6e913e2e1906ab1a67d3fc974c68a78b2d55dd72df igual; AlexsMobs.setup @186–204 bootstraps #35/36/37 mesmos write/read/handle. O corpo externo handle não foi retido, enfileiramento e deduplicação seguem limites explícitos. Dano raiz/decrescente, alcance e cadeia mantidos.

CI 47685366215 / job 146195559160 SUCCESS / artifact 16003330039; ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, old-consumers.json SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, last-gaps.json SHA-256 f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Recalculados nesta sessão; confronto consumers.json 2.3.0 artifact 15666579488 e closure.json artifact 15675140022. Comparação local das instruções usando opcode e operandos/símbolos resolvidos; invokedynamic resolvido para MethodHandle/descritor, não apenas índice CP. As 43 entradas de recursos retidas são iguais (conteúdo e hashes). Todos os métodos de registry selecionados têm projeção resolvida igual; não afirmar igualdade do registry inteiro. 25 métodos comuns AMCompat iguais por projeção simbólica. 7 classes Item principais byte-idênticas; Stink Ray delta explícito. Não inferir igualdade de outros métodos ou runtime.

Ação já certificada em 2.3.0; o certificado vigente passa a 2.1.13 pela prova independente de suas cadeias materiais, não mera troca de metadados. Preservam-se parâmetros/custos e limites do fechamento anterior, com deltas explicitados acima. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
