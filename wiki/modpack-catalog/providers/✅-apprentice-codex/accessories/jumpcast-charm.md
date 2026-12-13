# Charm of Jumpcast

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Usa uma nova pressão de salto no ar para solicitar uma magia instantânea.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `JUMPCAST_CHARM` → `apprenticecodex:jumpcast_charm`. Encaixe declarado em `data/curios/tags/item/feet.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

Em `ClientTickEvent.Pre`, sem interface aberta, com jogador, mundo e amuleto, a transição para salto pressionado envia `client_jumpcast_charm_cast` vazio. Pressionar em contexto bloqueado exige soltar primeiro. O servidor revalida espectador, morte, chão, instabuild, permissão de voo ou voo ativo, escalada, passageiro, água, bolha, fluido de água na posição ou nado. Qualquer desses estados bloqueia.

Seleciona o primeiro amuleto Curios. Só aceita a magia válida INSTANT no índice 0. LONG informa o motivo na barra de ação. Exige `MagicData` disponível, livre, e sucesso de `canBeCastedBy` em SWORD.

## Efeitos e parâmetros

Calcula nível com `getLevelFor(nível inscrito, jogador)`, tenta `attemptInitiateCast` no slot `jumpcast_charm_identificador_índice` com flag verdadeira. Se aceita, chama imediatamente `castSpell` e `onServerCastComplete` sem cancelamento. Não há impulso separado. Mana, geometria, alvo e dano seguem a magia. Durante o contexto que coincide em ID e fonte, `SpellCooldownAddedEvent.Pre` LOWEST define `trunc(B × (2 − f(x)) × SWORDS_CD_MULTIPLIER)` ticks. Em `WeaponImbueCooldownHelper`, B é o menor candidato positivo entre base da magia em ticks, desconto aplicável de [Craftsman's Delight](craftsmans-delight.md) e botas Magi Agent. Com base zero, B = 0. Para x = `COOLDOWN_REDUCTION`, f(x) = x até 1,5 e `2 − 0,25/(x − 1)` acima (Iron's `Utils.softCapFormula` @0–25).

## Autoria, estado e rede

O jogador do pacote é o conjurador. O stack guarda `ISpellContainer.create(1, false, false)`, normalizado para preservar apenas o primeiro feitiço permitido. `ACTIVE_JUMPCASTS` guarda ID, fonte e cópia do stack por UUID apenas na chamada, com limpeza inclusive em exceção. A recarga permanece em Iron's.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [JumpcastCharm](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/jumpcastcharm/JumpcastCharm.java) — `canImbueSpell(SpellData)` @0–27, `normalizeImbuedSpellContainer(ItemStack)` @0–99.
- [JumpcastCharmClientInputEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/client/JumpcastCharmClientInputEvent.java) — `handleClientTick(Minecraft)` @0–100.
- [ClientJumpcastCharmCastPacket](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/network/packet/ClientJumpcastCharmCastPacket.java) — `handle(ClientJumpcastCharmCastPacket, IPayloadContext)` @0–13.
- [ManaThrusterContext](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manathruster/ManaThrusterContext.java) — `isDisabled(Player)` @0–59.
- [JumpcastCharmCastManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/jumpcastcharm/JumpcastCharmCastManager.java) — `tryCast(ServerPlayer)` @0–422, `isMovementContextBlocked(Player)` @0–53, `onSpellCooldownAdded(SpellCooldownAddedEvent$Pre)` @0–76.

## Interoperabilidade e validação

O evento de recarga é real. Uma perk de recarga local exigiria preservar o vínculo ao contexto transitório. Mastery deduplica pelo disparo aceito por jogador e magia, excluindo tecla, pacote e mensagem. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, pressionar desde o solo, soltar e repetir no ar, entrar na água entre envio e recepção e confrontar a recarga com a fonte SWORD.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
