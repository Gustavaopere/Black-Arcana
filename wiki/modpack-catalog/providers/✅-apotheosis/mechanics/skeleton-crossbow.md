# Skeleton Crossbow

**✅ Contrato técnico estático — comportamento de combate com besta para AbstractSkeleton.**

## Identidade e ativação

Apotheosis 8.9.0, Minecraft 1.21.1/NeoForge/Java 21; release `7dd7cec26830074f1745529eb8f1f533092733d0`, JAR físico previamente documentado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada indica 8.8.0; não presume equivalência de versão ou instalação atual. AbstractSkeletonMixin implementa CrossbowAttackMob e cria RangedCrossbowAttackGoal(this,1,15F). HEAD reassessWeaponGoal()V server: remove goal próprio sempre; se encontra CrossbowItem por predicate (main hand primeiro, fallback offhand), remove melee/bow goals, registra prioridade 4 e cancela vanilla. Sem besta deixa host escolher. Host reassess em construção, finalize/load e equip server; não cria outra entidade ou item. HEAD performRangedAttack(LivingEntity,float):void: com besta chama performCrossbowAttack(this,1.6F) e cancela caminho arco, ignorando velocidade/target de argumento; consumidor usa getTarget(). setChargingCrossbow é no-op; onCrossbowAttackPerformed zera noActionTime. Comentário do mixin menciona canFireProjectileWeapon, mas classe não contém essa injeção; não inferir mudança nesse método.

## Targeting e parâmetros

Host RangedCrossbowAttackGoal (NeoForge amplia predicate a CrossbowItem) exige target vivo e besta, controla MOVE/LOOK. Alcance de navegação 15 blocos (225 distância²), não distância máxima de dano. Ao ficar fora do alcance ou visibilidade contínua <5 ticks, enquanto attackDelay==0, navega velocidade modifier 1 (UNCHARGED) ou 0.5; atualiza caminho após 20–40 ticks; caso contrário para. Olhar 30°/30°. UNCHARGED inicia uso da mão selecionada quando não navega; CHARGING aguarda uso >= duração host floor(20 × EnchantmentHelper.getCrossbowChargeTime(stack,user,1.25F)), nominal 25 ticks sem modificação. Interrupção retorna UNCHARGED. Após release muda CHARGED, atraso 20+nextInt(20) =20–39 ticks; depois READY_TO_ATTACK e linha de visão para disparar e voltar UNCHARGED; não prometer intervalo fixo, nem impor 15 como hard cap do disparo. stop limpa target/visibilidade e interrompe uso segundo host.

CrossbowAttackMob.performCrossbowAttack escolhe mão CrossbowItem por predicate, chama CrossbowItem.performShooting com speed 1.6F, divergence 14−4×difficulty ID, alvo atual; onCrossbowAttackPerformed depois da tentativa. Host server consome CHARGED_PROJECTILES e só dispara se não vazio. Monster.getProjectile usa held ammo compatível ou fallback nova arrow, quantidade do carregamento é EnchantmentHelper.getProjectileCount(base 1); custo munição pelo ammo-use host e durabilidade por projétil 1, firework 3, antes de modificações nativas. Não player→não marcar crítico por flag de shooter player; afixos/gemas/encantamentos podem alterar efeitos, não recensear dano deles. Dano, tipo, status, impacto pertencem ao projétil/arma e consumidores já catalogados; nenhum dano fixo, mana ou custo de perk adicional. SkeletonModelMixin client anima mainhand CrossbowItem, charging via isUsingItem; não cria autoridade do tiro e pode não refletir offhand.

## Boundary

Goal selector, método de ataque, arma e contexto server são produtores/consumidores; não adicionar goal ou disparar novamente. Não pressupor que outros subclasses/mods que sobrescrevem métodos sigam esta rota. Sem alteração do targetSelector pelo mixin.

## Authority e validação

Não executar a ação por fora do produtor nativo. `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`. Prova estática pinada e limites no [dossiê](../EVIDENCE-8.9.0-GEM-CASE-CROSSBOW.md); não nova paridade binária, execução de menu ou QA física.

## Versão declarada 8.8.0 — contrato estático ativo

AbstractSkeletonMixin 44c689a2 e SkeletonModelMixin 33ebc96b invariantes na comparação de árvores; mixins common/client explicitamente registrados em JSON 8.8.0 b8b992e6. Cadeia host 1.21.1/NeoForge 21.1.250 da ficha mantém goal, timing e parâmetros; ausência dos bônus novos 8.9.0 não altera o contrato nativo da AI.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
