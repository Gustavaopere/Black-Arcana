# Impactos elegíveis para joias

**Tag de dano e adaptação condicional** · `apprenticecodex:triggers_irons_jewelry_projectile_hit`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Permite tratar certos danos mágicos instantâneos como impactos de projéteis na avaliação do Iron’s Gems ’n Jewelry 2.0.2 (#340).

## Ativação e consumidores

`IronsJewelryProjectileHitMixin` modifica o teste de tipo Projectile em `JewelryBonusEvents.onLivingDamaged` para o evento `LivingIncomingDamageEvent`. O helper `isProjectileHit(boolean,DamageSource)` usa o resultado original OU a presença da fonte na tag. Precisa que a integração esteja carregada e a injeção tenha sido aplicada. Preserva os outros testes e a escolha de alvo do bônus externo.

## Parâmetros e custos

Os 20 tipos fornecidos são `breaching_enemy`, `bullet_stream`, `quick_arms`, `silent_assassin`, `tiro_volley`, `lethal_assault`, `dual_acrobat`, `commence_fire`, `shock`, `arcane_blast`, `catch_flame`, `catch_flame_penetrate`, `psychic_drive_gauntlets`, `psychic_drive_gauntlets_magic`, `mana_force_release_device`, `spell_reaper_scythe_rebound`, `spell_reaper_scythe_throw`, `spell_reaper_scythe_throw_magic`, `spell_reaper_scythe_throw_continuous`, `spell_reaper_scythe_throw_continuous_magic`. Namespace `apprenticecodex`. Recarga de dados pode mudar o conjunto. Chance, alcance, dano adicional, gasto e cooldown próprios são N/A nesta classificação.

## Autoria e ciclo de vida

A consulta usa o DamageSource do evento, sem trocar a entidade direta ou o autor. Um resultado verdadeiro não cria projétil nem garante que uma joia atue. Sem armazenamento próprio.

## Contrato de integração

A tag é uma extensão de dados. Para uma perk de impacto, deduplicar pela ocorrência de dano e pelo efeito confirmado, sem somar um segundo acerto pela tag. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[IronsJewelryProjectileHitMixin](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/mixin/IronsJewelryProjectileHitMixin.java) · `df148307ba8b7016` · [IronsJewelryProjectileHitCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/ironsjewelry/IronsJewelryProjectileHitCompat.java) · `97b67cd84592ec58`

- `data/apprenticecodex/tags/damage_type/triggers_irons_jewelry_projectile_hit.json` · SHA-256 `f149f7f9c0c516e62d1a259e6e14fd4955aa852bddf9fee7a2fef20250e99405`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.mixin.IronsJewelryProjectileHitMixin`

**NÃO VERIFICADO em jogo.** Comparar ataque com e sem tag, projétil também marcado e dano cancelado.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
