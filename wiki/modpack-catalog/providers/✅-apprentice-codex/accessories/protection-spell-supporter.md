# Protection Spell Supporter

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Reduz o custo de nove magias de defesa e especializa as mecânicas de oito delas.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `PROTECTION_SPELL_SUPPORTER` → `apprenticecodex:protection_spell_supporter`. Encaixe declarado em `data/curios/tags/item/belt.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

`SpellOnCastEvent` de `ServerPlayer` consulta a lista fixa de IDs e Curios. Para custo C > 0 equipado, solicita `max(1, Math.round(C × 0,5f))`. C ≤ 0 permanece. A prévia `applyKnownDiscounts` reproduz o desconto depois de Craftman's Delight, sem novo evento. Número de cópias não multiplica o desconto. O custo final é do host. Ativação por equipagem, custo extra, nível e alcance únicos do suporte são N/A. Cada cast mantém suas condições.

## Efeitos e parâmetros

- `FORCE_FIELD` dobra o tempo efetivo herdado e pede por golpe `0,5 × base / max(1, poder/100)`. As duas verificações de bloqueabilidade de fonte e projétil retornam verdadeiro, permanecem os demais controles.
- `PHALANX_CHARGE` dobra `getCastTime` e escolhe amplificador 1 de postura com mobilidade ao iniciar e renovar a guarda. `MYSTIC_SHIELD` usa `2 × poder/100 × multiplicador configurado` de reflexão. `MIRAGE_AVOIDANCE` fixa no início a janela apoiada de 22 ticks, com 20 de invulnerabilidade, em vez da duração padrão de 25.
- No Iron's, `ABYSSAL_SHROUD_SPELL` participa do desconto. `EVASION_SPELL` pede amplificador `2a+1` para o original a, duração preservada. Para `HEARTSTOP_SPELL` reduz à metade o incremento enviado a `addHeartstopDamage`.
- `SHIELD_SPELL` de jogador equipado cria `SupportedShieldEntity` com a mesma vida. O próprio dono ativo transmite dano zero a `super.takeDamage`. A passagem por partes do escudo é liberada a jogadores protegidos por `PROTECT_SELF_AND_ALLIES`. Exige dono resolvido no servidor e equipado.
- `ICE_TOMB_SPELL` guarda o nível. Na liberação por tick, morte ou desmontagem de `rideTick`, marca consumo antes de desmontar para evitar reentrada. Com túmulo presente, nível positivo e dono vivo, equipado e na mesma dimensão do servidor, prepara um `FrozenHumanoid` auxiliar no túmulo. Após a liberação, usa potência P de `FROST_STEP_SPELL` nesse nível para pedir dano do tipo de Icicle de 0,5P na caixa ampliada em 2 blocos, distância ao centro menor que a largura da caixa, atingível por projétil, fora de fogo amigo e com linha de visão. Solicita também 8 projéteis Icicle de dano P, a cada 45°, vetor unitário inicial rotacionado 12° em X, gravidade ativa e origem junto aos olhos deslocada 0,5 bloco horizontal e meia altura do projétil para baixo. O aceite da inserção e do dano pode variar.

## Autoria, estado e rede

Conjurador e lançador dos fragmentos coincidem. O túmulo salva `apprenticecodex:ice_tomb_level` e o escudo `SupportedShieldOwner` por UUID. O servidor reavalia espectadores e envia mudança de permissão por nível e escudo. O cliente local descarta a permissão na saída/descarregamento.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [ProtectionSpellSupporterManaCostDiscountEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/protectionspellsupporter/ProtectionSpellSupporterManaCostDiscountEvent.java) — `onSpellCast(SpellOnCastEvent)` @0–44.
- [ProtectionSpellSupporter](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/protectionspellsupporter/ProtectionSpellSupporter.java) — `applyManaCostDiscount(int, LivingEntity)` @0–25, `applyEvasionAmplifierBonus(int, LivingEntity)` @0–16, `applyHeartstopAccumulationDiscount(float, LivingEntity)` @0–15.
- [SpellManaCostDiscounts](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/SpellManaCostDiscounts.java) — `applyKnownDiscounts(int, ServerPlayer, String)` @0–33.
- [ForceField](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/forcefield/ForceField.java) — `getDrainManaPerHit(int, LivingEntity)` @0–41, `getEffectiveCastTime(int, LivingEntity)` @0–19.
- [ForceFieldDefenseEvent](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/forcefield/ForceFieldDefenseEvent.java) — `isBlockableByForceField(LivingEntity, DamageSource)` @0–36, `isProjectileBlockableByForceField(LivingEntity, Projectile)` @0–21.
- [MysticShield](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/mysticshield/MysticShield.java) — `getReflectDamageMultiplier(int, LivingEntity)` @0–29.
- [MirageAvoidance](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/mirageavoidance/MirageAvoidance.java) — `onCast(Level, int, LivingEntity, CastSource, MagicData)` @0–115.
- [MirageAvoidanceEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/mirageavoidance/MirageAvoidanceEvents.java).
- [PhalanxCharge](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/phalanxcharge/PhalanxCharge.java) — `getEffectiveCastTime(int, LivingEntity)` @0–18.
- [PhalanxWeaponryEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/phalanxcharge/PhalanxWeaponryEntity.java) — `applyGuardState(LivingEntity)` @0–47.
- [ShieldSpellSupporterMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/ShieldSpellSupporterMixin.java) — `createSupportedShield(Level, float, Operation, Level, int, LivingEntity, CastSource, MagicData)` @0–82.
- [SupportedShieldEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/protectionspellsupporter/SupportedShieldEntity.java) — `tick()` @0–133, `takeDamage(DamageSource, float, Vec3)` @0–29.
- [SupportedShieldPassage](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/protectionspellsupporter/SupportedShieldPassage.java) — `canPass(Entity, Entity)` @0–112.
- [EvasionSpellSupporterMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/EvasionSpellSupporterMixin.java) — `applyAmplifierBonus(Holder, Level, int, LivingEntity, CastSource, MagicData)` @0–62.
- [HeartstopSpellSupporterMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/HeartstopSpellSupporterMixin.java) — `reduceAddedDamage(SyncedSpellData, float, Operation, LivingDamageEvent$Pre)` @0–29.
- [IceTombSpellSupporterMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/IceTombSpellSupporterMixin.java) — `recordLevel(Level, Entity, Operation, Level, int, LivingEntity, CastSource, MagicData)` @0–37.
- [IceTombSupporterMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/IceTombSupporterMixin.java) — `shatterAfterRelease(Operation)` @0–63.
- [PlayerIceTombDismountMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/PlayerIceTombDismountMixin.java) — `allowManualRelease(Player, Operation)` @0–51.
- [IceTombShatter](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/protectionspellsupporter/IceTombShatter.java) — `prepare(IceTombEntity, int)` @0–123.

Dependência verificada com `javap -classpath "$IRON" -c -p io.redspace.ironsspellbooks.entity.mobs.frozen_humanoid.FrozenHumanoid`, `doPuffDamage` @0–158 e `spawnIcicleShards` @0–183 no JAR 3.16.4.

## Interoperabilidade e validação

O evento de custo é real. Os mixins do provider alteram consumidores específicos. Uma perk de redução pode interferir com a prévia, outra de duração pode afetar janelas distintas. Mastery deve correlacionar defesa, lançamento e fragmentos, sem contar cada derivação como nova magia. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, comparar custos ímpares, escudo após desequipar, fogo amigo e liberação do túmulo por dano, desmontagem e logout.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
