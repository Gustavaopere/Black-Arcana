# Wandering Trader Spawn

**✅ Contrato técnico estático — alterações de spawn e permanência do comerciante.**

## Identidade e proveniência

Provider apotheosis, Apotheosis 8.9.0 / Minecraft 1.21.1 / NeoForge / Java 21. Fonte release `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`; JAR físico anteriormente documentado `Apotheosis-1.21.1-8.9.0.jar`, SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada em `d487474675ac20a6fd11491c9e26fc1a031302e0` ainda declara 8.8.0; não inferir versão instalada atual. [Dossiê](../EVIDENCE-8.9.0-WANDERER-TRADES.md). Sem novo entity type; altera net.minecraft.world.entity.npc.WanderingTraderSpawner por mixin.WandererSpawnerMixin declarado no JSON gerado obrigatório. Host 1.21.1 confrontado com espelho decompilado de terceiros em namespace Yarn e árvore NeoForge pinada (não código oficial Mojang).

## Ativação, condições e parâmetros

No tick host, regra de spawn do trader, contador 1200 ticks e atraso 24000 ticks; gamerule de mob spawning antes do sorteio. Chance armazenada inicia 25, acumula 25 por tentativa e clamp superior muda 75→90 via replaceMaxChance(int):int; sorteio usa valor anterior i e nextInt(100)>i cancela, ou seja (i+1)/100 para i inteiro entre 0 e 99. Sucesso redefine chance em memória para 25. No ramo spawn, replaceRng(int):int troca constante 10→4: com jogador escolhido, segunda guarda passa quando RNG retorna 0 (1/4, não 1/10). Sem jogador host retorna true sem criar entidade; não confundir sucesso lógico com spawn real. Depois procura POI meeting em raio 48, fallback posição do jogador, testa posição, colisão, biome e spawn aceito. Não há probabilidade global fixa de criação bem-sucedida.

## Efeitos, targeting e estado

findSpawnPositionNear(LevelReader,BlockPos,int,CallbackInfoReturnable<BlockPos>) injeta HEAD cancellable, somente se config server-authoritative Underground Trader default true. Até 10 amostras: x/z = centro + nextInt(radius/2) - radius/4, y=centro+nextInt(5); divisões inteiras. Para raio 48, x/z -12..11 e y 0..4; para llamas host usa raio 4, -1..0. Loop de busca vertical possui condição inicial j=1 e j>7: corpo nunca executa. Não descrever busca efetiva de chão a sete blocos. Se ON_GROUND valida, retorna posição e interrompe vanilla; se todas falham, vanilla continua. Host ainda testa colisão 2x3x2 e biome proibido do trader; llama usa mesma busca de posição mas criação própria. replaceDespawnDelay(int):int 48000→28000 ticks (23 min 20 s a 20 TPS), não tempo real garantido. Host registra UUID, alvo de movimento e despawn; salva DespawnDelay e wander_target em NBT. Host decrementa/pausa segundo seu lifecycle; não equivale à duração da oferta. Nenhuma nova classe de entidade, dano, custo de cast ou mana.

## Interoperabilidade e validação

Pontos observáveis: constantes de chance e tempo, configuração e seleção de posição, sem novo hook homologado. Não disparar spawns concorrentes; authority host/provider server. Ver [dossiê](../EVIDENCE-8.9.0-WANDERER-TRADES.md) para fontes e hashes. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `NO_MUTATION`, fail-closed, `NOT_VERIFIED`, `NOT_TESTED`. Sem execução dos mixins, nova prova binária ou configuração física.

## Versão declarada 8.8.0 — complemento de fonte

O corpo do mixin, a configuração e sua presença no arquivo obrigatório de mixins mantêm fonte. Não significa que o mixin foi executado em ambas as instalações. Ver [comparação pinada com Placebo 9.9.2](../EVIDENCE-8.9.0-WANDERER-TRADES.md#complemento-diferencial--versão-declarada-880--placebo-992). A divergência de instalação permanece; o certificado ativo 8.8.0 usa a evidência específica acima, sem transferência automática da prova 8.9.0 ou promoção de QA/hook.
