# Anti-Mana Arrow · dissipação

**Item com projétil mágico** · `apprenticecodex:anti_mana_arrow`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** Encaminha antimagia ao atingir escudos de Iron’s ou após ferir uma invocação elegível.

## Ativação e consumidores

`AntiManaArrowItem.createArrow` cria a entidade com atirador vivo. `asProjectile` também permite origem por posição e pickup ALLOWED. `AntiManaArrowEntity.onHitEntity` reconhece `AbstractShieldEntity` ou sua parte com esse pai. No servidor reproduz áudio, chama `onAntiMagic` e descarta a flecha sem passar pelo impacto comum. Nas demais colisões delega à superclasse. `doPostHurtEffects` chama o processamento herdado e no servidor encaminha antimagia a `IMagicSummon` atingido.

## Parâmetros e custos

As duas fábricas copiam uma unidade. `isInfinite` retorna falso. Velocidade, dano-base de impacto e consumo final ficam na origem e no host. Não há chance adicional, área, consumo de mana ou cooldown locais na dissipação. A reação do receptor pode variar.

## Autoria e ciclo de vida

`resolveOwnerMagicData` usa os dados do dono vivo ou `new MagicData(true)` sem ele. O pickup padrão é o item original. A perda de dono não autoriza inventar crédito de jogador. O callback não garante morte, dispel efetivo ou queda de loot.

## Contrato de integração

O ponto real é o receptor de antimagia. Uma perk de dissipação requer confirmar a transição do receptor no servidor, sem duplicar crédito por parte e pai. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[AntiManaArrowEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/antimanaarrow/AntiManaArrowEntity.java) · `c13c0d769cf429fb` · [AntiManaArrowItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/antimanaarrow/AntiManaArrowItem.java) · `65417ff04b26216e`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.antimanaarrow.AntiManaArrowEntity`

**NÃO VERIFICADO em jogo.** Comparar parte de escudo, invocação imune ao impacto, entidade comum e projétil sem jogador.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
