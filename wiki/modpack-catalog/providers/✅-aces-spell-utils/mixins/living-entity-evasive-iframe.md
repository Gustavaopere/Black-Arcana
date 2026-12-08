# LivingEntityMixin — iframes e atributo evasive — Ace's Spell Utils 1.2.7.2

**Mixin source:** `net.acetheeldritchking.aces_spell_utils.mixins.server.LivingEntityMixin` · **Target:** LivingEntity · **Estado:** ✅ contrato técnico estático source-pinned; QA e hooks não homologados.

## Mixin registration e ponto de injeção

- [`src/main/resources/aces_spell_utils.mixins.json`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/resources/aces_spell_utils.mixins.json): `required:true`, `defaultRequire:1`, `compatibilityLevel:JAVA_17`, `minVersion:0.8` e exatos dois mixins `server.LivingEntityMixin` / `server.PlayerMixin`; `client:[]`. A exigência `required` não demonstra por si execução bem-sucedida no host.
- [`LivingEntityMixin.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/mixins/server/LivingEntityMixin.java) — implementação da release pinada.
- **Operação exata:** `@Mixin(LivingEntity.class)` injeta, com `@At(value="FIELD", target="Lnet/minecraft/world/entity/LivingEntity;invulnerableTime:I", opcode=Opcodes.PUTFIELD, shift=At.Shift.AFTER)`, nos métodos `hurt(DamageSource,float)` e `handleDamageEvent(DamageSource)`. Ambos executam `asu$applyEvasiveAttributeIframeTicks()`, cujo cálculo observado é `int bonusTicks=(int)entity.getAttributeValue(ASAttributeRegistry.EVASIVE)`, seguido de `entity.invulnerableTime += bonusTicks`.

## Causalidade, targeting e risco de conflito

Entidade LivingEntity quando os pontos de escrita são atingidos. Não é rolagem de esquiva, cast, seleção de alvo, projétil ou bônus de dano.

**Riscos e não duplicação:** Há também `AcesSpellUtilsServerEvents.evasiveEvent(LivingIncomingDamageEvent)` que altera ticks de invulnerabilidade pelo mesmo atributo. Não supor soma exata ou dupla aplicação em toda ocorrência; hooks são sensíveis à ordem/eventos e exigem JAR+host testados. O source não adiciona clamp neste método do mixin, apesar de bounds do registro do atributo. Não adicionar terceiro modificador de iframe.

Este mixin altera comportamento de entidade que pertence ao provider/vanilla, não é spell, nem `AbstractSpell` registrado na Ace. Mana/cooldown/range/AoE/duração de magia/projétil não são parâmetros da injeção. O Black Arcana não deve instalar substituto sem contrato real, nem o RPG Skill Tree interceptar morte/iframes para procs a partir de observação indireta.

## Proveniência, aceitação e status

Fonte `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`, `mod_version=1.2.7.2-1.21.1`. Modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca` anotado, source→classfile sem prova; source build usa Iron's `3.16.2`, pack `3.16.4`. **QA:** inspeção do mixins.json no JAR, injection target/method mappings no NeoForge 21.1.x exato, multiplayer/dedicated server, ordem de eventos e interação com Epic Fight/Curios e demais mods que alteram morte/iframes. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutation=NO_MUTATION`. +0 magias próprias.

## Contrato técnico estático — revisão 05/12/2026

- **Identidade:** LivingEntityMixin @Mixin(LivingEntity.class), declarado em aces_spell_utils.mixins.json pelo template NeoForge.
- **Causalidade e consumidor:** Injeções hurt(DamageSource,float,CallbackInfoReturnable<Boolean>) e handleDamageEvent(DamageSource,CallbackInfo) depois de PUTFIELD LivingEntity.invulnerableTime:I, sem ordinal. Ambas chamam asu$applyEvasiveAttributeIframeTicks():void.
- **Parâmetros:** B=(int)entity.getAttributeValue(ASAttributeRegistry.EVASIVE); invulnerableTime += B, em int, sem clamp ou guarda local de atributo positivo. Não é chance de esquiva.
- **Targeting:** LivingEntity receptora da escrita do campo no método transformado; não seleciona atacante, projétil ou vítima nova.
- **Custos:** Sem mana, cooldown de spell ou charge; altera ticks de invulnerabilidade existentes. Sem duração autônoma de efeito mágico.
- **Estado e autoria:** Operação sobre campo em memória da entidade; o próprio mixin não salva NBT, sincroniza ou define estado de perk. A configuração é lista mixins comum, não guardada por lado no corpo. evasiveEvent também chama setInvulnerabilityTicks(T*int(attr)); quantidade de callsites atingidos e composição global permanecem pendentes na ficha do atributo.
- **Integração:** Certifica somente operação declarada da injeção nativa, não a fórmula efetiva conjunta de Evasive. Não homologar hook, nova injeção ou terceiro alterador de iframe. `NO_MUTATION`, fail-closed.
- **Reprodução:** fontes oficiais da revisão `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`: [LivingEntityMixin.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/mixins/server/LivingEntityMixin.java), [AcesSpellUtilsServerEvents.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java), [aces_spell_utils.mixins.json](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/resources/aces_spell_utils.mixins.json), [neoforge.mods.toml](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/templates/META-INF/neoforge.mods.toml). SHA-256 dos arquivos confrontados com [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Minecraft 1.21.1 / NeoForge 21.1.250 (modlist #001) / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be` conforme [proveniência existente](../EVIDENCE-AND-PROVENANCE.md). Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY; sem alegar equivalência binária, transformação física do mixin, ordem efetiva de eventos ou QA. `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`.
