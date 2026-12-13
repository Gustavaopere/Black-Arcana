# Spell Invocation Throwing Card

**`apprenticecodex:spell_invoke_card`** · item e projétil · ItemRegistry e EntityRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`item.apprenticecodex.spell_invoke_card`). Interpretação funcional em português — arremessa uma carta que tenta conjurar no contato aceito com entidade ou bloco.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

Na [Spellcaster Workbench](spellcaster-workbench.md), `buildDynamicRecipeGroups` usa N = `spellInvokeCardCraftCount` (16 por padrão, limitado a 1–64 por `SpellThrowableCardServerConfig`). Entram N papéis ou N cartas desta espécie, um catalisador (black_dye, ink_sac ou glow_ink_sac) e um Scroll com magia válida no índice 0. As tags estão em `data/apprenticecodex/tags/item/spell_throwable_card_papers.json` e `spell_invoke_card_crafting_materials.json`. O débito da receita dinâmica preserva o pergaminho, consome as bases e o catalisador e produz N cartas com a magia e nível copiados. O item suporta pilhas de 64. `createArcaneAnvilImbueResult` normaliza o `ISpellContainer` a uma posição permitida. `canRemoveWorkbenchSpell` veta remoção pela via da calibração.

`AbstractSpellThrowableCardItem.use` inicializa recipiente ausente e responde localmente. O servidor requer ServerPlayer, magia preenchida diferente de `none`, `MagicData` e sucesso de `canBeCastedBy(nível, SWORD, dados, jogador)`. A validação da inscrição por `RemoteOwnerCastRules.checkImbue` exige perfil para `CHARGED_TWIN_BLADE_STAFF_IMPACT`, tipo INSTANT, LONG ou CONTINUOUS e autorização de recast inicial se necessário.

Cria uma `SpellInvokeCardEntity` com o mesmo ID do item, cópia de uma carta, UUID do jogador e posição dos olhos menos 0,1 bloco em Y. Usa `shootFromRotation` com orientação atual, desvio angular vertical zero, velocidade nominal 1,6 e imprecisão 1. Caixa 0,25 × 0,25 bloco, MISC imune a fogo, `clientTrackingRange(96)`, atualização por tick com velocidade. O retorno de `addFreshEntity` não condiciona som, estatística ou consumo de uma carta (dispensado em `instabuild`). Não há débito de mana no lançamento.

### Destino e persistência


`SpellInvokeCardEntity.tick` consulta `ProjectileUtil.getHitResultOnMoveVector` com `canHitEntity` no servidor. Só despacha `onHit` para colisão não vetada por `EventHooks.onProjectileImpact`. Sem impacto aceito move pelo vetor atual e calcula a velocidade seguinte como `v × r + (0, −0,04, 0)`, com r = 0,8 em água e 0,99 fora dela. Em entidade usa o ponto de contato. Em bloco soma 0,03 bloco na normal da face. O vetor de lançamento da magia segue o movimento, sem travar o alvo atingido. O descarte emite oito partículas END_ROD.

`AbstractSpellThrowableCardEntity` sincroniza `DATA_CARD_STACK` e persiste `CardStack`, `OwnerUuid` e `InitialForward`. Descarta acima de 400 ticks. Para direção própria usa movimento finito de norma quadrática >10⁻⁶, depois direção inicial e rotação. A normalização final usa +Z se inválida. `castAndDiscard` resolve o dono pelo vínculo ou UUID no ServerLevel. Sem ServerPlayer descarta. Com carta válida chama `ChargedTwinBladeStaffSpellCastManager.tryCastAtImpact` com nível ≥1, fonte `SWORD` e slot `spell_throwable_card`. Envia `SyncManaPacket` e descarta mesmo se a tentativa falhar, sem devolver a carta.

### Custo e atribuição

O [contrato de conjuração remota](../systems/remote-owner-cast.md) detalha mana do dono, perfil, geometria, recast, vetos do servidor e aprovação da execução. Para CONTINUOUS o gerenciador requer sessão bem-sucedida, mantém posição e direção e registra prazo +100 ticks com política `WEAPON_IMBUE`. Para INSTANT ou LONG exige sucesso antes de solicitar recarga. A política `WEAPON_IMBUE_WITH_LONG_CAST_EXTENSION` pula a recarga própria para recast positivo. No evento `SpellCooldownAddedEvent.Pre` correspondente, usa `int(B × (2 − softCapFormula(COOLDOWN_REDUCTION)) × SWORDS_CD_MULTIPLIER)` mais, para LONG, `max(0, getEffectiveCastTime(nível gravado, dono))`. B parte da recarga não negativa da magia e admite o menor desconto resultante positivo aplicável de Craftsman's Delight e botas Magi Agent. O caminho respeita a opção de recarga criativa. Não há dano de contato próprio ou área fixa. Dano, custo por execução e efeitos aceitos dependem da magia remota.

Invocação de criatura e dano autônomo da carta são N/A. A entidade intermediária transporta a solicitação.

## Interoperabilidade

O evento NeoForge de impacto pode vetar a colisão. `onHitBlock` determina a posição deslocada. Uma perk de alcance ou tempo exigiria validar o perfil remoto. Creditar ao dono no máximo uma ativação aceita por projétil e sessão, excluindo lançamento, partículas e pulsos repetidos. Black Arcana define a política de Mastery, RPG Skill Tree controla a progressão e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [AbstractSpellThrowableCardItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/spellthrowablecard/AbstractSpellThrowableCardItem.java) · `use(Level, Player, InteractionHand)` · 63 → `validateThrowStart`, 140 → `shootFromRotation`, 146 → `addFreshEntity`, 187 → `shrink`.
- [AbstractSpellThrowableCardEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/entity/spellthrowablecard/AbstractSpellThrowableCardEntity.java) · `castAndDiscard(Vec3, Vec3)` · 50 → `discard`, 103 → `tryCastAtImpact`, 125 → `sendToPlayer`, 129 → `discard`.
- [SpellInvokeCardEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/entity/spellthrowablecard/SpellInvokeCardEntity.java) · `tick()` · 29 → `getHitResultOnMoveVector`, 45 → `onProjectileImpact`, 53 → `onHit`, 107 → `setDeltaMovement`.
- [SpellInvokeCardEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/entity/spellthrowablecard/SpellInvokeCardEntity.java) · `onHitBlock(BlockHitResult)` · 40 → `castAndDiscard`.

Cenários em `ApprenticeCodexSpellThrowableCardGameTests`. Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Testar veto do impacto, colisão submersa, contato com bloco e troca de dimensão do dono. Conferir falta de mana durante o voo, recast e cancelamento da sessão.
