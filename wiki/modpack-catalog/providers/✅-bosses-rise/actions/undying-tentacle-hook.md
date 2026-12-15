# Undying Tentacle — Hook

- Estado: `COUNTED_EXACT` / contrato estático nível 2 (SHA-exato).

## 1) Identidade e proveniência
- Provider: **Bosses'Rise** (`block_factorys_bosses`), versão `2.1.2`, MC 1.21.1 / NeoForge.
- JAR SHA-1 `249a5f2ba43fd341d4a2831691c154d92aa5a12d`; SHA-256 `9e230bd509e7aeb3af4c08125db0340734c0179d83483649a16e45c0ea085e8c`.
- Owner item: `block_factorys_bosses:undying_tentacle` (`UndyingTentacleItem`).
- Tipo: ação ativa de hook/pull (uso normal).
- Descrição funcional: lança hook; puxa entidade alvo ou ancora em bloco e puxa o usuário.

## 2) Ativação, causalidade e condições
- `use`: se secondary-use ativo, roteia para summon (raiz separada). Senão: trigger anim `whip` (`triggerAnim(player,"main_controller","whip")`).
- Server-side (`ServerLevel`): `addCooldown(this, 40)`, `hurtAndBreak(1, serverLevel, player, slot)`, som `UNDYING_TENTACLE_THROW_FORTH`.
- Seleção de alvo: busca entidades em AABB do player inflada por 40.0, seleciona candidato mais próximo (stream/min por distância).
- Se alvo presente: executa branch de alvo (lambda) aplicando efeito de hook/pull.
- Se ausente: fallback faz `Level.clip` eye->eye+view*40.0 (COLLIDER/NONE); se hit não MISS calcula `(hitLocation - playerPos) * 0.25` e aplica movimento ao jogador.
- Retorna `InteractionResultHolder.consume_partial(...)`.

## 3) Efeitos primários e secundários
- Primário: deslocamento de entidade alvo ou do jogador (hook/pull).
- Secundários: animação whip, som throw_forth, cooldown 40, durabilidade 1.

## 4) Parâmetros e fórmulas exatos
- Cooldown: 40 ticks.
- Durabilidade: 1.
- Alcance de busca de entidade: AABB inflate 40.0.
- Alcance de clip: `viewVector.scale(40.0)`.
- Fator de pull em fallback de bloco: `delta = (hitLocation - playerPos) * 0.25`.
- `getUseDuration()=40`, `getUseAnimation()=BOW`.

## 5) Grafo técnico e consumidores
- Classe: `UndyingTentacleItem`.
- Métodos/lambdas: `use`, `playSound`, `lambda$use$1..4`.
- Calls: `ServerLevel.getEntities`, `Level.clip`, `ItemCooldowns.addCooldown`, `ItemStack.hurtAndBreak`, `triggerAnim`.
- Recurso: `recipe/undying_tentacle.json` (aquisição).

## 6) Autoria, estado e persistência
- Owner: player. Sem estado persistente próprio.

## 7) Interoperabilidade e design de perks
- Superfície observável: cooldown 40, ranges 40, pull factor 0.25, durabilidade 1.
- Sem hook público verificado; risco de mobilidade forçada em PvP/servidor.

## 8) Validação e pendências
- Evidência: `javap -classpath ... -private -c -s net.unusual.block_factorys_bosses.item.UndyingTentacleItem` no JAR SHA-1 exato.
- Limites: corpo exato da lambda de alvo (dano/efeito) não totalmente decompilado; comportamento fino de colisão/pull NÃO VERIFICADO; QA físico ausente.
