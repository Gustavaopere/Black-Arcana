# Invisibility Robes

**✅ Contrato técnico estático — Alshanex 5.1.**

## Identidade

`alshanex_familiars:invisibility_curio`, classe `net/alshanex/alshanex_familiars/item/curios/InvisibilityCurio`, SHA-256 `1290a0016df42b1b72f3693df3dae6a4ae7f553e9db7b4beb48fe94306d19a15`; ItemRegistry.<clinit> @320 e factory lambda$static$17. Raridade UNCOMMON, slot ring via SimpleDescriptiveCurio. Publisher e dependências pinados no [dossiê](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Parâmetros e comportamento

Atributo do portador: `MAX_MANA +50 ADD_VALUE`. curioTick chama superclass e em tickCount % 5 == 0 verifica entidade não nula, servidor e CurioUtils.isWearingCurio para o item. Busca entidades em AABB do portador inflada em 20 blocos (não esfera), com predicado AbstractSpellCastingPet cujo summoner resolvido é o portador. Gate por pet: HP ≤ maxHP/4. Solicitação nativa: TRUE_INVISIBILITY, 7 ticks, amplifier 0; flags false,false,true. Receita stock 3 magic_cloth, invisibility_ring e greater_invisibility_elixir. Sem débito de mana no callback; consumidor demonstrado nos complementos abaixo.

## Localizadores e integração

- `<init>(Lnet/minecraft/world/item/Item$Properties;)V` code SHA-256 `0c49f8c266dd3f61e9397be2d203492fbfa028309c48060f838d70532fb52ca6`; offsets 2, 5, 8, 11.
- `handleInvisibility(Ltop/theillusivec4/curios/api/SlotContext;)V` code SHA-256 `c8f7b1dd0ec5fbd605fb4aed615a2eabc3fcb66a66e59eee1aabbbae21a76805`; offsets 1, 6, 10, 13, 16, 19, 23, 26, 29, 34, 37, 40, 45, 48, 52, 55.
- `curioTick(Ltop/theillusivec4/curios/api/SlotContext;Lnet/minecraft/world/item/ItemStack;)V` code SHA-256 `44f8bf9d0d955e5fc8b6713d44c12f6ef29eeaba56bc94877a2c185bee1a1f74`; offsets 3, 7, 10, 13, 14, 15, 20.
- `addInvisibility(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/LivingEntity;)V` code SHA-256 `0a23700041e8f764cf216bac691b113f817a6dcfdaffefec36cbf7c9216a3ddf`; offsets 3, 6, 9, 13, 18, 23, 32, 37, 42, 47, 54, 61, 66, 69, 71, 73, 82, 85, 87, 88, 89, 90, 91, 94, 97, 98.
- `lambda$addInvisibility$0(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;)Z` code SHA-256 `2c0185562cf12f8d4b4ff3e1dfdbaaf782830712d107947c7e26e613a612478a`; offsets 1, 4, 8, 13, 16, 20, 24, 27, 30, 31, 34.

A autoridade de efeitos e atributo pertence ao host. Não atribuir Mastery por tick, equip ou aplicação de efeito sem contrato próprio; não homologar hook. [Replay 47596409251](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754). `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## Consumidor do host e aquisição — evidência complementar

TrueInvisibilityEffect.onEffectAdded usa TargetingConditions.forCombat().ignoreLineOfSight(), seleciona Mob cujo target é o portador do efeito, AABB inflada em 40; limpa target, percorre goals e apaga ATTACK_TARGET do Brain. ServerPlayerEvents.onLivingChangeTarget cancela tentativa de adquirir alvo com TRUE_INVISIBILITY (@86–97). onDealDamage remove efeito do LivingEntity retornado por DamageSource.getEntity, não de qualquer vítima. Reaplicação pelo anel continua condicionada a HP. MAX_MANA +50 entra no limite de regenPlayerMana; não presume aumento imediato de mana atual. Consumidores de render/visibilidade e lambda de stop de goals demonstrados nos complementos abaixo.

Loot stock observado: nenhum resultado nos recursos selecionados; não prova ausência de aquisição. Não inferir ativação de inserts. [Localizadores e recursos](../EXACT-5.1-AUTHORITY-AND-TRINKETS.md). [Replay 47598001080](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47598001080/job/145919430437) success. A lacuna de visibilidade foi resolvida no complemento final.

## Complemento de autoridade — replay 47682325633

`io/redspace/ironsspellbooks/effect/TrueInvisibilityEffect.lambda$onEffectAdded$1(Lnet/minecraft/world/entity/Mob;)V` — class SHA-256 `d791d33ca077b6768f0f057c69b064ad81a1becc8eda956361686f49acd2517e`; code SHA-256 `ccbb49f8dded85fbdf8f71a58e64c3d34ce1dfd1ae4b0c3a2f34b370cc40c2e4`: @2 limpa alvo, @6–17 percorre targetSelector.getAvailableGoals. Binding LambdaMetafactory @12 referencia diretamente net/minecraft/world/entity/ai/goal/WrappedGoal.stop()V (reference_kind 5), e @23–29 apaga memória ATTACK_TARGET. Portanto o efeito limpa o alvo e para goals disponíveis do seletor de alvo, não todos os goals de movimento. O consumidor de visibilidade/render foi demonstrado abaixo; não afirmar transparência visual nem imunidade a todo dano.

[Replay SHA-exato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success; NO_MUTATION; consultar fechamento abaixo.

## Consumidores de visibilidade e renderização — replay 47708945519

`io/redspace/ironsspellbooks/mixin/LivingEntityMixin.irons_spellbooks$updateInvisibilityStatus(Lorg/spongepowered/asm/mixin/injection/callback/CallbackInfo;)V` — classe SHA-256 `67648f3142b8a913bdcf80cc492ee06018ff43df7bcea6cccbdfb033fee50088`; corpo `bb08f4f6137b39b384b48cec24cc489314c1215efae0888466e37be9e3388731`: @1 cast LivingEntity, @6–12 testa TRUE_INVISIBILITY, @16–17 chama setInvisible(true). O método não demonstra por si só a remoção do flag na expiração; segue autoridade do pipeline vanilla/host. `io/redspace/ironsspellbooks/player/ClientPlayerEvents.beforeLivingRender(Lnet/neoforged/neoforge/client/event/RenderLivingEvent$Pre;)V` — classe `48fcffdcde08ac4c64548f295350cc355943023f07e58067bc12bac085f2596a`, corpo `af488163d0655704546eadaa8c4881ec08a91e2b2c3ed57310120e8477858f0b`: @0–8 exige jogador local, @13–24 exige efeito na entidade renderizada, @29–32 exige isInvisibleTo(jogador), @36–37 cancela render. Não é transparência incondicional para todo observador; a visibilidade por equipe/espectador segue o host. [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523). A cadeia de aggro e dano já registrada continua válida. A duração pedida é exata; a aceitação, substituição, expiração e reativação são do host, não um aumento aditivo garantido. QA física e homologação de hook permanecem não realizadas. NO_MUTATION.
