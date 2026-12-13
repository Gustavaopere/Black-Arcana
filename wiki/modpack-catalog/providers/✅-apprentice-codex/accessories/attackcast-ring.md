# Ring of Weapon Attackcast

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Tenta disparar magias instantâneas de anéis equipados quando o portador ataca.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `ATTACKCAST_RING` → `apprenticecodex:attackcast_ring`. Encaixe declarado em `data/curios/tags/item/ring.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

Um ataque pode gerar `client_swing_magic_attack`, sem exigir acerto confirmado. O cliente filtra tela aberta, espectador e uma segunda solicitação da mesma mão no tick. Na mão principal, `FullautoRapidcastSpellrifle`, `MultipurposeStaffrifle` e `AbstractSpellGunItem` têm rotas dedicadas. O pacote traz mão, dispensa de carga, atraso para avaliar erro e 0–64 alvos de bloco. O servidor exige remetente jogador não espectador. Exige `getAttackStrengthScale(0.5) > 0.9` salvo dispensa. A prévia vanilla já mede carga antes de dispensar a segunda leitura. Better Combat pode dispensá-la. Epic Fight possui caminho próprio em `EpicFightSwingMagicCompat` com dispensa e sincronização de alvos.

Com Crystal Bladed Staff, o pacote vai ao tratamento de erro em `CrystalBladedStaffAttackContextManager` (atraso pedido usual de 1 tick, 2 na prévia vanilla). Na rota normal, sem `MagicData` ou com conjuração em curso, a tentativa falha. O sucesso da arma `SwingTriggeredMagicItem` na mão tem precedência.

## Efeitos e parâmetros

Os anéis são ordenados por identificador Curios e índice. Para cada um, `BlockTargetingHelper` recebe o alvo correspondente ou nulo, limpo ao sair inclusive em erro. O índice mágico 0 deve estar ativo, diferente de vazio e de `none`, com tipo INSTANT. Revalida ocupação e recarga por magia a cada tentativa. O nível passa por `getLevelFor(nível inscrito, jogador)`.

Com `SwingcastStaffCastContext`, pede `attemptInitiateCast` com o anel, fonte SWORD, flag verdadeira e slot `identificador_índice`. Apenas sucesso leva a `castSpell` seguido de `onServerCastComplete` sem cancelamento, imediatamente, antes do próximo anel. O retorno agrega qualquer sucesso. Nenhuma recarga, custo ou multiplicador próprio do anel. Mana, recarga, alcance, filtros e dano dependem da magia escolhida e da fonte Iron's. Alvo recebido e conclusão da conjuração não garantem impacto.

## Autoria, estado e rede

O jogador é conjurador. O stack mantém `ISpellContainer.create(1, false, false)`, normalizado para preservar só a primeira magia válida e seu nível. A conjuração e as recargas ficam em Iron's. O contexto transitório por UUID e a supressão de animações da magia correspondente não geram um segundo lançamento.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [AttackcastRing](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/attackcastring/AttackcastRing.java) — `canImbueSpell(SpellData)` @0–27, `tryTriggerImbuedSpell(ServerPlayer, ItemStack, String)` @0–227.
- [AttackcastRingAttackTrigger](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/attackcastring/AttackcastRingAttackTrigger.java) — `tryTriggerAttack(ServerPlayer, InteractionHand, boolean, List)` @0–95, `tryTriggerEquippedRings(ServerPlayer, List)` @0–163.
- [ClientSwingMagicAttackPacket](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/network/packet/ClientSwingMagicAttackPacket.java) — `decode(FriendlyByteBuf)` @0–115, `handle(ClientSwingMagicAttackPacket, IPayloadContext)` @0–14.
- [ClientSwingMagicAttackTrigger](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/client/ClientSwingMagicAttackTrigger.java) — `canSend(Minecraft, LocalPlayer, InteractionHand, boolean, boolean)` @0–131.

## Interoperabilidade e validação

A API Iron's faz a admissão. A ordem em `tryTriggerEquippedRings` é observável. Uma perk que elevasse o nível precisaria preservar os testes entre anéis. Mastery deduplica por jogador, ataque, slot e magia efetivamente lançada, sem somar pacote, tentativa da arma e callbacks de conclusão. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, exercitar recarga compartilhada, dois alvos distintos, ataque no ar, recusa de mana e os caminhos das integrações.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
