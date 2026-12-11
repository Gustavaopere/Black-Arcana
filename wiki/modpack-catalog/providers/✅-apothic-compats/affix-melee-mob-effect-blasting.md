# Affix Melee Mob Effect Blasting

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade

Apothic Compats 0.2.4.2, apothic_compats-0.2.4.2.jar; SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; Apotheosis 8.8.0, Placebo 9.9.2. Registry apotheosis:affix; regular e ancient são IDs de dados distintos, não casts separados. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be.

## `apothic_compats:melee/mob_effect/blasting`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/melee/mob_effect/blasting.json), blob `e7fe422298ff36f35fde6bb9667a2b2e61418d0f`.
- Codec `apotheosis:mob_effect`, efeito `ars_nouveau:blasting`, target `attack_target`, stacking=true, limite=3.
- Tipos `["apotheosis:melee_weapon","apotheosis:trident"]`, condições `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"}]`, definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração (ticks) | Amplificador zero-based | Cooldown (ticks) |
|---|---|---|---|
| apotheosis:uncommon | 100 | 0 | 80 |
| apotheosis:rare | 100 a 120; step 20 | 0 | 80 |
| apotheosis:epic | 100 a 120; step 20 | 0 | 80 |
| apotheosis:mythic | 100 a 120; step 20 | 0 a 1; step 0.125 | 80 |

## `apothic_compats:melee/mob_effect/ancient/blasting`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/melee/mob_effect/ancient/blasting.json), blob `22f8f57ffedf64a461a0c1eed2ed304b5c44b7bc`.
- Codec `apotheosis:mob_effect`, efeito `ars_nouveau:blasting`, target `attack_target`, stacking=true, limite=3.
- Tipos `["apotheosis:melee_weapon","apotheosis:trident"]`, condições `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração (ticks) | Amplificador zero-based | Cooldown (ticks) |
|---|---|---|---|
| ancientreforging:ancient | 200 a 360; step 20 | 1 a 2; step 0.125 | 80 |

## Causalidade, parâmetros e autoridade

[MobEffectAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/MobEffectAffix.java), blob 52677c0ee3f31f0680a6c777f8ca8a5aaa6fd5bf: canApplyTo exige tipo/categoria (ou conjunto vazio) e raridade presente; doPostAttack(AffixInstance, LivingEntity, Entity):void aplica ATTACK_SELF ao usuário ou ATTACK_TARGET à entidade-alvo se LivingEntity. applyEffect rejeita lado cliente e cooldown ativo por receptor e ID de affix. Se stacking e efeito existente, duração=max(atual,nova), amplificador=min(limite,atual+1+novoAmp); MobEffectInstance.update, callOnEffectUpdated e onEffectStarted. Caso contrário addEffect; se cooldown ≠0 inicia após tentativa, sem testar retorno addEffect. O efeito final e imunidades permanecem com o host. Não há nova chamada de hurt neste produtor. [StepFunction Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: N=round((max−min)/step), magnitude=min+int(N×(L+.5/N))×step, getInt trunca; constante não depende de L; default passo .01. L normal [0,1), persistido até 2. Duração/CD em ticks (20 t/s nominal). Pesos dependem do tier e luck, não probabilidade absoluta.

## Custos, estado e interoperabilidade

Sem cast, mana, charges ou custo próprio; ataque/stack/raridade/nível e cooldown/efeito do receptor pertencem ao host. Pontos observáveis: elegibilidade de categoria, L, parâmetros do efeito, cooldown e resultado da aplicação. Não duplicar proc, custo ou atribuição. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. SHA-1 da release é proveniência, não paridade binária; SHA-256 indisponível. Reproduzir git show das revisões e caminhos indicados.

## Consumidor específico — Ars Nouveau 5.14.0

[ModPotions](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/setup/registry/ModPotions.java), blob 3df824acf97097cd719ff815c203adf2ca8a9887, e [LibPotions](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/lib/LibPotions.java), blob b3bf137188c88e6b84dc91ac9405da9074998761, registram ars_nouveau:blasting como BlastEffect. [BlastEffect](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/potions/BlastEffect.java), blob 39e4b57d204864186f08338bebac649fbf05986e: shouldApplyEffectTickThisTick(duration,amp) retorna duration==1; applyEffectTick chama explode(LivingEntity,int), solicita Level.explode com source null, centro (x,y+1,z), potência 2+amp, fire=false, ExplosionInteraction.NONE. Não é dano fixo, não atribuir explosão ao atacante original nem presumir destruição de blocos; resolução da explosão pertence a Minecraft. Reaplicação pode postergar o tick final e aumentar potência conforme stacking; morte, remoção/dispelling ou outras rotas de consumo podem impedir a explosão final. Busca pinada BlastEffect.explode/BLAST_EFFECT identificou [EffectFlare.onResolveEntity](https://github.com/baileyholl/Ars-Nouveau/blob/a4070672b58183e0a59dd86f3e20ad45dda07d24/src/main/java/com/hollingsworth/arsnouveau/common/spell/effect/EffectFlare.java), blob 2dfa3880dacec828a30d2ad589403b267a543e8d: alvo LivingEntity, ServerLevel e canDamage; após rota de dano e cinders, se tem BLAST_EFFECT lê amp, remove efeito e chama explode(alvo,amp+1), potência 3+amp original. Não precisa esperar duration==1; o efeito removido não executa depois a rota de término. Flare é consumidor externo, não cast disparado pelo affix. Não repetir explosão, não atribuir a autoria do Flare à fonte null da explosão. Outros produtores (comida/pocões) não são novos efeitos do addon. Ars 5.14.0 declarado, ancientreforging ausente; perfil ancient não presumido ativo.

## Dispatch e cooldown efetivo

[Evidência compartilhada](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): pipeline de pós-ataque do host, todos slots do usuário, janela nativa de invulnerabilidade, fórmula CDR do receptor, comparação inclusiva, persistência por entidade/ID e limites de autoridade. Certificação PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY.
