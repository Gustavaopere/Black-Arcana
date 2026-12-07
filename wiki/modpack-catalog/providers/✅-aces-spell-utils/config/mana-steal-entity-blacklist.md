# Mana Steal entity blacklist — config comum de Ace's Spell Utils 1.2.7.2

**TOML key exata:** `Mana Steal entity blacklist` · **field runtime:** `AcesSpellUtilsConfig.manaStealWhitelist` · **default:** `true` · **config type:** `COMMON` · **Estado:** ✅ contrato estático source-pinned delimitado; binário/QA/host não homologados.

## Registro, carregamento e efeito

- [`AcesSpellUtilsConfig.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/AcesSpellUtilsConfig.java) usa `ModConfigSpec.Builder.define` (bool ou double), cria `SPEC` e atualiza field a partir de `ModConfigEvent` no método `onLoad`.
- [`AcesSpellUtils.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/AcesSpellUtils.java) registra configuração `COMMON` em arquivo `aces_spell_utils-common.toml`.
- **Consumidor:** `manaStealEvent(LivingDamageEvent.Post)`. **Semântica:** Igualmente o nome TOML menciona **blacklist**, enquanto o consumo real se comporta como **whitelist** opcional: quando true, requer directEntity numa tag `ASTags.MANA_STEAL_WHITELIST` ou igual ao `ServerPlayer` atacante.
- **Pontos críticos:** Não substituir gate por classe de spell, nem presumir restrição de mana por source.entity; distingue directEntity e entity causador. Testar compatibilidade de tags no pack.

## API, escopo e QA

É uma **opção de configuração**, não feitiço nem registry de atributo. Não possui mana, cooldown, range, área, duração, projetil nem efeito autônomo. Outros handlers/entidades podem definir os recursos reais. Não criar mirror de lógica ou pipeline de mana/cast no Black Arcana.

Fonte `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; JAR anotado `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca` não inspecionado; Iron's source dependency 3.16.2 versus pack 3.16.4. Config atual e side/lifecycle no modpack devem ser medidos. `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutation=NO_MUTATION`.

## Contrato técnico estático — revisão 05/12/2026

- **Identidade:** Ace's Spell Utils / `aces_spell_utils`, Minecraft 1.21.1, NeoForge, Java 21; versão `1.2.7.2-1.21.1`, [modlist ordinal #003](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md), JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`, release [8789930](https://www.curseforge.com/minecraft/mc-mods/aces-spell-utils/files/8789930), SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be` de proveniência conforme [evidência anterior](../EVIDENCE-AND-PROVENANCE.md). Host Iron's #342 3.16.4, dependência efetiva do source Ace 3.16.2; linkage não comprovado.
- **Ativação e consumidor:** AcesSpellUtilsConfig.onLoad(ModConfigEvent):void copia BooleanValue para manaStealWhitelist; modContainer.registerConfig(COMMON,SPEC,"aces_spell_utils-common.toml"). manaStealEvent(LivingDamageEvent.Post) retorna se directEntity nula; se flag true exige directEntity.getType().is(ASTags.MANA_STEAL_WHITELIST) ou directEntity.is(atacante); se false não verifica membership.
- **Parâmetros:** Chave Mana Steal entity blacklist; default true via Builder.define; boolean sem escala. Nome blacklist não muda a condição whitelist.
- **Targeting:** Atacante ServerPlayer, directEntity do DamageSource; vítima é event.getEntity(). Não é filtro de spell ID nem blacklist de vítimas.
- **Custos e efeitos:** N/A mana/cooldown/range/duração próprios da flag; altera elegibilidade do handler, cujos parâmetros são separados.
- **Autoria, estado e persistência:** Estado de configuração COMMON copiado a campo boolean em onLoad, não attachment por caster; valor instalado e ordem de eventos não observados.
- **Interoperabilidade:** Ponto observável campo estático manaStealWhitelist e branch no handler; não alterar config em runtime como perk nem repetir efeito. `NO_MUTATION`, fail-closed.
- **Validação reproduzível:** fontes oficiais relidas no commit `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`: [AcesSpellUtilsConfig.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/AcesSpellUtilsConfig.java), [AcesSpellUtils.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/AcesSpellUtils.java), [AcesSpellUtilsServerEvents.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java). Localizar os símbolos e condições acima; confrontar caminhos e hashes de origem no [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, SHA do JAR como proveniência da release; não se afirma equivalência de corpos binários, configuração/datapack instalado ou host. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
