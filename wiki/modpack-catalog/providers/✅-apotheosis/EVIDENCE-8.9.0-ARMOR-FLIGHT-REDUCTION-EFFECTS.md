# Apotheosis 8.9.0 — fechamento dos atributos, reduções e efeitos de armadura

**Escopo:** 04/12/2026; migração de 14 identidades já certificadas na 8.8.0, sem mudança de universo. Base Black-Arcana 5c361a2d0061f9f7a745f89b1a1b24bfbec1520c. A 8.8.0 recuperada por SHA-1 e a 8.9.0 física foram confrontadas por ZIP/JSON e javap; AA 2.11.0, Placebo 9.9.4, host MC 1.21.1/NeoForge 21.1.250/Java 21. Modlist registrada ainda divergente. Reutilizar [delta geral](EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md) e [base de toggles e proteção](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Os três atributos restantes, seis reduções e cinco efeitos são o lote; não confundir com certificação de todo o provider. Todas as 14 definições JSON são estruturalmente iguais nas duas versões. Consumidores atuais foram inspecionados de novo somente por mudança de versão/dependência. Não transferir automaticamente outros contratos.

## Artefatos exatos

| Artefato | SHA-1 | SHA-256 |
|---|---|---|
| Apotheosis-1.21.1-8.8.0.jar | 1e4837fcaf24fe73dba1082656736d872690b303 | 11848e1129595d1e9ac302679128364d2fedf2085d9539797c808a9929abf972 |
| Apotheosis-1.21.1-8.9.0.jar | 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71 | 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e |
| ApothicAttributes-1.21.1-2.11.0.jar | 7ff0e452e10cb582c188626a413037e63db9ca04 | 17c42bb6dd5c0d820fe090e1bb5959578cd5ab7b70caf98a2a59b319fcc7e1ba |
| Placebo-1.21.1-9.9.4.jar | 007d52a42020a331d5272495f6d676e0ad1a2c13 | d8952c019d6e54befe37155bc9876985ec57bf73dd33872115c7a65ac6bceba0 |
| neoforge-21.1.250-client.jar | bab98816cfdbccc1e9076872771ef81f39afbcc9 | 01ba27020f208050884661ff393be3c392e02853d91825f9d5f1bb694282e83b |
| neoforge-21.1.250-universal.jar | 214c5293c8599b0aaadfdbfa92453ba23918a219 | 1f9cc68fe9ec0416475d34ce76e95a696b9721d5d338168563dab0632c3d2956 |
| client-1.21.1-20240808.144430-srg.jar | a4827225b3c07662ca68b03ea20d11433a0c0488 | a649bd3ce77f122d0f83ae1b37b4b303e662470f928b9bee5fbc76580805ffd4 |
| client-1.21.1-20240808.144430-extra.jar | db5c59932751d66c2f57c1c2de41b48712620975 | fd02f80f4eec9dfaa1714cb62595d013cbac03d52d19dd0623d1922b999c40b7 |

## Recursos e classes históricas comparados

| Membro | SHA-256 8.8.0 | SHA-256 8.9.0 |
|---|---|---|
| attribute/fortunate | 4f71c51b5315cdd2f179bc3424f7422d39da3ab52c573a0b50335a4766c69335 | 4f71c51b5315cdd2f179bc3424f7422d39da3ab52c573a0b50335a4766c69335 |
| attribute/unbound | 7ed9a36a07cade0b411a748352583e0cf23930f78dfa4c7e47a877612321af63 | 7ed9a36a07cade0b411a748352583e0cf23930f78dfa4c7e47a877612321af63 |
| attribute/winged | cc44f59a4ca45e8d3e3b13e76188b533eeed3faf62dfb522338bf3c3e22f54da | cc44f59a4ca45e8d3e3b13e76188b533eeed3faf62dfb522338bf3c3e22f54da |
| dmg_reduction/blast-forged | 1cd6119273762531c92464f58dcf5ea51b193d565a1d03b1084b44be61ac9dca | 1cd6119273762531c92464f58dcf5ea51b193d565a1d03b1084b44be61ac9dca |
| dmg_reduction/blockading | 3adb57d999b85b2cd766033dbf53f14b7eaf4c78bdebe6514fa4898c9229f3cc | 3adb57d999b85b2cd766033dbf53f14b7eaf4c78bdebe6514fa4898c9229f3cc |
| dmg_reduction/deflective | 533f722971c6b37007b0e09fc16dbeb843e2b2b3e5f0b9c42bd6f243aeb34678 | 533f722971c6b37007b0e09fc16dbeb843e2b2b3e5f0b9c42bd6f243aeb34678 |
| dmg_reduction/feathery | a3397155780915a7841b310a180e4f97cf9b65fd2d0974b56eba490adb4f3533 | a3397155780915a7841b310a180e4f97cf9b65fd2d0974b56eba490adb4f3533 |
| dmg_reduction/grounded | 779d526c74033aa5dc91ed83314f92e3c243177e86c553293d8ace0712894af3 | 779d526c74033aa5dc91ed83314f92e3c243177e86c553293d8ace0712894af3 |
| dmg_reduction/runed | 0d43e5196eccf121288a4f42c27fd0d0a27427a6250fb80eea16578f2796b94b | 0d43e5196eccf121288a4f42c27fd0d0a27427a6250fb80eea16578f2796b94b |
| mob_effect/blinding | b64ac58e05b0388d9a9bbb7e2632c9086cd2b7c1d6fd41dd32b0b7138e99a6ea | b64ac58e05b0388d9a9bbb7e2632c9086cd2b7c1d6fd41dd32b0b7138e99a6ea |
| mob_effect/bolstering | b65c694204994048dc399f5b4bd84e7f0913c3979f74fce6ec3b04b4ed95d4c3 | b65c694204994048dc399f5b4bd84e7f0913c3979f74fce6ec3b04b4ed95d4c3 |
| mob_effect/bursting | 4ef2bbe96b53b267f5726cbdc6a7e8bed656c7aeca593f50a7de7b1609f6ba01 | 4ef2bbe96b53b267f5726cbdc6a7e8bed656c7aeca593f50a7de7b1609f6ba01 |
| mob_effect/nimble | 974e17528182e1151adc8508a55a018d420fe7ba859a95a95e3f8a8436a052ee | 974e17528182e1151adc8508a55a018d420fe7ba859a95a95e3f8a8436a052ee |
| mob_effect/revitalizing | 9c6681c7cc18d1141b5c2704a14d1f9e133ca7aa8bde6411c276f4c8035a0643 | 9c6681c7cc18d1141b5c2704a14d1f9e133ca7aa8bde6411c276f4c8035a0643 |
| dev/shadowsoffire/apotheosis/affix/effect/DamageReductionAffix.class | cb7d3a780ba0b80be18dd2fed81a46d907571a18e9a688a45d4b634a85512de6 | cb7d3a780ba0b80be18dd2fed81a46d907571a18e9a688a45d4b634a85512de6 |
| dev/shadowsoffire/apotheosis/affix/effect/DamageReductionAffix$DamageType.class | 45dcda402a85d42b6ad55b63f7929be7d1432b3620416f0e132d1619ba8db5b7 | 45dcda402a85d42b6ad55b63f7929be7d1432b3620416f0e132d1619ba8db5b7 |
| dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.class | 3c6cc692ec9b5d519e1abbcf4fd3752cbf40566ec204e7509c5257f32f59d668 | 3c6cc692ec9b5d519e1abbcf4fd3752cbf40566ec204e7509c5257f32f59d668 |
| dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix$EffectData.class | e41fb5e80360b61672726d70e275be62213b0a91971f540cca1a884613ac7dbd | e41fb5e80360b61672726d70e275be62213b0a91971f540cca1a884613ac7dbd |
| dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix$Target.class | cb30acce81733b251e656a15f19bde72e05f9521c3a0d119d8c065f705ff996f | cb30acce81733b251e656a15f19bde72e05f9521c3a0d119d8c065f705ff996f |
| dev/shadowsoffire/apotheosis/mixin/EnchantmentHelperMixin.class | ab8d3cb5d34c38cb169cd2a88863cb1b2b78bacd72a4d13724538494ea59154e | ab8d3cb5d34c38cb169cd2a88863cb1b2b78bacd72a4d13724538494ea59154e |
| dev/shadowsoffire/apotheosis/mixin/DamageSourceMixin.class | 3392e48b0bba9640f162ccf17c63747bd7bac165c8000f445a658e219f2208b5 | 3392e48b0bba9640f162ccf17c63747bd7bac165c8000f445a658e219f2208b5 |

## Cadeia comum — aquisição, nível, autoridade

Reusar o produtor demonstrado no dossiê diferencial: LootController seleciona categoria/raridade/peso positivo e exclusões bilaterais; nível inicial nextFloat, persistido [0,2], Builder.upgrade usa Float.max; Malice altera nível e produtor de sorteio, sem mudar magnitude. AffixHelper.getAffixesImpl filtra stack, holders e elegibilidade; componentes AFFIXES/RARITY persistem na stack. Placebo 9.9.4 StepFunction.get usa min+int(N*(L+0.5/N))*step; N=round((max-min)/step), float. Default step 0.01F confirmado pelo codec lambda$static$1. getInt(L) executa get(L) e f2i. Valores constantes são constantes. Não há clamp próprio em L=1. As tabelas históricas continuam aplicáveis para os 14 JSONs iguais. Afixos de atributo usam o grupo de slot físico; outros callbacks percorrem getAllSlots (mãos + armor/body armor), não exigem o slot corporal correspondente. Equipamento inválido é filtrado pela categoria, não pela posição nesse callback.

## Redução de dano — seis afixos

AdventureEvents.onDamage(LivingIncomingDamageEvent) anotado LOW: (0–46) aplica attachment DAMAGE_REDUCTIONS se presente; (46–159) percorre vítima.getAllSlots, SocketedGems.onHurt e AffixInstance.onHurt (148), encadeando saída; (159–165) setAmount. Host LivingEntity.hurt chama CommonHooks.onEntityIncomingDamage (81), retorna false se cancelado, usa DamageContainer.newDamage (125) e depois onDamageBlock (159), actuallyHurt posteriormente processa armadura, resistência/proteção e absorção. CommonHooks posta evento e retorna isCanceled. Não afirmar que listener vê dano original ou final, nem que outro handler não possa alterar resultado.

DamageReductionAffix.canApplyTo (0–50) rejeita NONE e exige categoria (ou conjunto vazio) e raridade. onHurt (0–58) retorna D sem redução quando BYPASSES_INVULNERABILITY, BYPASSES_ENCHANTMENTS ou filtro de tipo falha. Caso contrário D*(1-r), getTrueLevel resolve mapa raridade e StepFunction.get(L); sem clamp explícito r na função. Dois redutores de .10 aplicados a D=20 resultam 16.2 nessa etapa, não 16. DamageReductions.applyReductions itera mapa de reduções efetivas e multiplica para cada tipo correspondente; não atribuir os gates dos afixos à attachment automaticamente. Sem RNG de proc, owner novo, fonte de dano nova, custo, duração, alcance, alvo externo ou cooldown próprio. Exclusões são de seleção, não garantem exclusividade entre peças. Tipo é predicado DamageSource.is, não nome do item/ataque. DamageSourceMixin.apoth_isSourceInExtraTags testa Set.contains(tag) e pode retornar true para tag extra exata, sem expansão recursiva. Recursos stock de tags são entradas, não uma lista exaustiva da instalação após datapacks. minecraft:bypasses_enchantments inclui sonic_boom no host e execute no Apotheosis; bypasses_invulnerability inclui out_of_world e generic_kill no host. Redução não muda tipo nem atribuição.

## Pós-ataque — cinco afixos de efeitos

EnchantmentHelperMixin.apoth_doPostAttackEffectsWithItemSource injeta TAIL; primeiro callbacks do atacante, depois vítima LivingEntity (148–255), getAllSlots, gemas e afixos, AffixInstance.doPostHurt (246). Host EnchantmentHelper.doPostAttackEffects delega ao helper WithItemSource com arma do responsável vivo ou null. Callsite Player.attack para alvo principal (1187), sweep secundário (895), Mob.doHurtTarget (173), AbstractArrow.onHitEntity (391). Não é assinatura universal de qualquer dano ambiental/DOT/spell; não há teste próprio de dano final positivo no callback. MobEffectAffix.canApplyTo exige categoria types e raridade. doPostHurt (0–71) HURT_SELF usa vítima, HURT_ATTACKER usa DamageSource.getEntity se LivingEntity (não direct entity). applyEffect (0–37) retorna em cliente ou cooldown ativo; EffectData.build cria MobEffectInstance com getInt(duration/amp) (0–24). JSONs não declaram stack_on_reapply, codec default false; stacking_limit default 255 não utilizado. Rota 181–195 chama addEffect(instance) e ignora retorno; se cooldown !=0, startCooldown (196–209), inclusive addEffect rejeitado. Sem source explícito, addEffect(instance) chama overload com null. Host addEffect verifica CommonHooks.canMobEffectBeApplied antes de inserir, publica Added, usa MobEffectInstance.update para efeito existente. Amplificador zero-based e limitado no host, não soma níveis por peça; efeito mais potente substitui/oculta, igual pode estender duração, mais fraco longo pode ficar oculto. Estado active_effects persistido; tickEffects chama tick, Expired pode cancelar remoção, tick restaura hiddenEffect quando duração zero. Não presumir aceitação/sucesso físico. Cooldown por receptor + ID do afixo, não por item: AbilityCooldowns.applyCDR lê atributo vivo, B>0 -> max(1,round(B*(1-CDR))) (na faixa relevante), B<=0 preservado; tracker inclusivo last+B>=now, restante max(0,last+B-now). AA 2.11.0 startCooldown/clear chama setData, attachment COOLDOWNS codec + sync + copyOnDeath; usar contrato Timekeeping atual. Sem mana, RNG adicional, projétil, área, distância ou custo de cast próprios.

## Consumidores por objeto

- **[attribute/fortunate](affixes/armor/attribute/fortunate.md)** — LUCK ADD_VALUE, base 0, faixa declarada [-1024,1024]. Player.getLuck lê atributo (0–8). GenContext.forPlayerAtPos usa getLuck; forLoot usa LootContext.getLuck se findPlayer encontra Player (THIS_ENTITY, ATTACKING_ENTITY, DIRECT_ATTACKING_ENTITY, LAST_DAMAGE_PLAYER), senão null. AffixLootModifier.doApply gate de pattern e nextFloat<=chance separado da escolha ponderada. Peso de afixo = w+round(luck*q), só positivo elegível. Host LootPool.addRandomItems calcula rolls + floor(bonusRolls*luck), depois sorteia proporcionalmente ao peso positivo; EntryBase.getWeight = max(0,floor(w+q*luck)), diferente de Apotheosis. LivingEntity.dropFromLootTable (82–114) fornece sorte do último jogador atacante quando flag booleana e player presentes. FishingHook.retrieve (129–162) passa THIS_ENTITY=hook, ATTACKING_ENTITY=owner e luck do hook + sorte viva do Player; ItemFishedEvent pode cancelar. Não aumenta todo drop, XP, dano ou chance absoluta; depende de contexto/tabela.

- **[attribute/unbound](affixes/armor/attribute/unbound.md)** — CREATIVE_FLIGHT BooleanAttribute default false, sync, sanitizeValue retorna 0 para NaN/valor<=0, 1 para positivo. ADD_VALUE +1 constante; Mythic, Pinnacle com peso base 1 qualidade .2; exclusão bilateral com Winged na seleção. IPlayerExtension.mayFly retorna abilities.mayfly OR atributo>0. ServerGamePacketListenerImpl.handlePlayerAbilities (0–44) assegura thread e grava flying = intenção && mayFly; ServerPlayer.doTick (472–501) desliga flying e chama onUpdateAbilities se perde permissão. LocalPlayer.aiStep consulta mayFly. Não inicia voo automaticamente, não retira permissão de game mode, não concede voo de élitro. Alvo Player; sem distância, custo, duração em ticks ou projétil próprios.

- **[attribute/winged](affixes/armor/attribute/winged.md)** — ELYTRA_FLIGHT BooleanAttribute default false, sync (AA ALObjects.Attributes.lambda$static$20). ADD_VALUE +1 constante Epic/Mythic, CHEST. Exclusão bilateral com Unbound via definição deste. IItemExtensionMixin.canElytraFly e elytraFlightTick retornam atributo efetivo>0, sem solicitação de desgaste no corpo default; IItemStackExtension delega ao Item correspondente, sobrescritas podem ignorar default. AttributeEvents.affixModifiers adiciona ADD_VALUE +1 a ElytraItem sem entrada existente desse atributo. Player.tryToStartFallFlying (0–54) exige fora do chão, não em fallFlying, fora d’água, sem levitação, stack CHEST.canElytraFly; startFallFlying grava flag 7. ServerGamePacketListenerImpl.handlePlayerCommand chama tentativa e stopFallFlying se falha. LivingEntity.updateFallFlying (0–91) exige flag, fora do chão, não passageiro, sem levitação, CHEST.canElytraFly e elytraFlightTick, atualiza flag no servidor. Não garante voo sem item nem ausência de desgaste em sobrescritas; não é voo criativo, propulsão ou cast.

- **[dmg_reduction/blast-forged](affixes/armor/dmg_reduction/blast-forged.md)** — EXPLOSION -> DamageSource.is(DamageTypeTags.IS_EXPLOSION), tag minecraft:is_explosion inclui fireworks, explosion, player_explosion, bad_respawn_point no recurso host. Reduz dano corrente da vítima, não força, raio, destruição ou efeitos indiretos da explosão.

- **[dmg_reduction/blockading](affixes/armor/dmg_reduction/blockading.md)** — PHYSICAL -> AttributesUtil.isPhysicalDamage: exige neoforge:is_physical e ausência de apothic_attributes:is_non_physical. Stock inclui ataques, flecha, queda e outros; AA acrescenta current_hp_damage, exclusões magic, poison, wither, fire, explosion, lightning, freezing. O nome não implica bloquear com escudo. Tags extras da instância não são expandidas recursivamente pelo mixin, portanto adicionar magic à fonte não prova que se tornou não física. Exclusão bilateral com Runed via definição deste.

- **[dmg_reduction/deflective](affixes/armor/dmg_reduction/deflective.md)** — PROJECTILE -> DamageSource.is(DamageTypeTags.IS_PROJECTILE), tag stock contém arrow, trident, mob_projectile, unattributed_fireball, fireball, wither_skull, thrown, wind_charge. Não testa entidade direta nem reflete ou destrói projéteis.

- **[dmg_reduction/feathery](affixes/armor/dmg_reduction/feathery.md)** — FALL -> DamageSource.is(DamageTypeTags.IS_FALL), tag stock contém fall e stalagmite. Não altera distância, gravidade ou velocidade de queda; não é proteção universal contra colisões.

- **[dmg_reduction/grounded](affixes/armor/dmg_reduction/grounded.md)** — LIGHTNING -> DamageSource.is(DamageTypeTags.IS_LIGHTNING), tag stock contém lightning_bolt. Não impede criação de raios, fogo, transformação de entidades ou efeitos indiretos.

- **[dmg_reduction/runed](affixes/armor/dmg_reduction/runed.md)** — MAGIC -> DamageSource.is(NeoForge Tags.DamageTypes.IS_MAGIC). Tag stock NeoForge inclui magic, indirect_magic, thorns, dragon_breath, poison/wither e compat forge:is_magic opcional; AA adiciona detonation/fire_damage/cold_damage; Apotheosis adiciona psychic. Não equivale à classificação de toda magia/spell de terceiros. Exclusão bilateral com Blockading na seleção.

- **[mob_effect/blinding](affixes/armor/mob_effect/blinding.md)** — HURT_ATTACKER: DamageSource.getEntity deve ser LivingEntity; sem responsável vivo não há tentativa nem cooldown. Aplica minecraft:blindness com A=0, não projétil direto. Host Player.attack (303–309) exclui ramo de crítico quando BLINDNESS; LocalPlayer.canStartSprinting (28–35) impede iniciar sprint; FogRenderer.BlindnessFogFunction.setupFog usa F=5 para infinita ou lerp(min(1,duration/20),distância,5), sky start 0/end .8F, demais start .25F/end F. Efeito visual não equivale a bloquear toda IA, targeting ou dano. Cooldown pertence ao atacante que recebe o efeito, inclusive seu CDR.

- **[mob_effect/bolstering](affixes/armor/mob_effect/bolstering.md)** — HURT_SELF: minecraft:resistance no portador, não retroage ao ataque que disparou post-hurt. LivingEntity.getDamageAfterMagicAbsorb (0–73) retorna antes para BYPASSES_EFFECTS; resistência não aplicada para BYPASSES_RESISTANCE; com A zero-based, D_res=max(0,D*(25-5*(A+1))/25), redução positiva registrada em DamageContainer.MOB_EFFECTS (74–111). É etapa antes da proteção, não dano final; não equivale a invulnerabilidade. CD do receptor.

- **[mob_effect/bursting](affixes/armor/mob_effect/bursting.md)** — HURT_SELF: apothic_attributes:vitality, Epic/Mythic, duração 200 ticks. VitalityEffect construtor (16–35) registra HEALING_RECEIVED ADD_VALUE +0.2 com ID bursting_vitality; MobEffect.AttributeTemplate.create(A) sem curva usa amount*(A+1). A=0/1/2 implica +0.2/+0.4/+0.6; AttributeEvents.heal HIGH multiplica cura solicitada pelo atributo efetivo (base 1), cancela <=0. Não cura por si nem aumenta cura de todo caster; interage com Spiritual e demais modificadores. Exclusão bilateral com Revitalizing.

- **[mob_effect/nimble](affixes/armor/mob_effect/nimble.md)** — HURT_SELF: minecraft:speed; MobEffects inicializa MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL de 0.20000000298023224; AttributeTemplate.create(A) sem curva multiplica por (A+1). A=0/1/2/4 implica +20/40/60/100% nominal como modificador (não velocidade terminal). Player.getSpeed e LivingEntity movimento usam atributo vivo; toggles Steadfast/Unhurried podem limitar bônus em getAttributeValue. CD do portador, não novo sprint ou teleporte.

- **[mob_effect/revitalizing](affixes/armor/mob_effect/revitalizing.md)** — HURT_SELF: minecraft:instant_health, duração 1 tick, não heal síncrono do ataque. InstantenousMobEffect.shouldApplyEffectTickThisTick exige duração>=1; MobEffectInstance.tick chama applyEffectTick e decrementa; HealOrHarmMobEffect.applyEffectTick compara isHarm=false e LivingEntity.isInvertedHealAndHarm (tag INVERTED_HEALING_AND_HARM). Normal heal(max(4<<A,0)); invertido hurt(damageSources.magic(),6<<A), sem source explícito do afixo. A=0/1/2 cura nominal 4/8/16 ou dano 6/12/24 HP. Cura passa por LivingHealEvent e HEALING_RECEIVED, vida máxima; dano segue pipeline existente. Não ressurreição; exclusão bilateral com Bursting.

## Evidências reproduzíveis — membros atuais

| Artefato | Membro | SHA-256 |
|---|---|---|
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/AdventureEvents.class | 84868ffac4ba49da394351b87680964750d5e6ef5c0c6aadc88552871b4711c8 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/AffixInstance.class | e714a31e278877225d722ba4746e1d2bf441e0c64d6948b1c8c3a7a6bc22baf2 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/DamageReductionAffix.class | cb7d3a780ba0b80be18dd2fed81a46d907571a18e9a688a45d4b634a85512de6 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/DamageReductionAffix$DamageType.class | 45dcda402a85d42b6ad55b63f7929be7d1432b3620416f0e132d1619ba8db5b7 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/attachments/DamageReductions.class | 89c4b94c9c8e9de462ee9eb288973b024254106a176d5a3d25bb325d3f9d24a7 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/mixin/DamageSourceMixin.class | 3392e48b0bba9640f162ccf17c63747bd7bac165c8000f445a658e219f2208b5 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/mixin/EnchantmentHelperMixin.class | ab8d3cb5d34c38cb169cd2a88863cb1b2b78bacd72a4d13724538494ea59154e |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.class | 3c6cc692ec9b5d519e1abbcf4fd3752cbf40566ec204e7509c5257f32f59d668 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix$EffectData.class | e41fb5e80360b61672726d70e275be62213b0a91971f540cca1a884613ac7dbd |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix$Target.class | cb30acce81733b251e656a15f19bde72e05f9521c3a0d119d8c065f705ff996f |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/tiers/GenContext.class | 2449dd4d8d8596462d8876a2aca9776498f9a973904a5ac9c593a516dbbebbec |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/loot/modifiers/AffixLootModifier.class | 11ca646ec967c6e11c10e90c2d5b7dd5f7dd46a118e310f1588c71c29812d160 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/tiers/TieredWeights$Weight.class | 6ae77c342f20fa62d4d10c8d4bac88023164911cd4bf2e67b41b714755889812 |
| Apotheosis-1.21.1-8.9.0.jar | dev/shadowsoffire/apotheosis/loot/LootController.class | d63c4df6d0548d2d6a6ce78f3a41e51b0351a2cd8bc80bfcb165d432a7968983 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/util/AttributesUtil.class | 1a88e5ecd7b5a028f078c3286a47a69309f79cd5baa2f8960d5fa4315d84ac27 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALObjects$Tags.class | a7deb09a28206e1ae05852b440a164a3ca85df8135abf55bd0bb5817dfe4eef4 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALObjects$Attributes.class | 9ae7ecd5454d1fb4e92619e39766b71aed37f4a39984f29e6ea36a2352ba03d8 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALObjects$MobEffects.class | 61ba27f120cd4a9ef6ba317817fc211e5a61c842442b78a3829fcd80b6dad543 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/ALObjects$Attachments.class | 563d21a2608bfa1a87729deaf483f4550a2b8bc251412387beb252873feab9c5 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/AbilityCooldowns.class | 82ede5afc8e115573fcbd1c1202db8805f9dec8bff6828299aef9c8ee85aa710 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/api/CooldownTracker.class | db0953cf89d9765ba760d3146932d0f7135121329f764a8217d742d2188a23e5 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.class | 5ebb4273ed9297716790b82bc542cc6d9a97765168ad91110f75ad7801405738 |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/mixin/IItemExtensionMixin.class | bdd1b5d9078b3fa156edecc8cf348ebde8bba38a4c4d0c026e096296a7d89eef |
| ApothicAttributes-1.21.1-2.11.0.jar | dev/shadowsoffire/apothic_attributes/mob_effect/VitalityEffect.class | 5d17feeb625b5f54f8749e9a6733c932f764216ee7b4ba8d52058fea4d0dd554 |
| Placebo-1.21.1-9.9.4.jar | dev/shadowsoffire/placebo/util/StepFunction.class | 63f4461328c9b39ae1636e7b5a847150a3e8e0b716867f8401a1a25f76419bae |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/LivingEntity.class | 52130dfb8dc4b5c48ec1ef12bf19b40ff29f6e38fc25b02b94202553f75ce5f4 |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/player/Player.class | 277a886c7267e82baa4378282e3c892f16338c0a6a779f1cf361a0af7d7b09fd |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/Mob.class | d1595b3090248ca3999579b3c6e1ff2554a99e7814a61654c976ba01cde5994d |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/projectile/AbstractArrow.class | 2cc85f8cb1bacba5c59c462c636f7bfad754db859253b75900a55f9888acccef |
| neoforge-21.1.250-client.jar | net/minecraft/world/entity/projectile/FishingHook.class | b93c0944050f752c916a603b24c4457ca286277b247d55472d4eecb3fe0e0205 |
| neoforge-21.1.250-client.jar | net/minecraft/server/network/ServerGamePacketListenerImpl.class | f8193992da15902eadb8a77681b1d9ee4ab3bed175ab7029d46061fa6486ba15 |
| neoforge-21.1.250-client.jar | net/minecraft/server/level/ServerPlayer.class | ec7c90a8b6a771cfd53b5038f377a72314b9efbf2301ed1ce540723b7d19c6d2 |
| neoforge-21.1.250-client.jar | net/minecraft/client/player/LocalPlayer.class | eb654ae20e435ef1433eafcf208d43b3844b92925fdf1080c33bad117d19f038 |
| neoforge-21.1.250-client.jar | net/minecraft/client/renderer/FogRenderer$BlindnessFogFunction.class | 12514aaa4550b0ceb685a54969380268843a42b6a85be53e08a5622d2e4a158d |
| neoforge-21.1.250-client.jar | net/minecraft/world/level/storage/loot/LootPool.class | 7ae64112967a84b0e2a75d4f689b074286ac83d80a3a44a2d8430a7bda8a3a9e |
| client-1.21.1-20240808.144430-srg.jar | net/minecraft/world/level/storage/loot/entries/LootPoolSingletonContainer$EntryBase.class | 30b84eceb97b27348db199eb1c59f6585a2a8a7d2e5b6f1ad9173613b2f51cf9 |
| neoforge-21.1.250-client.jar | net/minecraft/world/item/enchantment/EnchantmentHelper.class | b5da85025991eb5d1c0cd361c1d76a12756768506236e571c2e0a3b550a771bb |
| client-1.21.1-20240808.144430-srg.jar | net/minecraft/world/effect/MobEffects.class | b807b3b49d22d6a390477a08e46c8682ba36e335863b3824b0373c622977463e |
| neoforge-21.1.250-client.jar | net/minecraft/world/effect/MobEffectInstance.class | a4336ebb7e30be8538b2f93f23f3d69e74c8e35e6b0a051e1bef705bd7a9695f |
| neoforge-21.1.250-client.jar | net/minecraft/world/effect/MobEffect$AttributeTemplate.class | d9e9bc459ba868521e44bab06091a584648ed656ee8ee9d5daa81941fbb8217a |
| client-1.21.1-20240808.144430-srg.jar | net/minecraft/world/effect/HealOrHarmMobEffect.class | a38f824731436cefa983c7f1201e3e69bb63d443b823f46e602a7787ffa9abce |
| client-1.21.1-20240808.144430-srg.jar | net/minecraft/world/effect/InstantenousMobEffect.class | 75f964ee04b8dcf4c9c4f45d83e3cd6f5b7bce12b93eecc6e78a330aa0093b9f |
| neoforge-21.1.250-client.jar | net/minecraft/world/damagesource/DamageSource.class | 6fed4e35eed364877b7cb4601045235d06f29c738b58a616b0bb98520b5f660f |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/CommonHooks.class | 86c8a56c77fff474bf4fe90f0354ad32698f018b5e19dc52a2725ee5ff96c73e |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/NeoForgeMod.class | 98dc057e7bc44f959c9b8587e4f978230385a31ac20e8aa73a6991b279f874c4 |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/BooleanAttribute.class | f00596b791a300f0302f6df4603bf032e64562ae74ef8969bd8b923d1f758ec9 |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/extensions/IPlayerExtension.class | cf9a0189f55ed7684a8e54252fd6e3317e83660928a1c3e9833ce456bb65808f |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/common/extensions/IItemStackExtension.class | 244993a9cd1a5e99507c88a0a8e1d65b6ef997d44bd73ab696a510ccf2d0397e |
| neoforge-21.1.250-universal.jar | net/neoforged/neoforge/event/entity/living/LivingIncomingDamageEvent.class | 0f13dcd0307f561141a4f1883c1cad2d345efbad52953396a50ef8baba626d87 |
| neoforge-21.1.250-universal.jar | data/neoforge/tags/damage_type/is_magic.json | 1ef792a67f861fa13a153548c41771724c1eaaedf718c335ac187f64c78a9ba9 |
| neoforge-21.1.250-universal.jar | data/neoforge/tags/damage_type/is_physical.json | e8d3d042edb18caecc148db86d2745cf27dd560316a676df53d8579dec6e8536 |
| client-1.21.1-20240808.144430-extra.jar | data/minecraft/tags/damage_type/bypasses_effects.json | aa7f7a28e9270171ff5939f92735b62470a044df97a1cdbf59267df27adba9fa |
| client-1.21.1-20240808.144430-extra.jar | data/minecraft/tags/damage_type/bypasses_enchantments.json | 8556d17ef9ce85cf3932403d0df5da2bc125b45fdb2c41e299f105277d99a5ea |
| client-1.21.1-20240808.144430-extra.jar | data/minecraft/tags/damage_type/bypasses_invulnerability.json | e78cd5e04998bfe22c960a1dbbca24ae3ed9aed51cdbe3e1c457ece00a1c4034 |
| client-1.21.1-20240808.144430-extra.jar | data/minecraft/tags/damage_type/bypasses_resistance.json | e78cd5e04998bfe22c960a1dbbca24ae3ed9aed51cdbe3e1c457ece00a1c4034 |
| client-1.21.1-20240808.144430-extra.jar | data/minecraft/tags/damage_type/is_explosion.json | 7aadfb7c6e63bf3d74c0cd9fa2906971bcd2ba386d2e81f0a9f16fa5cec9fbcc |
| client-1.21.1-20240808.144430-extra.jar | data/minecraft/tags/damage_type/is_fall.json | bae8f0078f932b9ea0d5279d7812bfb00e946f3e44c78559a9a2bd9c01fa1de3 |
| client-1.21.1-20240808.144430-extra.jar | data/minecraft/tags/damage_type/is_fire.json | 4e455d4829b18cd542565e52ddc2441c7845a0d4336ad685147b04c17427e8d5 |
| client-1.21.1-20240808.144430-extra.jar | data/minecraft/tags/damage_type/is_freezing.json | 278fd620f4f04c17181f8aeb4a5fe6f27fd71e147db756c79d82a57cb30373f2 |
| client-1.21.1-20240808.144430-extra.jar | data/minecraft/tags/damage_type/is_lightning.json | ad22ce7dca46c79c2a2174cfa2f968d5af98209eb995b233710314bb77d34dac |
| client-1.21.1-20240808.144430-extra.jar | data/minecraft/tags/damage_type/is_projectile.json | a76cfe58ccd00ceef56d4f947f6bb9f39fd4869ce5555b8729e6392a77ee72d6 |
| ApothicAttributes-1.21.1-2.11.0.jar | data/apothic_attributes/tags/damage_type/is_non_physical.json | 4e2977f0b3986fe2eff0f32ae4454b6bd05d7a3ead7a2bcff9e92c1057ed0250 |
| ApothicAttributes-1.21.1-2.11.0.jar | data/neoforge/tags/damage_type/is_magic.json | 3a003b8a5b6ed8f9fa92b973876fc70d0f36c0a1c97264cf1e4ca2cb4250113b |
| ApothicAttributes-1.21.1-2.11.0.jar | data/neoforge/tags/damage_type/is_physical.json | c565a675dc3ec3a6d40372cd4c47c8d8535646d91a043e7261560ec034baea26 |
| Apotheosis-1.21.1-8.9.0.jar | data/minecraft/tags/damage_type/bypasses_effects.json | f6c7f83d3b07b5df1b049e0f101d3c4f6b574ebfd49ea1dd1565c58e4d44f391 |
| Apotheosis-1.21.1-8.9.0.jar | data/minecraft/tags/damage_type/bypasses_enchantments.json | f6c7f83d3b07b5df1b049e0f101d3c4f6b574ebfd49ea1dd1565c58e4d44f391 |
| Apotheosis-1.21.1-8.9.0.jar | data/neoforge/tags/damage_type/is_magic.json | 00b54cd48355d6cf7f3fbbab54fc0cca6672894f31a6039b02d1214000891e5d |

Reproduzir com os JARs SHA-exatos: zipfile.ZipFile.read para comparar JSON parseado e SHA-256 de membros; javap -p -c nas classes/métodos citados e javap -v -p em AdventureEvents, EnchantmentHelperMixin, DamageSourceMixin e DamageReductionAffix.DamageType para SubscribeEvent/Inject/BootstrapMethods. Host classpath patch client, universal, SRG nesta ordem; extra fornece recursos stock vanilla. Prova de declaração e rota estática, não execução de mixins, datapack efetivo ou QA física. NO_MUTATION / fail-closed / NOT_VERIFIED / NOT_TESTED.
