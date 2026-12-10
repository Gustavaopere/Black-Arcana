# Affix Breaker Mob Effect Sculky

**Estado:** ✅ contrato técnico estático certificado — perfil e consumidor final de fonte comprovados. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Identidade e versão

Apothic Compats 0.2.4.2, mod ID apothic_compats, Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. JAR apothic_compats-0.2.4.2.jar, CF 8483936, SHA-1 `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`. Apotheosis 8.8.0 declarado; build original addon 8.6.0. Regular e ancient têm IDs de dados distintos e são agrupados por perfil funcional sem presumir equivalência ou ativação.

## `apothic_compats:breaker/mob_effect/sculky`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/breaker/mob_effect/sculky.json), blob `cc1247e47ba46d34e72cc58f6c5f695b04c10c8f`.
- Codec `apotheosis:mob_effect`; condições `[{"type":"neoforge:mod_loaded","modid":"deeperdarker"}]`.
- Categorias de item: `["apotheosis:breaker"]`; definição: `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Efeito `deeperdarker:sculk_affinity`; gatilho/alvo `break_self`; stacking true; teto de amplificador 3 (zero-based).

| Raridade | Duração (ticks) | Amplificador | CD (ticks) |
|---|---|---|---|
| apotheosis:uncommon | 80–120; step 20 | 0 (constante) | 80 |
| apotheosis:rare | 80–160; step 20 | 0 (constante) | 80 |
| apotheosis:epic | 120–200; step 20 | 0 (constante) | 80 |
| apotheosis:mythic | 160–240; step 20 | 0–1; step 0.125 | 80 |

## `apothic_compats:breaker/mob_effect/ancient/sculky`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/breaker/mob_effect/ancient/sculky.json), blob `5eca29bc0a3a207bbb519be5e399d61193464c34`.
- Codec `apotheosis:mob_effect`; condições `[{"type":"neoforge:mod_loaded","modid":"deeperdarker"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Categorias de item: `["apotheosis:breaker"]`; definição: `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Efeito `deeperdarker:sculk_affinity`; gatilho/alvo `break_self`; stacking true; teto de amplificador 3 (zero-based).

| Raridade | Duração (ticks) | Amplificador | CD (ticks) |
|---|---|---|---|
| ancientreforging:ancient | 200–280; step 20 | 1–2; step 0.125 | 80 |

## Comportamento, targeting e parâmetros

[MobEffectAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java), blob `52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf`: canApplyTo requer tipo elegível (ou conjunto vazio) e raridade presente. onBlockBreak(AffixInstance,Player,LevelAccessor,BlockPos,BlockState) para BREAK_SELF seleciona o jogador que quebra o bloco. applyEffect(LivingEntity,LootRarity,float) rejeita cliente e CD ativo por entidade e ID do affix. Se efeito existente e stacking=true, duração=max(atual,calculada), amplificador=min(3, atual+1+calculado), mantém ambient/visible, atualiza instância e dispara callbacks do efeito; senão solicita addEffect. CD 80t = 4s a 20TPS; não presumir que addEffect foi aceito. Não confundir amplificador 3 com nível III: zero-based = IV. Duração e amplificador são StepFunction.getInt(L).

L é nível interno da instância de affix, não XP. StepFunction e parâmetros de raridade são autoridade Placebo/Apotheosis; valores constantes/intervalos e passos explicitados acima. Passos omitidos dependem do codec stock; não inferir valor final de dano/atributo/efeito sem consumidor específico.

## Custos, estado e interoperabilidade

Sem mana, charges ou cast próprio. Cooldown pertence ao alvo do efeito por ID de affix; não duplicar proc nem estado de CD. Custos nativos de equipamento/ataque/quebra continuam aplicáveis. Persistência de affix/raridade/nível pertence ao item e ao host. Ponto de leitura: instância, categoria, atributo/efeito e parâmetros. Sem hook homologado; não alterar runtime ou criar duplicata de recurso. Ancient exige ancientreforging e mod-alvo; não presumir presença. Fonte e blobs reproduzíveis via git show no commit fixado. Sem identidade binária ou QA física; falta cadeia material do status do host correspondente, incluindo condições e efeitos downstream, antes de certificação.

## Cadeia final — Deeper and Darker 1.4.1

Fonte oficial KyaniteMods/DeeperAndDarker@f7ba235d078411a1165a8cac184adfe0ccc8cebe, tag v1.4.1; modlist declarada 1.4.1. [Auditoria de reprodução do target](../✅-deeper-and-darker/SOURCE-1.4.1-REPRO-AUDIT.md) comprova correspondência de versão e baseline publisher, mas documenta divergência física do JAR local; não inferir identidade binária. Recorte certificado é o contrato estático do addon com consumidor de fonte pinada, não a execução do repack físico.

- src/main/java/com/kyanite/deeperdarker/content/DDEffects.java (a93f78a1332b7a5b357b6e90347541be9b451b3b): SCULK_AFFINITY = efeito beneficial registrado sculk_affinity em namespace deeperdarker, DDMobEffect herda MobEffect e não sobrescreve efeito por tick ou modificador de atributo. Amplificador não é consultado pelo consumidor mostrado abaixo.
- src/main/java/com/kyanite/deeperdarker/mixin/VibrationListenerMixin.java (672e2950da7de8f688439e923d1fdecaa764c75f): inject HEAD cancelável em VibrationSystem.Listener.handleGameEvent(ServerLevel,Holder<GameEvent>,GameEvent.Context,Vec3,CallbackInfoReturnable<Boolean>): se context.sourceEntity() é LivingEntity e hasEffect(SCULK_AFFINITY), retorna false. Impede processamento da vibração nessa rota; não elimina todo GameEvent, não impede dano, som ou agressão geral. Outros gates independentes: tag SCULK da entidade e peças chest/feet DAMPENS_VIBRATIONS com tags de evento correspondentes. WardenMixin.java (e1b1fa51559915881871bbe05e57de84a9bdf96e) canTargetEntity cancela para LivingEntity tag SCULK, não consulta SCULK_AFFINITY; não afirmar imunidade total ao Warden. Config mixin src/main/resources/deeperdarker.mixins.json blob 1ecfce61fead43094b75c7eb3d564475cf70f9bf.
- Apotheosis AdventureEvents.java (a932667f501bca3827cf58e25b01936e66f60093), blockBreak(BreakEvent): stack mainhand do jogador, gems antes de AffixHelper.streamAffixes, onBlockBreak do affix. Não é cast, nem garantia de destruição consumada; outro listener pode cancelar quebra. AffixInstance delega; MobEffectAffix BREAK_SELF aplica ao jogador. [Cooldown compartilhado](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md) detalha CDR receptor, registro por ID, limite inclusivo e persistência. Amp stacking altera estado/duração mas não intensifica a condição booleana hasEffect demonstrada. Não estender a eventos sem source LivingEntity ou a outros consumidores desconhecidos.

Authority: Apotheosis é dono da emissão/proc e dados do affix; Deeper and Darker governa filtro de vibração; efeito e cooldown têm lifecycle nativo. Preservar a mesma cadeia, sem duplicar supressão de evento ou alterar entidade/tag. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
