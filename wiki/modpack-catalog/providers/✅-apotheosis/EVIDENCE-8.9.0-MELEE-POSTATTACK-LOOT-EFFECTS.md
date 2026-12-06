# Apotheosis 8.9.0 — fechamento Melee: pós-ataque, efeitos e loot

**Escopo:** 05/12/2026; base c6d05d116661e190c2f0fc11ec17d24ed82568ba, posterior ao merge #1350; diff adicional de três documentos Alex's Caves Continued preservado. Dez identidades históricas migradas, 23/23 Melee e 70/99 afixos stock atuais. JAR antigo recuperado por SHA-1, atual físico, AA 2.11.0, Placebo 9.9.4, MC 1.21.1/NeoForge 21.1.250/Java 21. Modlist registrada divergente, blob 333c985699cd54cf0a7b622ff4d531f144507d73. Reusar [delta produtor/nível](EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md), [efeitos/CD](EVIDENCE-8.9.0-ARMOR-FLIGHT-REDUCTION-EFFECTS.md), [XP](EVIDENCE-8.9.0-BREAKER-ATTRIBUTES-LOOT-EFFECTS.md), [loot](EVIDENCE-8.9.0-GENERIC-MELEE-ABSORPTION-KNOCKBACK.md), [dano auxiliar](EVIDENCE-8.9.0-MELEE-AUXILIARY-DAMAGE.md), [atributos](EVIDENCE-8.9.0-MELEE-COMBAT-ATTRIBUTES.md). JSON igual não prova paridade de dependências. Sem nova identidade.

## Artefatos

| Artefato | SHA-1 | SHA-256 |
|---|---|---|
| Apotheosis-1.21.1-8.8.0.jar | 1e4837fcaf24fe73dba1082656736d872690b303 | 11848e1129595d1e9ac302679128364d2fedf2085d9539797c808a9929abf972 |
| Apotheosis-1.21.1-8.9.0.jar | 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71 | 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e |
| ApothicAttributes-1.21.1-2.11.0.jar | 7ff0e452e10cb582c188626a413037e63db9ca04 | 17c42bb6dd5c0d820fe090e1bb5959578cd5ab7b70caf98a2a59b319fcc7e1ba |
| Placebo-1.21.1-9.9.4.jar | 007d52a42020a331d5272495f6d676e0ad1a2c13 | d8952c019d6e54befe37155bc9876985ec57bf73dd33872115c7a65ac6bceba0 |
| neoforge-21.1.250-client.jar | bab98816cfdbccc1e9076872771ef81f39afbcc9 | 01ba27020f208050884661ff393be3c392e02853d91825f9d5f1bb694282e83b |
| neoforge-21.1.250-universal.jar | 214c5293c8599b0aaadfdbfa92453ba23918a219 | 1f9cc68fe9ec0416475d34ce76e95a696b9721d5d338168563dab0632c3d2956 |
| client-1.21.1-20240808.144430-srg.jar | a4827225b3c07662ca68b03ea20d11433a0c0488 | a649bd3ce77f122d0f83ae1b37b4b303e662470f928b9bee5fbc76580805ffd4 |
| apotheosis.cfg | 989e7d55be3ec37ce802e54d04b4c56a000c5c2f | 0d567c27b10feb3945d329fc6ff0bf4f3eaeace7456aa814b7912063b2281e42 |
| apothic_attributes.cfg | a3f6f93f2e18025b9273b8bcb7d901f92c1bed4e | 336a1dcfde783fb49e7f5ae3f5905179e2e7800c0cd41cee8fc6bd210edb2e06 |

## Delta de recursos/classes

| Membro | SHA-256 8.8.0 | SHA-256 8.9.0 |
|---|---|---|
| data/apotheosis/affixes/melee/cleaving.json | 4a0a546f9004f358ba8575a5d4ea8c9ed63fb0a0d731dc910786a65ea2c4157a | 4a0a546f9004f358ba8575a5d4ea8c9ed63fb0a0d731dc910786a65ea2c4157a |
| data/apotheosis/affixes/melee/executing.json | 82c6b304811b912ebb99969d2b1374fb884167cb101e6f0b441a83a4cb0d42ad | 82c6b304811b912ebb99969d2b1374fb884167cb101e6f0b441a83a4cb0d42ad |
| data/apotheosis/affixes/melee/festive.json | 1b58741c8bd4f7227b1aa2a08e6c8ba9364f4b5c1e03a7fdf844c759f2047a6b | 1b58741c8bd4f7227b1aa2a08e6c8ba9364f4b5c1e03a7fdf844c759f2047a6b |
| data/apotheosis/affixes/melee/mob_effect/bloodletting.json | 9165d7ca5454dc3f37ff8fb913c8b1aa4862b81209eeafd22e535f3353a31dfa | 9165d7ca5454dc3f37ff8fb913c8b1aa4862b81209eeafd22e535f3353a31dfa |
| data/apotheosis/affixes/melee/mob_effect/caustic.json | 6b7e220f3820b350ed291a6d6c5f94420a50e8d65b44c4e1896c2e9273f97449 | 6b7e220f3820b350ed291a6d6c5f94420a50e8d65b44c4e1896c2e9273f97449 |
| data/apotheosis/affixes/melee/mob_effect/elusive.json | addd19d1359f94d555b0374f83a6d5109d67b9301c2af3100896e2ad0ff53978 | addd19d1359f94d555b0374f83a6d5109d67b9301c2af3100896e2ad0ff53978 |
| data/apotheosis/affixes/melee/mob_effect/omniscient.json | 19410a3127f1e8d874e767bf837dee2f0c1faf428fca93e49594228a917ed61c | 19410a3127f1e8d874e767bf837dee2f0c1faf428fca93e49594228a917ed61c |
| data/apotheosis/affixes/melee/mob_effect/sophisticated.json | d94ab5c975d574ed526d582ee364e79459785a7afbdbff43344cbca099acde29 | d94ab5c975d574ed526d582ee364e79459785a7afbdbff43344cbca099acde29 |
| data/apotheosis/affixes/melee/mob_effect/weakening.json | 33e2cfa9b8185b009c1ef323658e9ff4ec7bc645fc409ac2adc83c4a594fec85 | 33e2cfa9b8185b009c1ef323658e9ff4ec7bc645fc409ac2adc83c4a594fec85 |
| data/apotheosis/affixes/melee/thunderstruck.json | a3e9a42078ba30f60f2e56188dc1b239774da08a0b670d28b43506042a012dff | a3e9a42078ba30f60f2e56188dc1b239774da08a0b670d28b43506042a012dff |
| dev/shadowsoffire/apotheosis/affix/effect/CleavingAffix.class | 3658cbc95033ae1ec9c9bd4f87bf12595d9b627a4dd3f6c1bf8399ab47704a93 | 3658cbc95033ae1ec9c9bd4f87bf12595d9b627a4dd3f6c1bf8399ab47704a93 |
| dev/shadowsoffire/apotheosis/affix/effect/ExecutingAffix.class | 0aac2040feb25b77dc24e3d1f0934bf618e530a5facbc59df0bbac8b058cd72b | 0aac2040feb25b77dc24e3d1f0934bf618e530a5facbc59df0bbac8b058cd72b |
| dev/shadowsoffire/apotheosis/affix/effect/FestiveAffix.class | a69f05de845c767f89b0600b602d4933c4b0795605368df4a8a7b4a9f8e4df10 | a69f05de845c767f89b0600b602d4933c4b0795605368df4a8a7b4a9f8e4df10 |
| dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.class | 3c6cc692ec9b5d519e1abbcf4fd3752cbf40566ec204e7509c5257f32f59d668 | 3c6cc692ec9b5d519e1abbcf4fd3752cbf40566ec204e7509c5257f32f59d668 |
| dev/shadowsoffire/apotheosis/affix/effect/ThunderstruckAffix.class | 793c6bc35598ede304fb031f4531db9a9d056f169ef24fbf102f214e5a78f52c | 793c6bc35598ede304fb031f4531db9a9d056f169ef24fbf102f214e5a78f52c |
| dev/shadowsoffire/apotheosis/mixin/EnchantmentHelperMixin.class | ab8d3cb5d34c38cb169cd2a88863cb1b2b78bacd72a4d13724538494ea59154e | ab8d3cb5d34c38cb169cd2a88863cb1b2b78bacd72a4d13724538494ea59154e |
| dev/shadowsoffire/apotheosis/mixin/ItemStackMixin.class | 5c38610f5a80dfa89d31736258998868a775793669604a8e49475777facbf33e | 5c38610f5a80dfa89d31736258998868a775793669604a8e49475777facbf33e |
| dev/shadowsoffire/apotheosis/mixin/DamageSourceMixin.class | 3392e48b0bba9640f162ccf17c63747bd7bac165c8000f445a658e219f2208b5 | 3392e48b0bba9640f162ccf17c63747bd7bac165c8000f445a658e219f2208b5 |
| dev/shadowsoffire/apotheosis/AdventureEvents.class | 0efa062837ee0c36fa1d43af11d18918d288f5cd4a53c7bf9fcdb04f055fbbc4 | 84868ffac4ba49da394351b87680964750d5e6ef5c0c6aadc88552871b4711c8 |

## Cadeia compartilhada

Reusar AffixHelper.getAffixesImpl, AffixInstance: filtros stack/holder/categoria/raridade; AFFIXES/RARITY e L persistidos [0,2], nextFloat normal, Malice no delta geral. StepFunction float32 N=round((max-min)/step), m=min+int(N*(L+0.5/N))*step, default .01, getInt trunca, sem clamp em L=1. Pesos/exclusões são seleção, não saneamento. Categorias melee_weapon/trident (Cleaving via isMelee). Tabelas históricas de parâmetros aplicáveis aos JSONs iguais.

EnchantmentHelperMixin.apoth_doPostAttackEffectsWithItemSource @Inject TAIL doPostAttackEffectsWithItemSource(ServerLevel,Entity,DamageSource,ItemStack)V: source.getEntity LivingEntity, getAllSlots, gemas antes de afixos, AffixHelper.getAffixes, AffixInstance.doPostAttack. Não restringe slot de arma nem usa snapshot do disparo. Antes de cada callback de afixo atacante, salva invulnerableTime do alvo ORIGINAL, grava 0, restaura no retorno normal (109–131); não salva lastHurt, sem finally, não zera i-frames de candidatos cleave/thunderstruck nesse corpo. Depois slots da vítima para doPostHurt. Host Player.attack (principal e sweep), Mob.doHurtTarget, AbstractArrow.onHitEntity, conforme dossiê armor; não universal de todo hurt/DOT. Sweep ignora retorno de hurt. Força AA local estática Player capturada AttackEntityEvent getAttackStrengthScale(.5F), não-player 1, conforme dano auxiliar; não captura por UUID/ataque.

## Reaplicação e cooldown

MobEffectAffix.doPostAttack (0–63): ATTACK_SELF=user ou ATTACK_TARGET se LivingEntity. applyEffect (0–209): servidor da receptora, cooldown por receptora+ID, valores raridade e getEffect. Primeira aplicação ou stacking=false: EffectData.build D/A por getInt, addEffect(instance) sem source explícito, retorno ignorado. Stacking=true com efeito ativo: D'=max(D_atual,D_novo) (max inteiro, -1 infinito não recebe tratamento especial); A'=min(stackingLimit,A_atual+1+A_novo); cria MobEffectInstance com ambient/visible do atual, current.update(candidate) e ignora retorno, LivingEntityInvoker.callOnEffectUpdated(current,true,null) e current.onEffectStarted(entity). Não chama addEffect/gate inicial canMobEffectBeApplied neste ramo. Host update: maior amplificador substitui, igual pode prolongar, mais fraco longo pode ficar hiddenEffect; cap é do candidato, não da primeira aplicação nem de todo efeito existente. Ex.: A=2,A_novo=0,cap3 -> candidato A=3; A=5 prévio pode permanecer. onEffectUpdated remove/reinstala modificadores pelo amplificador efetivo, atualiza estado e sync. Sem instância independente por arma/RNG extra. CD não zero iniciado mesmo se addEffect/update false; CDR da receptora, max(1,round(base*(1-CDR))) para base positiva; tracker comparação inclusiva e persistência COOLDOWNS, active_effects conforme dossiê armor. 20 TPS nominal. Não retroage ao dano originador.

## Seleção AOE

Cleaving e Thunderstruck: Level.getEntities(original,AABB(original.blockPosition()).inflate(6),cleavePredicate(user,original)); exclui original pelo argumento; predicado exclui user, exige LivingEntity.isAlive; candidato Animal somente se original Animal, AbstractVillager somente se original AbstractVillager, original Enemy exige candidato Enemy. Player rejeitado se AdventureConfig.cleaveHitsPlayers=false; arquivo físico B:"Cleave Players"=false, AdventureConfig.load getBoolean server-authoritative. Caixa unitária inflada 6 por eixo (13x13x13 nominal), interseção de caixas, não esfera. Sem ordenação/LOS/filtro geral de equipe ou distância ao atacante nesse predicado. Cleaving usa Player.attack com limite de tentativas; Thunderstruck hurt sem cap explícito de quantidade além da lista finita. Não autoriza hook nem comprova proteção de região/PvP efetiva.

## Festive — marcação e liquidação

AdventureEvents.deathMark LOW -> FestiveAffix.markEquipment, não Player/sem apoth.no_pinata; capability ItemHandler.ENTITY se IItemHandlerModifiable, marca stacks não vazias e setStackInSlot, também getAllSlots. ItemStackMixin campo boolean apoth_isFestiveMarked inicial false; isMarked exige não vazia, apoth_copyFestiveMarker @Inject copy RETURN ordinal1 propaga true, não componente persistido. AdventureEvents.drops LOW responsável Player/mainhand atual -> streamAffixes -> AffixInstance.modifyEntityLoot. FestiveAffix valida alvo/instância/RNG, snapshot drops, copia somente não marcados e fora da tag. cannot_be_duplicated stock replace=false, occultism:soul_shattered required=false. Reposiciona toda coleção inclusive não duplicados. festive_removeMarker LOWEST receiveCanceled=true -> removeMarker limpa marker em ItemEntity da coleção e setItem; não garante limpeza de stacks que nunca chegam à coleção. Telepathic LOWEST pode reposicionar; não inferir ordem absoluta de mesma prioridade. Host die/dropAllDeathLoot, XP separado, CommonHooks.onLivingDrops e inserção se não cancelado, conforme Generic. Opt-out persistentData, marker temporário. Sem prova de datapack/region efetivo.

## Divergência material — Ancient Knowledge

KnowledgeEffect.lambda$new$0(I)D: getstatic knowledgeMultiplier, A+1, fmul, fconst_1, fsub, f2d. Modificador K*(A+1)-1, total isolado K*(A+1). ALConfig.load getFloat default4/min1/max1024, arquivo físico S:"Ancient Knowledge Multiplier"=4.0. Substitui fórmula histórica de Omniscient/Sophisticated somente na versão atual; AA 2.10.1 não relido. Configuração em disco não comprova runtime carregado.


## Consumidores individuais

- **[cleaving](affixes/melee/cleaving.md)** — Epic/Mythic, ability, LootCategory.isMelee (melee_weapon/trident). doPostAttack (0–183): força local >=0.98 (float convertido a double), servidor, guarda estática cleaving falsa; ativa guarda antes de RNG, nextFloat do level do user estritamente <chance, exige Player. Consulta target.level.getEntities com alvo original excluído e AABB do bloco inflada 6 por eixo, predicado abaixo. Sem ordenação por distância; até getTargets tentativas (getInt), seta attackStrengthTicker=300 e chama Player.attack(candidate), decrementa mesmo sem sucesso. Ataque nativo não revalida pacote handleInteract/reach, mas preserva eventos, defesa, custos e condições de Player.attack; outros callbacks podem ocorrer, guarda não abrange outros afixos. Limpa guarda no fluxo normal, sem finally. Não copia dano original nem garante sucesso. Epic chance .30–.50/passo .05 e 2–5 alvos/passo1; Mythic .40–.60 e 3–6; L=2 .70/8 e .80/9. Sem CD ou mana próprios.

- **[executing](affixes/melee/executing.md)** — Epic/Mythic, ability. doPostAttack (0–194): força local >=.98, alvo LivingEntity servidor não deadOrDying, H/Hmax estritamente abaixo do limiar Epic .10–.20, Mythic .15–.25, passo .01, L=2 .30/.35. Sem RNG. Fonte apotheosis:execute via vítima.damageSources().source(key,user), direct e causing user, exhaustion100/scaling never. LivingEntityInvoker.callCheckTotemDeathProtection: se true interrompe execução; host verifica bypasses_invulnerability, totem nas mãos, onLivingUseTotem, consome 1 se aceito, HP=1 e efeitos nativos. Apotheosis adiciona execute a bypasses_armor/effects/enchantments, não a bypasses_invulnerability. Sem totem aceito: som se presente, setLastHurtByMob(user), setLastHurtByPlayer se Player, CombatTracker.recordDamage(source,99999), setHealth(0), die(source). 99999 é registro, não hurt nem perda de HP quantificada. Não passa por shield, Incoming/Pre/Post ou mitigação normal. die chama onLivingDeath antes de marcar dead e produzir loot; pode cancelar, não reverte automaticamente setHealth(0). Sem garantia de morte inevitável, sem AOE/CD/mana/projétil próprio.

- **[festive](affixes/melee/festive.md)** — Epic/Mythic basic_effect, LivingDropsEvent LOW, source.getEntity Player e mão principal atual. modifyEntityLoot (0–486): rejeita vítima Player, apoth.no_pinata, fonte sem Player, coleção vazia ou instância inválida. RNG player.level.random.nextFloat <chance, Epic .02–.05, Mythic .03–.06 passo .005, L=2 .08/.09. Som/partículas, snapshot dos drops; para cada original não marcado e sem tag apotheosis:cannot_be_duplicated cria 20 ItemEntity adicionais com ItemStack.copy (count preservado, não nova loot roll). Novas entidades usam level do player, posição inicial do original; toda coleção reposicionada na vítima, velocidades x/z=-.3+.6U, y=.3+.3U, U=nextDouble da vítima. Sem explosão danosa, sem duplicar XP; 21 stacks por original elegível condicionadas ao proc, não 21 itens unitários nem 21x de todo loot. Sem CD/mana/projétil; eventos e inserção do host determinam resultado.

- **[mob_effect/bloodletting](affixes/melee/mob_effect/bloodletting.md)** — ATTACK_TARGET, apothic_attributes:bleeding, Uncommon–Mythic, CD base80 ticks, stacking=true/limite A=3 (nível IV). AA BleedingEffect.shouldApplyEffectTickThisTick(n,A) n%40==0; host MobEffectInstance.tick fornece duração restante se finita, tickCount se infinita, antes de decrementar. applyEffectTick (0–27) solicita hurt(bleeding,1+A), ignora retorno e retorna true; fonte via getLastAttacker (host getLastHurtByMob) atual da vítima, pode mudar/ser nula, não caster persistido. Tipo exhaustion .1/scaling never, stock bypasses_armor; demais mitigações/i-frames permanecem. D finita positiva sem refresh e A constante -> floor(D/40) tentativas, dano bruto nominal (1+A)*floor(D/40), refresh altera fase/amplificador. Exemplo D=120,A=3 ->3 pedidos de 4 HP, não 12 HP garantidos. Sem AOE/projétil.

- **[mob_effect/caustic](affixes/melee/mob_effect/caustic.md)** — ATTACK_TARGET, apothic_attributes:sundering, Rare–Mythic, CD60, stacking=true/limite A=3. SunderingEffect só construtor, sem tick de dano. AA LivingEntityMixin redireciona hasEffect para true, getAmplifier(null)=-1 e Math.max(FF)F em getDamageAfterMagicAbsorb. Host pula etapa se BYPASSES_EFFECTS/RESISTANCE. R=-1 sem Resistance, D entrada após armadura, A sundering: bruto D*(1-.2*(R+1))+.2*D*(A+1) se Sundering ativo, max(bruto,0). Redirect grava DamageContainer.newDamage se bruto>=valor corrente, host registra redução MOB_EFFECTS se positiva. D=10, sem Resistance, A=3 ->18 HP nessa etapa; Resistance II e Sundering II se anulam nominalmente. Proteção/absorção/eventos seguintes permanecem, sem dano separado. Pós-ataque não retroage ao dano originador.

- **[mob_effect/elusive](affixes/melee/mob_effect/elusive.md)** — ATTACK_SELF, minecraft:speed, Uncommon–Mythic, CD300, stacking=true/limite A=3 na reaplicação. Primeira aplicação não usa cap; Mythic L=2 A=4 extrapolado. MobEffects registra MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL .20000000298023224*(A+1), ID minecraft:effect.speed. Mesmo efeito, onEffectUpdated remove/reinstala modificador; A=3 +80% nominal, sujeito a composição/sanitização/toggles Steadfast/Unhurried. Limite não diminui necessariamente efeito existente superior. Sem ataque, alcance, dano, AOE ou projétil próprios.

- **[mob_effect/omniscient](affixes/melee/mob_effect/omniscient.md)** — ATTACK_SELF, apothic_attributes:knowledge, Mythic/Pinnacle peso20 qualidade.75, CD80, stacking=true/limite A=8, exclusão bilateral com Sophisticated na seleção. KnowledgeEffect.lambda$new$0 retorna K*(A+1)-1 (float antes de double), ADD_MULTIPLIED_TOTAL EXPERIENCE_GAINED, ID apothic_attributes:ancient_knowledge. ALConfig.knowledgeMultiplier default4 [1,1024], config física 4.0. Base1 isolada -> K*(A+1), clamp atributo [0,1000]; A=0/1/3/8 ->4x/8x/16x/36x. Substitui fórmula histórica 1+K*(A+1) para versão física atual, não afirma binário AA 2.10.1 sem JAR. XP de Experienced: BlockDropsEvent/LivingExperienceDropEvent HIGH, trunc(XP*atributo efetivo) para receptor elegível, sem XP novo por hit. Mesmo efeito de Sophisticated, CD separado por ID. Sem dano/AOE/projétil.

- **[mob_effect/sophisticated](affixes/melee/mob_effect/sophisticated.md)** — ATTACK_SELF, apothic_attributes:knowledge, Uncommon–Mythic, CD400, stacking=true/limite A=3 na reaplicação; Omniscient exclui este na seleção. Primeira aplicação pode exceder cap (Mythic L=2 A=4). KnowledgeEffect modificador K*(A+1)-1, total isolado base1 K*(A+1); K físico4, A=0/1/3 ->4x/8x/16x, A=4 ->20x antes de composição/clamp. Corrige fórmula histórica para versão atual. XP HIGH conforme Experienced, não gera XP por hit. Mesmo efeito de Omniscient, CD separado por ID. Cap não força redução de efeito prévio mais forte, update nativo decide. Sem dano/AOE/projétil.

- **[mob_effect/weakening](affixes/melee/mob_effect/weakening.md)** — ATTACK_TARGET, minecraft:weakness, Uncommon–Mythic, CD300; stacking=false default, limite255 não utilizado. addEffect/merge nativo, não força substituir efeito mais forte. MobEffects registra ATTACK_DAMAGE ADD_VALUE -4*(A+1), ID minecraft:effect.weakness; A=0 ->-4, A=3 ->-16 antes de multiplicadores/sanitizeValue. Consumidores Player.attack/Mob.doHurtTarget do dossiê de atributos; não redução plana de dano final, todo projétil ou feitiço. Sem dano/AOE/projétil próprio. CD iniciado mesmo se addEffect rejeita.

- **[thunderstruck](affixes/melee/thunderstruck.md)** — Epic/Mythic ability. doPostAttack (0–145): servidor do user, força local >=.98, AABB do bloco do alvo inflada6, CleavingAffix.cleavePredicate. Para cada candidato sem cap numérico explícito/RNG, mobAttack(user), adiciona IS_LIGHTNING e BYPASSES_ARMOR via DamageSourceExtension.addTag, hurt(source,getTrueLevel), ignora retorno. Epic3–6 HP passo1, Mythic4–8, L=2 9/12, por candidato antes de mitigação. ID permanece minecraft:mob_attack, direct/causing user, não LightningBolt nem raio físico. DamageSourceMixin tags exatas por instância sem expansão recursiva: pode acionar Grounded, não torna automaticamente mob_attack não físico. AA consulta neoforge:is_physical e is_non_physical; efeitos físicos stock ainda possíveis sob seus gates. Ignora armadura, não toda mitigação. Não invoca explicitamente helper post-attack ou Player.attack por candidato; sem guarda local de recursão, não presumir recursão infinita. Sem CD/mana/projétil próprio.

## Evidências reproduzíveis

| Artefato | Membro | SHA-256 |
|---|---|---|
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/AdventureEvents.class | 84868ffac4ba49da394351b87680964750d5e6ef5c0c6aadc88552871b4711c8 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/AdventureConfig.class | a30b9f9b4f06ee6c46e5469f7158dd7943105de3f728e0d885b612ecd41f8c89 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/AffixInstance.class | e714a31e278877225d722ba4746e1d2bf441e0c64d6948b1c8c3a7a6bc22baf2 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/AffixHelper.class | 81f571c2b9abafa2ad0aff7c54f97633bdde076cb786b84dd270779b9fdfb270 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/loot/LootCategory.class | 2f916bc6459dec38a6013b162fb595d1ac7c068ac3aee3394267d63fffb0a284 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/CleavingAffix.class | 3658cbc95033ae1ec9c9bd4f87bf12595d9b627a4dd3f6c1bf8399ab47704a93 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/CleavingAffix$CleaveValues.class | fcffe2618a2a7773846cd2f70e0f5e1065d2a57c886b5cb9ce71b519673f23eb |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/ExecutingAffix.class | 0aac2040feb25b77dc24e3d1f0934bf618e530a5facbc59df0bbac8b058cd72b |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/FestiveAffix.class | a69f05de845c767f89b0600b602d4933c4b0795605368df4a8a7b4a9f8e4df10 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/FestiveAffix$FestiveData.class | 32398a163048b3e0befcb53084d6468d0e98d4ba1db6984ba05e76d7f7cc67b0 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.class | 3c6cc692ec9b5d519e1abbcf4fd3752cbf40566ec204e7509c5257f32f59d668 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix$EffectData.class | e41fb5e80360b61672726d70e275be62213b0a91971f540cca1a884613ac7dbd |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/ThunderstruckAffix.class | 793c6bc35598ede304fb031f4531db9a9d056f169ef24fbf102f214e5a78f52c |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/mixin/EnchantmentHelperMixin.class | ab8d3cb5d34c38cb169cd2a88863cb1b2b78bacd72a4d13724538494ea59154e |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/mixin/ItemStackMixin.class | 5c38610f5a80dfa89d31736258998868a775793669604a8e49475777facbf33e |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/mixin/DamageSourceMixin.class | 3392e48b0bba9640f162ccf17c63747bd7bac165c8000f445a658e219f2208b5 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/mixin/LivingEntityInvoker.class | ee3f635f4604745f57f1610a4ecd2e9545f54e7a9dd7f3336e3e41fc81694d2d |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/util/DamageSourceExtension.class | bfa9ea8fa60a199b0d07c7feaecf95f28fed95f98c3aa2314d04a4acf1e34aec |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/util/IFestiveMarker.class | 9680f1b50dba860dc6347ebb63d52fa1ab3e3baa644d414ad23d9b8585d2a4dc |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/ApothicAttributes.class | 8cbdb120ded469d6eec26b706d16cf5a360695239ed176a846672352b7351820 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/ALConfig.class | dc05c3b45af09f0bf86e3157039c40a6b1f507882582a0f03e4084174f502a61 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALObjects$Attributes.class | 9ae7ecd5454d1fb4e92619e39766b71aed37f4a39984f29e6ea36a2352ba03d8 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/AbilityCooldowns.class | 82ede5afc8e115573fcbd1c1202db8805f9dec8bff6828299aef9c8ee85aa710 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/CooldownTracker.class | db0953cf89d9765ba760d3146932d0f7135121329f764a8217d742d2188a23e5 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALObjects$Attachments.class | 563d21a2608bfa1a87729deaf483f4550a2b8bc251412387beb252873feab9c5 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.class | 5ebb4273ed9297716790b82bc542cc6d9a97765168ad91110f75ad7801405738 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/util/AttributesUtil.class | 1a88e5ecd7b5a028f078c3286a47a69309f79cd5baa2f8960d5fa4315d84ac27 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/mob_effect/BleedingEffect.class | d1fd886b91bfc4f953990b6af834d95b2f06b462485e050c6a87b81512c76f06 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/mob_effect/SunderingEffect.class | 789bab2b926e2f3bfb4b4d7ee394619a0e0cb15b784f8c52f63174aa18053973 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/mob_effect/KnowledgeEffect.class | 9b3ea856ec3346b80cd3551b778ad9135e3320d8f1f814e14dc23f842ec6f9ff |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.class | 4edbdf0c2d9579e9e5116a35f349d46edee47485601de3a783d347cdd7e78292 |
| Placebo-1.21.1-9.9.4.jar | dev/shadowsoffire/placebo/util/StepFunction.class | 63f4461328c9b39ae1636e7b5a847150a3e8e0b716867f8401a1a25f76419bae |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/player/Player.class | 277a886c7267e82baa4378282e3c892f16338c0a6a779f1cf361a0af7d7b09fd |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/LivingEntity.class | 52130dfb8dc4b5c48ec1ef12bf19b40ff29f6e38fc25b02b94202553f75ce5f4 |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/Mob.class | d1595b3090248ca3999579b3c6e1ff2554a99e7814a61654c976ba01cde5994d |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/Entity.class | 4f65b7d5d4628e9f10a6a23e5a0f68814520d8019f4bc001924cd752c00eed84 |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/item/ItemEntity.class | 3fdffe0099255f5feb8dda619b2575e38722e28e157aa76b7bda7982c43bc733 |
| neoforge-21.1.250-client.jar | net/minecraft/world/level/Level.class | 74a062f0d480674152fa4665bd7b483fca52de8dd3b07178c1a6c40d3fae3fae |
| neoforge-21.1.250-client.jar | net/minecraft/world/phys/AABB.class | 368c2bd0d404eea8e40834ba1d69c773456007be07900a675ed04440a5981236 |
| neoforge-21.1.250-client.jar | net/minecraft/world/damagesource/DamageSource.class | 6fed4e35eed364877b7cb4601045235d06f29c738b58a616b0bb98520b5f660f |
| client-1.21.1-20240808.144430-srg.jar | net/minecraft/world/damagesource/DamageSources.class | 457e0716c0fbeb86b8a228822ce720d7bc91c8808ef43c9f78677b4b28a59a18 |
| neoforge-21.1.250-client.jar | net/minecraft/world/damagesource/CombatTracker.class | fd159942b20baf2e6d5c50212bff8268ff6b60ac423ef537c0c9a111460963d3 |
| neoforge-21.1.250-client.jar | net/minecraft/world/item/ItemStack.class | 072cd6887595d3f928a3a1a9605662ff547fe3201d6b6d713a43bfd2719f1a13 |
| neoforge-21.1.250-client.jar | net/minecraft/world/item/enchantment/EnchantmentHelper.class | b5da85025991eb5d1c0cd361c1d76a12756768506236e571c2e0a3b550a771bb |
| neoforge-21.1.250-client.jar | net/minecraft/world/effect/MobEffect.class | d9378f0c0b3e34dc81dfc9bc82f8c97743e052bca900ec5c332d075a76e2ee8e |
| neoforge-21.1.250-client.jar | net/minecraft/world/effect/MobEffectInstance.class | a4336ebb7e30be8538b2f93f23f3d69e74c8e35e6b0a051e1bef705bd7a9695f |
| neoforge-21.1.250-client.jar | net/minecraft/world/effect/MobEffect$AttributeTemplate.class | d9e9bc459ba868521e44bab06091a584648ed656ee8ee9d5daa81941fbb8217a |
| client-1.21.1-20240808.144430-srg.jar | net/minecraft/world/effect/MobEffects.class | b807b3b49d22d6a390477a08e46c8682ba36e335863b3824b0373c622977463e |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/CommonHooks.class | 86c8a56c77fff474bf4fe90f0354ad32698f018b5e19dc52a2725ee5ff96c73e |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/event/entity/living/LivingDeathEvent.class | 8793d2deab130ab73cf2f94f1e857dc35e71222ac17179e820e8191db7636b49 |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/event/entity/living/LivingDropsEvent.class | 7d68dd816a8db7ac392fd78819d77ead9eb67d972998c4a671304843434c4e07 |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/event/entity/living/LivingIncomingDamageEvent.class | 0f13dcd0307f561141a4f1883c1cad2d345efbad52953396a50ef8baba626d87 |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/damagesource/DamageContainer.class | 4fb68682a4c67f884e775cfc45727bb3c893e8d42d5e7427442dcd5007dc07fe |
| Apotheosis-1.21.1-8.9.0.jar | data/apotheosis/damage_type/execute.json | 84a4060aa9c38b3d8c6530481f539f083601cdab0e1652d5f71a070937ad18bf |
| Apotheosis-1.21.1-8.9.0.jar | data/apotheosis/tags/item/cannot_be_duplicated.json | eb4a16fbfd3171cf6b3001a7e3c32e12d22afda5d8fe973321186bb703ad3aeb |
| Apotheosis-1.21.1-8.9.0.jar | data/minecraft/tags/damage_type/bypasses_armor.json | edebf432795ac3b94196221491712a1bf20cf78c145dcaff588f5b70027cd352 |
| Apotheosis-1.21.1-8.9.0.jar | data/minecraft/tags/damage_type/bypasses_effects.json | f6c7f83d3b07b5df1b049e0f101d3c4f6b574ebfd49ea1dd1565c58e4d44f391 |
| Apotheosis-1.21.1-8.9.0.jar | data/minecraft/tags/damage_type/bypasses_enchantments.json | f6c7f83d3b07b5df1b049e0f101d3c4f6b574ebfd49ea1dd1565c58e4d44f391 |
| ApothicAttributes-1.21.1-2.11.0.jar | data/apothic_attributes/damage_type/bleeding.json | e95733a36b706002d418d4fd7ade431d201c126b4019b3c6b7757a4fe9cbc96a |
| ApothicAttributes-1.21.1-2.11.0.jar | data/minecraft/tags/damage_type/bypasses_armor.json | 8b8ab27035b623e4bf93b8f8ca62403cceeb6ec7d7e10ac6f499721c4778d4d0 |
| ApothicAttributes-1.21.1-2.11.0.jar | data/apothic_attributes/tags/damage_type/is_non_physical.json | 4e2977f0b3986fe2eff0f32ae4454b6bd05d7a3ead7a2bcff9e92c1057ed0250 |

Reprodução: SHA-1/SHA-256 arquivos/membros, zipfile.read/json.loads; javap -p -c nas classes/métodos nomeados e javap -v -p em EnchantmentHelperMixin, ItemStackMixin, AdventureEvents, AA LivingEntityMixin para Inject/Redirect/SubscribeEvent. Host classpath patch client, universal, SRG. Não comprova execução de mixins, configuração carregada, datapacks, coexistência, proteção de região ou QA física. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
