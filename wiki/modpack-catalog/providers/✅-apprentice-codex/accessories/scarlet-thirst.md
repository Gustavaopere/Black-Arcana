# Scarlet Thirst

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Troca vida por mana em duas faixas de escassez.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `SCARLET_THIRST` → `apprenticecodex:scarlet_thirst`. Encaixe declarado em `data/curios/tags/item/ring.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

`curioTick` no lado servidor, `tickCount % 20 == 0` do portador. Requer `ServerPlayer`, vida estritamente maior que `requiredHealth` 4 [2,20], `MagicData` presente e `MAX_MANA` positivo. Cada callback consulta a vida e a reserva atuais. Sem guarda de primeira cópia neste método.

## Efeitos e parâmetros

Calcular r = mana atual / máxima em float. Para r ≤ 0,15 solicita `addMana` de 100, retira 4 de vida e pede 40 partículas. Para 0,15 < r ≤ 0,50 pede 30, retira 1 e pede 20 partículas. Acima disso retorna sem troca. `recoverEmergencyMana` e `recoverMana` admitem [0,10000], `drainEmergencyHealth` e `drainHealth` [1,20]. Executa o pedido de mana antes de `setHealth(max(1, vida − retirada))`, sem exigir ganho efetivo. A atribuição direta de vida não constrói `DamageSource`.

## Autoria, estado e rede

Incide só no jogador. Projétil, área, nível, cast, cooldown de magia e carga salva no anel são N/A. `SyncScarletThirstHealthPacket` envia ao próprio cliente o valor de vida solicitado. Reserva e limites de mana ficam no Iron's, vida na entidade. A poeira vermelha só informa a troca.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [ScarletThirst](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/ScarletThirst.java) — `curioTick(SlotContext, ItemStack)` @0–207, `drainHealthSilentNoKill(ServerPlayer, float)` @0–28, `spawnScarletDustParticles(ServerPlayer, Level, int)` @0–90.
- [ScarletThirstServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ScarletThirstServerConfig.java) — `define(ModConfigSpec$Builder)` @0–103.
- [SyncScarletThirstHealthPacket](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/network/packet/SyncScarletThirstHealthPacket.java) — `handle(SyncScarletThirstHealthPacket, IPayloadContext)` @0–13.

## Interoperabilidade e validação

A fronteira observável é o callback Curios. Uma perk em limiar ou proporção afeta o custo inclusive com recuperação configurada em zero. Mastery deve deduplicar por jogador, slot e tick e conferir variações efetivas de vida e mana. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, comparar os limites de 15% e 50%, vida exatamente no limiar, duas cópias e reserva quase cheia.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
