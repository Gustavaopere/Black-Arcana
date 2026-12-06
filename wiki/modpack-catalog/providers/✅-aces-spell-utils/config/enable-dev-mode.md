# Enable Dev mode — config comum de Ace's Spell Utils 1.2.7.2

**TOML key exata:** `Enable Dev mode` · **field runtime:** `AcesSpellUtilsConfig.devMode` · **default:** `false` · **config type:** `COMMON` · **Estado:** ✅ contrato estático source-pinned; hook e QA não homologados.

## Registro, carregamento e efeito

- [`AcesSpellUtilsConfig.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/AcesSpellUtilsConfig.java) usa `ModConfigSpec.Builder.define` (bool ou double), cria `SPEC` e atualiza field a partir de `ModConfigEvent` no método `onLoad`.
- [`AcesSpellUtils.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/AcesSpellUtils.java) registra configuração `COMMON` em arquivo `aces_spell_utils-common.toml`.
- **Consumidor:** Logs de debug de handlers Ace. **Semântica:** Ativa caminhos de logging de diagnóstico. Não há concessão de buffs, dano, novas magias, mana ou hook de gameplay demonstrado por esta flag.
- **Pontos críticos:** Logs potencialmente expõem estado detalhado de dano/mana; avaliar volume, performance e privacidade antes de configurar.

## API, escopo e QA

É uma **opção de configuração**, não feitiço nem registry de atributo. Não possui mana, cooldown, range, área, duração, projetil nem efeito autônomo. Outros handlers/entidades podem definir os recursos reais. Não criar mirror de lógica ou pipeline de mana/cast no Black Arcana.

Fonte `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; JAR anotado `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca` não inspecionado; Iron's source dependency 3.16.2 versus pack 3.16.4. Config atual e side/lifecycle no modpack devem ser medidos. `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutation=NO_MUTATION`.

## Contrato técnico estático — revisão 05/12/2026

- **Identidade e parâmetros de registro:** AcesSpellUtilsConfig.DEV_MODE BooleanValue; chave Enable Dev mode; campo estático boolean devMode; arquivo aces_spell_utils-common.toml, COMMON.
- **Causalidade e consumidor:** Builder.define com default false; AcesSpellUtils registra SPEC no ModContainer; onLoad(ModConfigEvent) copia DEV_MODE.get() ao campo. Nos consumidores de combate observados, devMode controla chamadas LOGGER.debug, não a condição de dano, heal, setMana ou drop.
- **Cálculo:** Boolean false/true; não é escala numérica. O logger e a configuração externa determinam emissão/visibilidade efetiva dos logs; não garante nível DEBUG.
- **Targeting:** Escopo de configuração comum, sem seleção de caster, alvo, raio ou projétil; logs relatam estados dos eventos nativos.
- **Custos:** N/A mana, cooldown, duração de spell ou charges; flag não executa proc ou bônus por si.
- **Estado e autoria:** Campo estático atualizado por evento de config, persistência via arquivo de configuração do host; valor efetivo instalado não lido. registerExamplesInDev() consulta FMLEnvironment.production independentemente desta flag.
- **Integração:** Observar flag e branches de logging; não habilitar por perk, nem deduzir efeitos de gameplay ou modo de desenvolvimento do loader. `NO_MUTATION`, fail-closed.
- **Reprodução:** fontes oficiais da revisão `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`: [AcesSpellUtilsConfig.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/AcesSpellUtilsConfig.java), [AcesSpellUtils.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/AcesSpellUtils.java), [AcesSpellUtilsServerEvents.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java). SHA-256 dos arquivos confrontados com [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Minecraft 1.21.1 / NeoForge / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be` conforme [proveniência existente](../EVIDENCE-AND-PROVENANCE.md). Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY; Iron's instalado 3.16.4 versus build Ace 3.16.2; não inferir equivalência binária, linkage ou QA. `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`.
