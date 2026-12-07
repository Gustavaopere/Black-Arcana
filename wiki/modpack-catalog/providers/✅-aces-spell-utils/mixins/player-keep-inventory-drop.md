# PlayerMixin — cancelamento de drop de equipamentos — Ace's Spell Utils 1.2.7.2

**Mixin source:** `net.acetheeldritchking.aces_spell_utils.mixins.server.PlayerMixin` · **Target:** Player · **Estado:** ✅ contrato técnico estático source-pinned; QA e hooks não homologados.

## Mixin registration e ponto de injeção

- [`src/main/resources/aces_spell_utils.mixins.json`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/resources/aces_spell_utils.mixins.json): `required:true`, `defaultRequire:1`, `compatibilityLevel:JAVA_17`, `minVersion:0.8` e exatos dois mixins `server.LivingEntityMixin` / `server.PlayerMixin`; `client:[]`. A exigência `required` não demonstra por si execução bem-sucedida no host.
- [`PlayerMixin.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/mixins/server/PlayerMixin.java) — implementação da release pinada.
- **Operação exata:** `@Mixin(Player.class)` injeta na cabeça de `Player.dropEquipment` com `cancellable=true`. Dentro do método, usa `Object player=this`, só age se `player instanceof ServerPlayer` e `serverPlayer.getData(ASAttachmentRegistry.KEEP_INV_ON_DEATH.get())` verdadeiro; então chama `CallbackInfo.cancel()`. Com attachment ausente/falso e em outros sides, não cancela nessa condição.

## Causalidade, targeting e risco de conflito

Player ServerPlayer durante death/equipment drop; não confere invulnerabilidade, resurrection/cast ou novo feitiço.

**Riscos e não duplicação:** Coopera com `AcesSpellUtilsServerEvents` em `LivingDeathEvent`, `LivingExperienceDropEvent`, `DropRulesEvent` e `PlayerEvent.Clone`. O campo de attachment usa `Codec.BOOL`, `copyOnDeath()` e remoção no Clone; ordem exata do host pode causar duplicação/perda se outro sistema repetir a cópia/drop. Testar keepInventory gamerule, Curios, XP, offhand/armor, death/relog e ciclo de clone.

Este mixin altera comportamento de entidade que pertence ao provider/vanilla, não é spell, nem `AbstractSpell` registrado na Ace. Mana/cooldown/range/AoE/duração de magia/projétil não são parâmetros da injeção. O Black Arcana não deve instalar substituto sem contrato real, nem o RPG Skill Tree interceptar morte/iframes para procs a partir de observação indireta.

## Proveniência, aceitação e status

Fonte `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`, `mod_version=1.2.7.2-1.21.1`. Modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca` anotado, source→classfile sem prova; source build usa Iron's `3.16.2`, pack `3.16.4`. **QA:** inspeção do mixins.json no JAR, injection target/method mappings no NeoForge 21.1.x exato, multiplayer/dedicated server, ordem de eventos e interação com Epic Fight/Curios e demais mods que alteram morte/iframes. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutation=NO_MUTATION`. +0 magias próprias.

## Contrato técnico estático — revisão 05/12/2026

- **Identidade:** PlayerMixin @Mixin(Player.class); configuração aces_spell_utils.mixins.json declarada em [[mixins]] no template NeoForge.
- **Causalidade e consumidor:** @Inject(method="dropEquipment", at=@At("HEAD"), cancellable=true), assinatura callback dropEquipment(CallbackInfo):void; ci.cancel() exclusivamente se this instanceof ServerPlayer e getData(KEEP_INV_ON_DEATH.get()) true.
- **Parâmetros:** Mixin required=true, defaultRequire=1, JAVA_17 declarado, minVersion 0.8; consta da lista mixins comum, client vazia; package server não é side guard automático.
- **Targeting:** Recebedor Player; apenas ServerPlayer com flag verdadeira cancela a execução do método alvo. Outros casos prosseguem pelo host.
- **Custos:** N/A mana, cooldown, cast, dano, área e charges; cancela rotina de drop, não evento autônomo de magia.
- **Estado e autoria:** Flag é produzida no death handler e usada também por XP/Curios/Clone; mixin não altera a flag, não copia itens ou XP, nem decide sozinho ordem de drops.
- **Integração:** Registrar a injeção nativa como evidência, sem instalar outra ou homologar intervenção. Confirmar target transformado e ordem real no loader antes de qualquer integração mutadora. `NO_MUTATION`, fail-closed.
- **Reprodução:** fontes oficiais da revisão `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`: [PlayerMixin.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/mixins/server/PlayerMixin.java), [ASAttachmentRegistry.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASAttachmentRegistry.java), [aces_spell_utils.mixins.json](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/resources/aces_spell_utils.mixins.json), [neoforge.mods.toml](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/templates/META-INF/neoforge.mods.toml), [AcesSpellUtilsServerEvents.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java). SHA-256 dos arquivos confrontados com [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Minecraft 1.21.1 / NeoForge 21.1.250 (modlist #001) / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be` conforme [proveniência existente](../EVIDENCE-AND-PROVENANCE.md). Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY; sem alegar equivalência binária, transformação física do mixin, ordem efetiva de eventos ou QA. `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`.
