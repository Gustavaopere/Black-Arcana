# Boss Suffocation Protection

**✅ Contrato técnico estático — imunidade específica ao dano de sufocamento em bloco.**

## Identidade e proveniência

Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte release 7dd7cec26830074f1745529eb8f1f533092733d0, JAR físico anteriormente identificado SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71 / SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist #030 ainda declara 8.8.0; corpo do listener também confirmado na fonte 8.8.0. Nenhuma nova prova binária ou QA física. `AdventureEvents.preventBossSuffocate(EntityInvulnerabilityCheckEvent):void`, listener nativo de Apotheosis. ID de dano host `minecraft:in_wall`; marker NBT persistente `apoth.boss`. Não registra novo efeito, atributo ou tipo de dano.

## Ativação, condições e efeitos

Invader.initBoss escreve boolean true em apoth.boss e a raridade em apoth.boss.rarity. Listener @SubscribeEvent sem prioridade explícita, em EntityInvulnerabilityCheckEvent, exige DamageSource.is(DamageTypes.IN_WALL) e CompoundTag.contains("apoth.boss"), isto é, presença da chave, não leitura boolean. Chave presente com valor false ainda satisfaz este gate. Se ambos verdadeiros, solicita e.setInvulnerable(true). Senão não modifica o resultado. Não cobre drowning, cramming, todos os danos ambientais, ou todo ataque. Nenhuma distância, chance, consumo, cooldown, duração ou caster próprios; proteção passiva enquanto as condições forem satisfeitas.

## Consumidor e autoria

Patch NeoForge Entity.isInvulnerableTo(DamageSource):boolean calcula invulnerabilidade vanilla e devolve CommonHooks.isEntityInvulnerableTo, que posta o evento e lê resultado final. Evento pode ocorrer em ambos os lados; subclasses podem sobrepor a consulta, outros listeners podem alterar o resultado, portanto não garante imunidade fora do caminho. O evento antecede o processamento de dano downstream; não altera D para zero nem cura vida. Alvo é a entidade consultada, sem novo owner de dano. Marker pertence ao persistentData nativo (NeoForgeData); não é status temporário.

## Integração e validação

Consultar tipo de dano e marker, não reproduzir listener nem tornar toda a entidade invulnerável. Authority da consulta permanece host e provider; sem hook mutador homologado. [Dossiê](../EVIDENCE-8.9.0-BOSS-PROTECTION-DESPAWN-CLOUDS.md). PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
