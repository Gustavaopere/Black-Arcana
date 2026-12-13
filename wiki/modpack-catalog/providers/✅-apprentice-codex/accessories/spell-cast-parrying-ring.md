# Ring of Spell Cast Parrying

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Apara impactos frontais durante o começo de conjurações e cargas específicas.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `SPELL_CAST_PARRYING_RING` → `apprenticecodex:spell_cast_parrying_ring`. Encaixe declarado em `data/curios/tags/item/ring.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

`LivingIncomingDamageEvent` HIGHEST, servidor, evento ainda ativo e anel equipado pelo defensor. Rejeita `BYPASSES_SHIELD`. Projeta a direção da mira no plano horizontal e usa yaw se inválida. A origem preferida é o centro da entidade direta externa, seguido pelo atacante externo, posição da fonte ou movimento invertido da entidade direta. Mede a direção a partir do centro do defensor. Requer vetor horizontal com comprimento² > 0,000001 e produto escalar normalizado ≥ 0 com a frente. A lateral exata é aceita.

## Efeitos e parâmetros

Janela W = 10 ticks [0, 2147483647] em `spellCastParryingRingParryWindowTicks`. Basta uma condição.

- `MagicData.isCasting` com `LONG` ou cast gerido por Chargecast Catalystbook e `0 ≤ duração − restante ≤ W`. Ignora nesta via o cast gerido pelo Elemental Bow.
- Focus Staffbow pendente com magia válida `LONG` ou `INSTANT` e `max(0, gameTime − início) ≤ W`.
- Com Malum, uso ativo de `AbstractStaffItem`, atributo `CHARGE_DURATION` positivo e `getTicksUsingItem` entre 0 e W inclusive.

A defesa cancela o evento, descarta o projétil direto se ainda existir e pede a parede visual de absorção. Não devolve o disparo. Alcance radial, dano criado, débito de mana, nível e cooldown próprios são N/A. O custo da ação original fica no consumidor respectivo.

## Autoria, estado e rede

Defensor é o portador. A janela é derivada do estado de conjuração ou uso em curso, sem contador persistente do anel. O servidor controla cancelamento e remoção. Feedback local não é prova de impacto.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [SpellCastParryingRingDefenseEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/spellcastparryingring/SpellCastParryingRingDefenseEvent.java) — `onLivingAttack(LivingIncomingDamageEvent)` @0–62, `discardDirectProjectile(Entity)` @0–23.
- [SpellCastParryingRingDefenseLogic](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/spellcastparryingring/SpellCastParryingRingDefenseLogic.java) — `canParry(LivingEntity, DamageSource)` @0–55, `isWithinTimedCastWindow(LivingEntity, int)` @0–110, `isWithinFocusStaffbowPendingWindow(LivingEntity, int)` @0–105, `isFromFront(LivingEntity, DamageSource)` @0–46, `resolveIncomingOrigin(LivingEntity, DamageSource)` @0–103.
- [MalumStaffChargeBridgeImpl](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/malum/MalumStaffChargeBridgeImpl.java) — `isWithinStaffChargeWindow(LivingEntity, int)` @0–64.
- [SpellCastParryingRingServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/SpellCastParryingRingServerConfig.java) — `define(ModConfigSpec$Builder)` @0–37.

## Interoperabilidade e validação

O evento de dano é real. Mudar o ângulo ou a duração afetaria três consumidores. Correlacionar Mastery ao evento efetivamente bloqueado e à ação do defensor, sem conceder crédito duplo pelo descarte. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, testar W e W+1, lateral, altura sem direção horizontal, fonte sem entidade, carga de Malum e bypass.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
