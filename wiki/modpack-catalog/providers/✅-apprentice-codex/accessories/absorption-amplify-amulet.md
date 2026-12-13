# Amulet of Absorption Amplify

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Converte potência mágica e sagrada em um alvo de absorção regenerável do próprio portador.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `ABSORPTION_AMPLIFY_AMULET` → `apprenticecodex:absorption_amplify_amulet`. Encaixe declarado em `data/curios/tags/item/necklace.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

Ao equipar, o servidor inicializa a referência de absorção, ajusta o teto e agenda o primeiro ponto. Só o primeiro amuleto de Curios (identificador e índice) processa a recuperação por tick. Precisa de `ServerPlayer` e estado de magia acessível. Nível, mira, área e consumo de mana são N/A para esta regeneração pessoal.

## Efeitos e parâmetros

- Em `AbsorptionAmplifyAmuletServerConfig`, `baseAbsorptionTarget` vale 8 [0, 1000] e `recoveryDelayTicks` vale 100 [0, 72000]. Alvo em pontos = base × `SPELL_POWER` × `HOLY.getPowerFor(portador)`, em float. Uma diferença absoluta ≥ 0,0001 recalcula o modificador transitório aditivo `apprenticecodex:absorption_amplify_amulet_cap` de `MAX_ABSORPTION`. Valores não positivos removem a contribuição. Alvo de recuperação e teto total são grandezas distintas.
- Passado o atraso inicial ou desde uma perda observada, se os dois prazos venceram e a absorção está abaixo do alvo, solicita `min(alvo, atual + 1)` e agenda mais 10 ticks. O laço não corta diretamente o excedente.
- Em `LivingIncomingDamageEvent` com prioridade HIGHEST, valor positivo, vida, absorção positiva e amuleto equipado, chama `MagicData.markPoisoned()` se conjura com tempo restante positivo e a magia pode ser interrompida, exceto dano em `LONG_CAST_IGNORE`. É uma sinalização para Iron's, sem cancelar o dano.
- Em `LivingDamageEvent.Post`, a queda desde a última amostra com estado inicializado reinicia o atraso, marca o próximo `LivingKnockBackEvent` para cancelamento em até 10 ticks e dobra `invulnerableTime` positivo. Só o efeito de parede de `ForceFieldDefenseEvent.spawnAbsorbWallEffect` tem intervalo de 20 ticks.

## Autoria, estado e rede

A capability `ABSORPTION_AMPLIFY_AMULET_STATE` salva inicialização, alvo, última amostra e três prazos absolutos em `AbsorptionAmplifyAmuletState`. O saneamento limita o futuro ao atraso, 10 e 20 ticks respectivamente, usando o relógio do nível. Atributo e absorção seguem a entidade. Desequipar ou morrer zera toda a absorção, remove o teto próprio e reinicia o estado. O evento de morte não testa equipamento. `CapabilityEvents` também trata o clone após morte.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [AbsorptionAmplifyAmulet](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/absorptionamplifyamulet/AbsorptionAmplifyAmulet.java) — `isPrimaryEquippedCurio(SlotContext)` @0–45.
- [AbsorptionAmplifyAmuletLogic](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/absorptionamplifyamulet/AbsorptionAmplifyAmuletLogic.java) — `getTargetAbsorption(LivingEntity)` @0–35, `onIncomingAttack(ServerPlayer, DamageSource, float)` @0–61, `lambda$onPostDamage$2(ServerPlayer, DamageSource, AbsorptionAmplifyAmuletState)` @0–102, `lambda$onCurioTick$1(ServerPlayer, AbsorptionAmplifyAmuletState)` @0–128.
- [AbsorptionAmplifyAmuletEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/absorptionamplifyamulet/AbsorptionAmplifyAmuletEvents.java) — `onLivingAttack(LivingIncomingDamageEvent)` @0–43, `onLivingDamage(LivingDamageEvent$Post)` @0–39.
- [AbsorptionAmplifyAmuletServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/AbsorptionAmplifyAmuletServerConfig.java) — `define(ModConfigSpec$Builder)` @0–52.
- [KnockbackControlEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/event/KnockbackControlEvent.java) — `onKnockback(LivingKnockBackEvent)` @0–65.

## Interoperabilidade e validação

Os eventos de dano são públicos. Uma perk hipotética de recuperação atingiria `scheduleRecovery` e o saneamento, com risco de tempos divergentes. Para Mastery, correlacionar o impacto com a perda real uma vez por portador, descartando parede, ticks e atualização de atributo. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, comparar dois amuletos, absorção externa, dano sem perda, troca de dimensão e remoção durante a espera.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
