# Talisman of Mana Shield

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Intercepta dano gasto a gasto com a mana do portador e reage separadamente a neutralizações.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `MANA_SHIELD_CHARM` → `apprenticecodex:mana_shield_charm`. Encaixe declarado em `data/curios/tags/item/charm.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

Em `LivingIncomingDamageEvent`, servidor, `HIGHEST` e depois `HIGH` reavaliam imunidade do amuleto, Mirage Avoidance, Mantle Blink, Quick Blink e Mantle Elemental Dash, nessa ordem. Em HIGH, Mana Maneuver Gear primeiro trata queda. Restando dano positivo sem cancelamento, requer jogador vivo, sem invulnerabilidade de habilidade, primeira cópia em Curios, `MagicData`, estado disponível e ausência de bloqueio por recuperação ou `INERT_MANA_SHIELD`.

Com `invulnerableTimeTicks` T = 20 [0, 72000], T > 0 e `invulnerableTime > T / 2` (divisão inteira), cancela sem débito exceto `BYPASSES_COOLDOWN`. Absorção integral cancela o evento, mantém ao menos T ticks de invulnerabilidade e ajusta a janela do evento. Na absorção parcial só escreve o restante no evento, ainda sujeito às defesas posteriores. A parede visual não mede o dano aplicado.

## Efeitos e parâmetros

Valores configuráveis de mana em [0, 10000]. Com `manaPerDamage` P = 25, cada etapa retira até um ponto de dano e custa P inclusive na fração. Se 0 < saldo < P, há uma última etapa por todo o saldo por golpe. Com P ≤ 0 a barreira anula tudo gratuitamente. O saldo calculado só é escrito no caminho normal se o gasto exceder 0,0001.

- `SHELL` positivo precede `SYNCHRONIZATION`. A ativação subtrai 50 com piso zero. Se faltou mana ou se o saldo original era zero com P positivo, passa o dano D integral. `BYPASSES_ARMOR` segue a barreira comum após ativação. Nos demais casos, calcula R com `CombatRules` usando, para armadura e tenacidade, o maior entre o atributo e a soma `ADD_VALUE` das peças. Considera proteção de encantamentos salvo bypass de efeitos ou encantamentos. Aplica a barreira a R, devolve `D × clamp(restante / R, 0, 1)` ou zero se R ≤ 0. Para D − R > 0,0001 pede em cada peça danificável `ceil(D / 4 × fator)`, fator 1 [0,1000].
- `SYNCHRONIZATION` cobra `max(0, P + 15 − desconto)` por etapa. Desconto 30 ao cair no vazio ou se ignora armadura sem ignorar invulnerabilidade, zero nos outros casos.
- Antes da resolução usual, `AntiManaArrowEntity` direta com `NEUTRALIZATION` e saldo ≥ 50 debita 50, cancela e dá a janela integral. Sem essa resistência solicita inércia por 600 ticks e ainda resolve o impacto atual. Separadamente, `CounterSpellEvent` HIGHEST contra portador vivo, equipado, sem bloqueio nem inércia, com Neutralization e mana ≥ 100, debita 100 e cancela.

## Autoria, estado e rede

A defesa é pessoal. Alcance, projétil emitido e nível de cast próprios são N/A. `MagicData.setMana` pede saldo ≥ 0. O esgotamento com gasto acima da tolerância ativa `cooldownActive` se o limiar configurado for positivo. Fica em NBT da capacidade do jogador, zera na morte, ao recuperar ao menos 100 de mana por padrão ou com limiar desativado. O primeiro amuleto verifica recuperação por tick e o processamento de eventos também a atualiza. Sincronização de configuração e feedback visual não autorizam a defesa.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [ManaShieldCharmEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manashieldcharm/ManaShieldCharmEvents.java) — `onIncomingImmunity(LivingIncomingDamageEvent)` @0–36, `onLivingAttack(LivingIncomingDamageEvent)` @0–66, `onCounterSpell(CounterSpellEvent)` @0–32.
- [ManaDefenseImmunityResolver](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manashieldcharm/ManaDefenseImmunityResolver.java) — `cancelIfImmune(LivingIncomingDamageEvent, ServerPlayer)` @0–41.
- [ManaShieldCharmLogic](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manashieldcharm/ManaShieldCharmLogic.java) — `onLivingAttack(LivingIncomingDamageEvent, ServerPlayer)` @0–480, `shouldIgnoreDuringVanillaStyleIFrame(ServerPlayer, LivingIncomingDamageEvent)` @0–38, `resolveDamage(float, float, ServerPlayer, DamageSource, ManaShieldCharmLogic$EnchantmentMode)` @0–67, `resolveShellDamage(float, float, ServerPlayer, DamageSource)` @0–213, `synchronizationManaCostPerDamage(DamageSource)` @0–59, `negateDamageWithMana(float, ManaShieldCharmLogic$HitManaBudget, float)` @0–147, `applyManaResult(ServerPlayer, MagicData, float)` @0–64, `onCounterSpell(CounterSpellEvent, ServerPlayer)` @0–125.
- [ManaShieldCharmState](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/capability/codexspelldata/spellstates/ManaShieldCharmState.java) — `save()` @0–19, `load(CompoundTag)` @0–10.
- [ManaShieldCharmServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ManaShieldCharmServerConfig.java) — `define(ModConfigSpec$Builder)` @0–203.

## Interoperabilidade e validação

Os eventos de dano e contramágica são pontos reais. Preço por etapa, franquia e tempo são candidatos de perk com efeitos sobre armadura e interrupções. Para Mastery, atribuir cada defesa ao jogador e ao impacto original, sem empilhar janela, partículas e cancelamento. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, testar 0, 1 e 25 de mana, frações de dano, Shell sem saldo, múltiplas fontes, queda, morte e recarga.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
