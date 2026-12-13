# Multicast Echo Staff

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:multicast_echo_staff` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.multicast_echo_staff`. **Interpretação funcional** — Repete a magia seguinte sob Echo Spell e concentra sua recarga no encerramento da sequência.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

O contêiner inicial de uma posição oferece [Echo Cast](../eldritch/echo-cast.md) I se habilitado. O próprio Echo Cast fica excluído das repetições. `MulticastEchoStaffCastHelper.onServerPreCast` captura amplificador A de ECHO_SPELL e item de conjuração no jogador do servidor. Aceita INSTANT ou LONG, recast < 1 e fora de IMulticastUnsupportedSpell. `onCastSpellStart` exige triggerCooldown, sequência ativa de magia, nível, fonte e item compatíveis, efeito ou contexto anterior válido e pré-condições reavaliadas com dados temporários limpos. `SpellCooldownAddedEvent.Pre` cancela a recarga durante a sequência normal correspondente.

Ao completar sem cancelamento e com contexto correspondente, remove ECHO_SPELL e agenda `min(A+1, maxMulticastCount)` tentativas (teto 10, ajustável 1–20). Cada `PlayerTickEvent.Post` considera o prazo em gameTime, primeira e próximas após `multicastDelayTicks`, padrão 2 (1–20). Basta outro exemplar do tipo em qualquer mão. Perder o item ou não ter mana de `getManaCost(nível)` quando exigida pela fonte e pelo modo criativo encerra antecipadamente. Cada tentativa gasta uma repetição inclusive se falhar `checkPreCastConditions` ou houver veto de `SpellPreCastEvent`. Se passar, arma invocada usa `castInstantWeapon` e as outras repetem `onServerPreCast` e `castSpell` sem disparar a recarga individual. Em Iron's Spells 3.16.4, `AbstractSpell.attemptInitiateCast` (BCI 39–164) submete a solicitação no servidor a `canBeCastedBy`, condições da magia e `SpellPreCastEvent`. O êxito inicia a conjuração. Em `castSpell` (55–225), `SpellOnCastEvent` fornece custo e nível. Com fonte que consome mana, fora de recast e respeitada a opção de criativo, o saldo vira `max(0, saldo − custo)` antes de `onCast`. A recarga depende da flag de execução, recast e opção de criativo. Alvo, dano, área e duração finais pertencem à magia executada.

## Efeitos, custos e parâmetros

Tier (3, −3), encantabilidade 22. ADD_MULTIPLIED_BASE em SPELL_POWER +0,05, ELDRITCH_SPELL_POWER +0,15 e CAST_TIME_REDUCTION +0,20. Recarga final em ticks, respeitada a política de criativo, com B efetiva, T tempo efetivo de cast e teto K = 12000 (1–72000). Se B > K mantém B. Senão `min(K, ceil((A+2) × 1,2 × B + (A+1) × 1,0 × T))`. Ambos os multiplicadores aceitam 0–100. Usa A mesmo se abortar cedo.

### Perfis de repetição

- `data/apprenticecodex/multicast_echo_staff_attack_profiles/profiles.json` tem 36 entradas. `adjustCombatDamage` e `onSpellDamage` (este ignora ApprenticeSpellDamageSource) multiplicam valor por fator do perfil e fator do servidor, ambos truncados inferiormente a zero. Padrões 0,5 × 1 (servidor 0–100). Para origem rastreada, zera invulnerabilidade antes do dano quando ignore_iframe e prevê 1 tick depois do acerto. Na via do evento, Post confere fonte e UUID. Padrão com rastreio direto e de projétil por 100 ticks. Nove perfis desligam projétil, outros dois usam 200 ou 300 ticks.
- `data/apprenticecodex/multicast_echo_staff_mob_effect_profiles/profiles.json` tem 21 entradas. Captura MobEffectEvent.Added com efeito anterior no alvo vivo, não instantâneo, categoria habilitada. Depois tenta reaplicar preservando fonte e apresentação, sem recapturar. À duração atual soma `floor(duração tentada × taxa) + fixo`. Ao amplificador, `floor((amplificador tentado + 1) × taxa) + fixo`. Taxas e fixos não negativos. Limites do perfil ≤0 ou já atingidos preservam valor. Padrão do recurso estende em 50% dos ticks tentados até 6000 e não aumenta amplificador. Perfis e três categorias ativos. Tetos adicionais de servidor desligados, se ligados e positivos usam 6000 ticks (0–72000) e 10 de amplificador (0–255), sem encurtar o existente.

## Autoria, estado e sincronização

Mapas transitórios por UUID guardam o job e a recarga. Logout, troca de dimensão e morte encerram jobs resolvíveis. Referência de magia inválida ou ausência de MagicData descarta o job no tick. Escopos de repetição restauram dados adicionais e contexto de thread. `resolveProfileForDamage` exige UUID do causador ou entidade direta igual ao conjurador e confere magia quando informada. O projétil é associado por UUID e a entidade auxiliar por chave fraca. IDs de perfis são replicados ao cliente para apresentação.

## Interoperabilidade

Uma perk de cadência em `tickMulticastJob` precisa distinguir tentativa, cast e dano aceito. Deduplicar Mastery por sequência original, preservando veto, custo e limite dos perfis. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/multicastechostaff/MulticastEchoStaff.java) · `registry.ItemRegistry.<clinit>` BCI 2177–2188 para `MULTICAST_ECHO_STAFF`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.multicastechostaff.MulticastEchoStaff` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `MulticastEchoStaff` · `void initializeSpellContainer(ItemStack)` · BCI 0–30
- `MulticastEchoStaffCastHelper` · `void onServerCastComplete(AbstractSpell, Level, int, ServerPlayer, MagicData, boolean)` · BCI 0–169
- `MulticastEchoStaffCastHelper` · `void tickMulticastJob(ServerPlayer)` · BCI 0–277
- `MulticastEchoStaffCastHelper` · `int resolveFinalCooldown(int, AbstractSpell, ServerPlayer, MulticastEchoStaffCastHelper$FinalCooldownContext)` · BCI 0–67
- `MulticastEchoStaffAttackHandler` · `MulticastEchoStaffAttackHandler$ConfiguredProfile resolveProfileForDamage(DamageSource, ResourceLocation)` · BCI 0–181
- `MulticastEchoStaffMobEffectHandler` · `void applyCapturedEffect(MulticastEchoStaffMobEffectProfile, MulticastEchoStaffMobEffectHandler$EffectCapture)` · BCI 0–110

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar cancelamento na segunda tentativa, mudança de dimensão, múltiplos projéteis, alvo já sob efeito e recarga acima do teto.
