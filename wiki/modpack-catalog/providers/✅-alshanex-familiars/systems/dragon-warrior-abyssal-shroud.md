# Dragon Warrior Abyssal Shroud

**⚠️ Contrato técnico estático parcial — Alshanex Familiars 5.1.**

## Identidade e proveniência

Passiva defensiva própria da entidade `alshanex_familiars:dragon_warrior_pet`, classe `net.alshanex.alshanex_familiars.entity.DragonWarriorPetEntity`, SHA-256 de classe `0caee62f1146c91db9519150cbfc700c4d9d1072c9c85df92b5d8b1b52404c97`. Não é o Echoing Strikes, Protective Swap, regeneração nem a magia Abyssal Shroud do Iron's. Minecraft 1.21.1, NeoForge 21.1.250 declarado, Java 21; publisher CF 9681347, `alshanex_familiars-1.21.1_v5.1.jar`, SHA-1 `063a3422929d55ff2d96f5a3b4822ef3d933ac8e`, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. FamiliarsLib 2.1 e Iron's 3.16.4 são as dependências pinadas no replay; identidade instalada não verificada.

## Ativação e parâmetros

O override `hasEffect(Lnet/minecraft/core/Holder;)Z`, Code SHA-256 `52bd2c61dcfd2fca542367e419f02abf2783b55068e37486f1aa75b3dd8a7f5d`, compara o holder com ABYSSAL_SHROUD @1–9. Para essa identidade, lê o RNG da própria entidade e sorteia um novo nextFloat @12–21. Retorna true se o valor promovido a double for <=0,2d (@22–34), false caso contrário. Magnitude nominal de 20% **por consulta**, não uma probabilidade garantida por golpe; a discretização de nextFloat e as chamadas múltiplas não equivalem a uma carga persistente. Não consulta a instância de efeito real nesse ramo nem usa nível de magia, duração, mana, cooldown, custo, dono ou equipamento. Para SLOW_FALLING retorna true constante; outros holders delegam à classe base. A propriedade de movimento aéreo é documentada na [ficha de identidade e equipamento](../items/dragon-warrior-trinket.md), sem criar outro cast.

## Consumidores comprovados — Iron's 3.16.4

Classe `io.redspace.ironsspellbooks.player.ServerPlayerEvents`, SHA-256 `06bfa4980ac3ec0c6d147d897514c4c289a1619be37ef510b30551e1f4310af8`; metadados EventBusSubscriber e SubscribeEvent comprovados no mesmo replay.

- `onLivingIncomingDamage(Lnet/neoforged/neoforge/event/entity/living/LivingIncomingDamageEvent;)V`, Code SHA-256 `64d4493ee1f3a2b18e07872f02b8ed2150b3b0a51d79685adff147d1b7d46265`: ramo vítima ServerPlayer ou IMagicEntity (@65–79), Fireward Ring e Evasion precedem o teste Abyssal Shroud. Quando Evasion é consultado como presente, sua falha salta para @182, não tenta Abyssal Shroud. Caso Evasion ausente, @155–162 chama hasEffect(ABYSSAL_SHROUD); true chama AbyssalShroudEffect.doEffect(vítima,source) @170; somente retorno true solicita setCanceled(true) @178. Há rota anterior de Ice Tomb.
- `onProjectileImpact(Lnet/neoforged/neoforge/event/entity/ProjectileImpactEvent;)V`, Code SHA-256 `a52a3992fe1e7243f0237db82b63bc607a2decdbddbe87bef000f429a8b7b4f6`: exige EntityHitResult e alvo IMagicEntity ou Player @2–36; Evasion precede Abyssal Shroud (falha de Evasion também encerra). @84–91 consulta holder; true constrói DamageSource.indirectMagic(projétil,owner) @94–110, chama doEffect @113 e cancela impacto somente se true @121. Não somar mecanicamente chances de impacto e dano: eventos são etapas distintas e o cancelamento anterior pode impedir a posterior.

O alvo é o próprio familiar que recebe dano/impacto. A prova do filtro de classe IMagicEntity por toda a cadeia de herança e o corpo exato de doEffect permanecem pendentes. Não prometer invulnerabilidade, teleporte aceito, redução de dano universal nem contabilizar 20% por impacto final.

## Evidência auxiliar de fonte do host

A fonte nominal 3.16.4 em [AbyssalShroudEffect.java, commit 3d6165c75f374e2924016201699f4aa1f573baea](https://github.com/iron431/irons-spells-n-spellbooks/blob/3d6165c75f374e2924016201699f4aa1f573baea/src/main/java/io/redspace/ironsspellbooks/effect/AbyssalShroudEffect.java) (blob 79e8314813955fb7d70b94cbdeabd14bb8f0bcbf) descreve gate de servidor, exclusão de BYPASS_EVASION, queda e BYPASSES_INVULNERABILITY, busca de posição livre e eventual teleporte, desmontagem, feedback sonoro e rotação. A equivalência desse corpo ao JAR pinado ainda não foi demonstrada; parâmetros de deslocamento e sucesso não são certificados com base exclusiva nessa fonte. O recurso binário `data/irons_spellbooks/tags/damage_type/bypass_evasion.json`, SHA-256 `fab305f35e3c52bcdb0f7adfce163cb72bcea8fdefca3a37232836d6ad233187`, está no replay. Nova sonda delimitada a AbyssalShroudEffect, Utils.moveToRelativeGroundLevel e hierarquia IMagicEntity.

## Interoperabilidade, estado e validação

Pontos observáveis: override hasEffect (RNG consumido na consulta), eventos do host e retorno do consumidor. Ler o estado para UI/perk não é necessariamente uma operação neutra: uma consulta adicional pode consumir RNG. Não implementar nova rolagem, cancelamento, teleporte, carga, NBT ou Mastery. O override não grava MobEffectInstance nem estado próprio de duração; nenhum efeito persistente novo é demonstrado. O host mantém autoridade de eventos e world safety futuro não é presumido. `NO_MUTATION`, fail-closed, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.

[Replay 48102643856/job 147605795650](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48102643856/job/147605795650) SUCCESS, HEAD `0615c9d2843d852aa81716762d738752a1a76e5a`; 72/72 workflows aprovados naquele HEAD. Reproduzir com o auditor existente `python3 docs/qa/alshanex_51_switcheroo.py --alshanex alshanex.jar --irons irons.jar --familiarslib familiarslib.jar --verify`, publishers pinados; localizar ALSHANEX_51_NEXT e EVENT_METADATA pelos hashes acima. Falta somente confirmar as duas fronteiras materiais do host e a geometria da busca de solo, sem auditar o motor inteiro.
