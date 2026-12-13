# Amulet of Satellite Followcast

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Tenta uma magia adicional a partir de um cristal em órbita quando o jogador conjura.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `SATELLITE_FOLLOWCAST_AMULET` → `apprenticecodex:satellite_followcast_amulet`. Encaixe declarado em `data/curios/tags/item/necklace.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

`SpellOnCastEvent` LOWEST em `ServerLevel` com jogador e `MagicData`. Ordena amuletos Curios por identificador e índice. Com ao menos uma magia, avança a busca circular antes das tentativas. Cada amuleto tem n = `clamp(1 + melhorias, 1, 4)` posições, com 3 ajustes de calibração e tag `SCROLLCASTER_GAUNTLET_SLOT_UPGRADES`. Permite `INSTANT`. O ajuste `SILVER_RING` também habilita `LONG` e `CONTINUOUS`.

Para cada posição, resolve o pergaminho com `TranscendenceHelper`, exige aprovação de `RemoteOwnerCastRules.checkImbue`, tipo suportado, fora de `spellDenylist` (vazia por padrão), sessão inativa e sem cooldown. Calcula `getLevelFor` para o jogador, confere aprendizado e `canBeCastedBy` com `CastSource.SWORD`. Falhas permitem buscar outro candidato. Encerra no primeiro sucesso dentre todos os amuletos.

## Efeitos e parâmetros

Índice inicial `floorMod(anterior + 1, n)`, anterior inicial −1. Para posição i, tempo t em ticks do portador e altura H, origem na posição do dono mais `(1,35 cos θ, 0,6H + 1,05 + 0,12 sen(πt/24 + 0,7i), 1,35 sen θ)` em blocos, `θ = 2πi/n + πt/60`. Direção da mira atual. Tamanho, alcance, dano e alvo final são da magia e do perfil remoto.

Reserva R = `max(0, custo original no evento)` quando a fonte principal cobra mana e não há isenção criativa, senão zero. `RESERVE_OWNER_MANA` expõe ao cast secundário o saldo inteiro descontando R com piso zero. Reserva não comprova o débito original. Sem consumo unitário de pergaminho neste callback. `RESOLVED_FOLLOWCAST` pede cooldown após sucesso, respeita configuração criativa e adiciona ao `LONG` a duração efetiva não negativa no nível já resolvido. `CONTINUOUS` exige uma sessão retornada, duração `clamp(tempo efetivo, 0, 100)` ticks. O gestor recebe essa mesma política de recarga.

## Autoria, estado e rede

`CUSTOM_DATA` da pilha guarda `SpellCalibration.Scrolls` e `apprenticecodex:satellite_followcast_next_search_index`. [O serviço remoto](../systems/remote-owner-cast.md) mantém o jogador como dono. Durante canalização a chave inclui UUID, identificador e índice Curios e posição da magia. Sem amuleto no slot ou com ID da magia divergente, a preparação falha. Caso contrário, atualiza posição e direção. `SyncSatelliteFollowcastAmuletStatePacket` comunica estado e prazo ao portador e a quem o acompanha.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [SatelliteFollowcastAmuletCastEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/satellitefollowcastamulet/SatelliteFollowcastAmuletCastEvent.java) — `onSpellCast(SpellOnCastEvent)` @0–154, `tryFollowcast(ServerLevel, ServerPlayer, MagicData, SlotResult, SatelliteFollowcastAmulet, int)` @0–269, `tryCastSelectedSpell(ServerLevel, ServerPlayer, MagicData, SlotResult, SpellData, int, int, int, SatelliteFollowcastAmuletCastEvent$ContinuousFollowcastKey)` @0–231, `tryStartContinuousFollowcast(ServerLevel, ServerPlayer, ItemStack, SpellData, Vec3, Vec3, String, int, SatelliteFollowcastAmuletCastEvent$ContinuousFollowcastKey)` @0–164, `prepareContinuousFollowcastTick(ServerPlayer, RemoteOwnerCastRunner$ContinuousCastSession, SatelliteFollowcastAmuletCastEvent$ContinuousFollowcastKey)` @0–112.
- [SatelliteFollowcastAmulet](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/satellitefollowcastamulet/SatelliteFollowcastAmulet.java) — `getSupportedCastTypes(ItemStack)` @0–28, `advanceAndGetSearchStartIndex(ItemStack, int)` @0–86, `getCrystalOffset(LivingEntity, int, int, float)` @0–107, `canFollowcastSpell(ItemStack, SpellData)` @0–46, `getEnabledSpellSlotCount(ItemStack)` @0–45.
- [SatelliteFollowcastAmuletServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/SatelliteFollowcastAmuletServerConfig.java) — `define(ModConfigSpec$Builder)` @0–40.
- [RemoteOwnerCastService](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/remoteownercast/RemoteOwnerCastService.java) — `cast(RemoteOwnerCastRequest)` @0–133, `startContinuous(RemoteOwnerCastRequest)` @0–148.
- [RemoteOwnerCooldownManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/remoteownercast/RemoteOwnerCooldownManager.java) — `addCooldown(ServerPlayer, SpellData, CastSource, RemoteOwnerCooldownPolicy)` @0–136, `resolveExtraCooldownTicks(ServerPlayer, SpellData, RemoteOwnerCooldownPolicy)` @0–63.

## Interoperabilidade e validação

O evento é observável e o serviço pertence ao Codex. Uma perk de órbita afetaria a origem e a colisão, uma de cadência deve preservar reserva e cooldown. Mastery deve distinguir o lançamento primário, o derivado e seus pulsos. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, simular dois amuletos, falha do primeiro candidato, saldo justo, mudança de posição durante canalização, remoção e teleporte.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
