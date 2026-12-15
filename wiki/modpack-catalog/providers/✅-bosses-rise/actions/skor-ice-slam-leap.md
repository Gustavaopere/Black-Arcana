# Skor Gauntlet — Ice Slam Leap

- Estado: `COUNTED_EXACT` / contrato estático nível 2 (SHA-exato).

## 1) Identidade e proveniência
- Provider: **Bosses'Rise** (`block_factorys_bosses`), modId `block_factorys_bosses`, versão `2.1.2`, MC 1.21.1 / NeoForge javafml [4,).
- JAR: `block_factorys_bosses-2.1.2-neo-1.21.1.jar` (23.943.105 bytes). SHA-1 `249a5f2ba43fd341d4a2831691c154d92aa5a12d`; SHA-256 `9e230bd509e7aeb3af4c08125db0340734c0179d83483649a16e45c0ea085e8c`.
- Owner item: `block_factorys_bosses:ice_gauntlet` (`net.unusual.block_factorys_bosses.item.IceGauntletItem`).
- Tipo: ação ativa de mobilidade/ataque condicionada a salto durante uso + settlement no pouso.
- Descrição funcional (interpretação técnica): ao pular enquanto segura a manopla, o provider inicia estado de leap; ao cair, executa slam de gelo.

## 2) Ativação, causalidade e condições
- Pré-condição: `IceGauntletItem.use(...)` inicia `PlayerAnimationHandler.startAnimation(player, GauntletAttachment.ATTACK_AND_HOLD)` e delega a `ShieldItem.use(...)` (item em uso).
- Gatilho de salto: `GauntletAttachment.onJump(LivingEvent$LivingJumpEvent)` (método presente no bytecode do attachment).
- Gatilho de settlement: `GauntletAttachment.preFall(LivingFallEvent)` chama `onFall(ServerPlayer)`; quando `onFall` retorna true, `LivingFallEvent.setCanceled(true)` cancela dano de queda.
- Cadeia de animação observada no attachment: `JUMP_AND_HOLD`, `ATTACK_AND_HOLD`, `ATTACK_END` e strings `animation.yeti_gaunltet_leap_smash_start`, `animation.yeti_gaunltet_leap_smash_loop_air`, `animation.yeti_gauntlet_leap_smash_hit`.
- Condições internas exatas de `onJump/onFall` (predicados de estado): NÃO VERIFICADAS linha-a-linha nesta ficha (corpo não extraído integralmente).

## 3) Efeitos primários e secundários
- Primário: slam de gelo no pouso após leap durante uso da gauntlet (settlement no `GauntletAttachment.onFall`).
- Secundários: animações de leap/smash; cancelamento de dano de queda quando `onFall` retorna true.
- Excluídos: Ice Spike Wave (`releaseUsing` secondary-use) e freeze-on-hit (`hurtEnemy`) são raízes/procs separados.

## 4) Parâmetros e fórmulas exatos
- Constantes observáveis: `JUMP_AND_HOLD`, `ATTACK_AND_HOLD`, `ATTACK_END`; eventos `onJump`/`preFall/onFall`.
- Impulso, raio, dano, knockback e alcance do slam: NÃO VERIFICADOS (internos ao attachment). Sem inferência numérica.
- `use` delega a ShieldItem (duração padrão de shield) — duração exata herdada NÃO VERIFICADA localmente.

## 5) Grafo técnico e consumidores
- Classes: `IceGauntletItem`, `GauntletAttachment`.
- Métodos/callsites: `IceGauntletItem.use` -> `PlayerAnimationHandler.startAnimation` + `ShieldItem.use`; `GauntletAttachment.onJump`, `preFall`, `onFall`.
- Consumidores: sistema de animação player, evento de queda NeoForge, física de landing, settlement de slam no attachment.

## 6) Autoria, estado e persistência
- Owner: jogador/ServerPlayer.
- Estado: flags/animação internas do attachment (NÃO MAPEADAS). Sem persistência própria além do runtime.

## 7) Interoperabilidade e design de perks
- Superfície observável: gating por uso do item + salto/queda; cancelamento de dano de queda.
- Sem hook público verificado. Intervenção provável exigiria mixin em `GauntletAttachment.onJump/onFall`.
- Risco: mudar fall-cancel ou impulso afeta mobilidade/sobrevivência; manter autoridade do provider.

## 8) Validação e pendências
- Evidência: `javap -classpath ... -private -c -s net.unusual.block_factorys_bosses.item.IceGauntletItem` e `...GauntletAttachment` (onJump/onFall/preFall/JUMP_AND_HOLD/ATTACK_AND_HOLD/leap_smash strings) no JAR SHA-1 exato.
- Limites: corpo de `onJump/onFall` não descompilado; dano/raio/impulso NÃO VERIFICADOS; QA físico ausente.
- Próximo passo seguro (se necessário): extrair bytecode de `onFall/onJump` para parâmetros numéricos; não bloqueia identidade da raiz.
