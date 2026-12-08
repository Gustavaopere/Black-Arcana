# Golem Boss Despawn

**✅ Contrato técnico estático — exceção de despawn para bosses da classe AbstractGolem.**

## Identidade e proveniência

Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte release 7dd7cec26830074f1745529eb8f1f533092733d0, JAR físico anteriormente identificado SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71 / SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist #030 ainda declara 8.8.0; corpo do listener também confirmado na fonte 8.8.0. Nenhuma nova prova binária ou QA física. `AdventureEvents.despawn(MobDespawnEvent):void`, marker persistente apoth.boss (Invader.BOSS_KEY). Não é dano, morte por jogador ou novo spawn.

## Ativação, condições e parâmetros

Listener @SubscribeEvent de MobDespawnEvent, lógico servidor. Só prossegue se entidade instanceof AbstractGolem, tickCount > 12000 (estrito, não >=) e getPersistentData().getBoolean("apoth.boss") verdadeiro. Invader.initBoss escreve boolean true. Obtém getNearestPlayer(g,-1.0D); sem jogador não altera resultado. Calcula dist=player.distanceToSqr(g), r=g.getType().getCategory().getDespawnDistance(), compara dist>r*r; se verdadeiro seta Result.ALLOW. Não força no tick 12000 nem no limite exato da distância. No host vanilla 1.21.1 categorias MONSTER/CREATURE/AMBIENT/AXOLOTLS/UNDERGROUND_WATER_CREATURE/WATER_CREATURE/MISC têm r=128; WATER_AMBIENT r=64. Iron Golem e Snow Golem são MISC, logo 128 blocos (quadrado 16384) se a instância é marcada. 12000 ticks = 10 min a 20 TPS, não tempo de relógio garantido; somente ticks da entidade, não presumir persistência desse contador após unload. Sem probabilidade adicional.

## Consumidor e efeitos

NeoForge Mob.checkDespawn chama EventHooks.checkMobDespawn antes de checar peaceful e persistence. Hook posta evento; ALLOW final chama mob.discard() e retorna true, pulando lógica vanilla; DENY zera noActionTime e também pula; DEFAULT permite seguir lógica vanilla. Portanto ALLOW pode remover mob que teria persistência exigida, não é simples liberação de despawn aleatório. Outros listeners podem alterar resultado. Descarte não equivale a LivingDeathEvent/kill nem garante loot, XP ou atribuição ao jogador mais próximo. Este jogador é referência espacial, não owner. Sem mana, custo, cooldown, AOE ou recurso de perk.

## Integração e validação

Authority host/provider. Não implementar segundo temporizador de remoção nem forçar kill para simular descarte. Consultar classe real e tipo de categoria, não generalizar para todo invader ou elite. [Dossiê](../EVIDENCE-8.9.0-BOSS-PROTECTION-DESPAWN-CLOUDS.md). PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
