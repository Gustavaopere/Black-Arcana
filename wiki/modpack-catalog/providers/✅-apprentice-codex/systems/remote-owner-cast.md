# Remote Owner Cast · autoria e origem remota

**Sistema compartilhado · chave documental** · `apprenticecodex:remote_owner_cast`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** A magia pode partir de um ponto remoto mantendo o jogador como titular dos recursos. A fonte, o executor geométrico e o proprietário precisam ser identificados separadamente.

## Ativação e consumidores

O [Satellite Followcast Amulet](../accessories/satellite-followcast-amulet.md) e o [Charged Twin Blade Staff](../spellcasting/charged-twin-blade-staff.md) fornecem as origens `satellite_followcast` e `charged_twin_blade_staff_impact`. `RemoteOwnerCastRules.checkImbue` valida a associação. `checkExecution` revalida o `SpellData` no servidor, aplica a negativa de configuração, exige perfil, origem autorizada, tipo instantâneo, longo ou contínuo e a opção de geometria remota quando pertinente. Recast requer autorização inicial e ausência de recast ativo para a magia. `RemoteOwnerCastService.cast` distingue negativa, tipo sem tratamento, falha e sucesso.

`RemoteOwnerCastProfileManager` ordena recursos por chave textual e escreve perfis por ID de magia. No recurso original há 137 entradas. 78 usam `remote_player_geometry` sem filtro explícito de origem e 23 usam `remote_anchor_owner_magic`. Das 36 limitadas ao impacto do cajado, 22 usam `player_self` e olhar do jogador, 13 geometria remota com recast inicial e uma geometria remota sem essa opção. As entradas incluem magias de terceiros. A contagem não aumenta as 94 magias do Codex.

## Parâmetros e custos

`tryOwnerMagicCast` confere disponibilidade, `checkPreCastConditions` e `onServerPreCast` antes do débito. No bytecode, `tryConsumeSpellMana` @471 antecede o tick adicional da rota longa @667 e `onCast` @690, seguido da conclusão. `SpellManaAccessHelper` usa `max(0,getManaCost(nível))`. `PlayerManaAccess` distingue `NORMAL`, `RESERVE_OWNER_MANA` (disponível `max(0,floor(mana) − reserva)`, reserva não negativa) e `NO_CONSUME`. A política vem do chamador.

Em `tryStartContinuousCast` há custo inicial @509, mesmo antes do primeiro pulso. O tempo inicial é o override ou `getEffectiveCastTime`, limitado inferiormente a zero. `tickContinuousCast` atualiza a duração e encerra se esgotada. Se `(restante + 1) % 10 == 0`, tenta pagar novamente @75 antes de `onCast`. Falta de mana cancela. Um pulso com menos de dez ticks restantes encerra a sessão. `onServerCastTick` é outro callback e não identifica por si um novo débito.

`RemoteOwnerCooldownManager.onSpellCooldownAdded` associa `SpellCooldownAddedEvent.Pre` a UUID, ID da magia e fonte pendentes. A extensão só se aplica quando a política indica e o cast é longo. Soma `max(0,getEffectiveCastTime(nível,owner))`. `FOLLOWCAST` resolve o nível com `getLevelFor`, `RESOLVED_FOLLOWCAST` recebe o nível corrigido. A recarga final depende da magia e da política do chamador.

## Autoria e ciclo de vida

O contexto temporário altera origem e direção na rota de geometria remota. A âncora pode executar a magia com atributos sincronizados do dono. O próprio feitiço ainda resolve range, área, tipo de dano, projétil e filtros de vítima. A sessão contínua contém UUID, cópia da stack, nível, origem, slot, magia e âncora. `finishContinuousCast` distingue cancelamento e conclusão. `cancelContinuousCastWithoutOwner` trata perda do titular. O ramo de invocação pode reter uma âncora ainda em uso.

## Contrato de integração

Conferir a requisição, o resultado e a sessão no servidor. Deduplicar por dono, sessão e pulso antes de premiar Mastery. Não inferir dano pelo êxito do cast ou cobrar novamente a reserva. O evento de recarga tem escopo específico. Não concede um contrato de escrita de mana, posição ou alvo. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[RemoteOwnerCastRules](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/remoteownercast/RemoteOwnerCastRules.java) · `da5cd7bd8364661e` · [RemoteOwnerCastProfileManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/remoteownercast/RemoteOwnerCastProfileManager.java) · `fdaa1d27e2187c64` · [RemoteOwnerCastService](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/remoteownercast/RemoteOwnerCastService.java) · `38a6cda0e3dacb5b` · [RemoteOwnerCastRunner](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/remoteownercast/RemoteOwnerCastRunner.java) · `3fcdbd7e6e675450` · [RemoteOwnerCooldownManager](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/remoteownercast/RemoteOwnerCooldownManager.java) · `f9d1457dc2468a3d` · [SpellManaAccessHelper](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellManaAccessHelper.java) · `96e595cfce237769`

- `data/apprenticecodex/remote_owner_cast_spell_profiles/profiles.json` · SHA-256 `bcb8007c0738e25cd0f954dab785f12564f4707a1a2efc35dca12b3d132d702b`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.remoteownercast.RemoteOwnerCastRules`

**NÃO VERIFICADO em jogo.** Testar a mesma magia nas duas origens, recast ativo, perfil substituído, cancelamento antes e depois do débito, reserva, perda do jogador e invocação que mantém a âncora.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
