# Emblem of Undying

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Impede uma morte elegível e disponibiliza uma magia durante a recuperação.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `UNDYING_EMBLEM` → `apprenticecodex:undying_emblem`. Encaixe declarado em `data/curios/tags/item/charm.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

`LivingDeathEvent` HIGHEST de `ServerPlayer` equipado, sem recuperação ativa. Rejeita `BYPASSES_INVULNERABILITY` salvo `FELL_OUT_OF_WORLD`. Pede primeiro a recarga de 24 000 ticks, depois cancela a morte. Não há exigência de mana, consumo do emblema ou teleporte nesse caminho. Alcance, área e projétil são N/A para salvamento pessoal.

## Efeitos e parâmetros

Atribui 1 ponto de vida, remove efeitos curáveis por `PROTECTED_BY_TOTEM`, pede Regeneração II por 900 ticks, Resistência ao Fogo I por 800 e Absorção II por 100. Envia evento de entidade 35. O resultado pode variar conforme a aceitação dos efeitos e danos subsequentes.

Enquanto equipado e em recarga, `SpellSelectionEvent` LOWEST acrescenta [Idol Reconstruction](../holy/idol-reconstruction.md) nível 1 na opção `apprenticecodex_undying_emblem`, índice 0. Cada `onCast` válido abate `10 × max(0, multiplicador − 1)` ticks extras, normalmente 90 por pulso, multiplicador 10 [1,100]. A magia conserva seus custos e condições. Ao chegar a zero ou desequipar o último exemplar, tenta cancelar a reconstrução ativa.

## Autoria, estado e rede

A recarga é do jogador, via capacidade `UNDYING_EMBLEM_STATE`. NBT `remainingCooldownTicks` com piso 0, decremento de um em `PlayerTickEvent.Post` mesmo desequipado. `SyncUndyingEmblemStatePacket` transporta saldo e tempo do mundo no início, a cada 20 ticks do jogador durante a recuperação, nos avanços extras e no fim. Login, respawn e mudança de dimensão ressincronizam. O fim da sessão cliente limpa a referência.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [UndyingEmblemEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/undyingemblem/UndyingEmblemEvents.java) — `onLivingDeath(LivingDeathEvent)` @0–127, `isEligibleDamage(LivingDeathEvent)` @0–30, `onSpellSelection(SpellSelectionManager$SpellSelectionEvent)` @0–44, `onCurioChanged(CurioChangeEvent)` @0–70.
- [UndyingEmblemRuntime](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/undyingemblem/UndyingEmblemRuntime.java) — `startCooldown(ServerPlayer)` @0–8, `tickCooldown(ServerPlayer)` @0–38, `setRemainingCooldownTicks(ServerPlayer, int, boolean)` @0–77, `advanceCooldown(ServerPlayer, int)` @0–23, `cancelReconstructionCast(ServerPlayer)` @0–43.
- [UndyingEmblemState](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/capability/codexspelldata/spellstates/UndyingEmblemState.java) — `load(CompoundTag)` @0–10, `save()` @0–19.
- [IdolReconstruction](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/idolreconstruction/IdolReconstruction.java) — `onCast(Level, int, LivingEntity, CastSource, MagicData)` @0–67.
- [UndyingEmblemServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/UndyingEmblemServerConfig.java) — `define(ModConfigSpec$Builder)` @0–37.

## Interoperabilidade e validação

Morte e seleção de magia são eventos reais. Uma perk de recarga deve respeitar o abatimento paralelo e as transições da seleção. Contar Mastery pela reversão de morte elegível, separada dos pulsos. Não assumir sobrevivência persistente no vazio. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, testar dano letal seguido, vazio, remoção durante o cast, várias cópias e troca de dimensão.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
