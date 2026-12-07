# ritual_focus — Ace's Spell Utils 1.2.7.2

**Registry:** `minecraft:item` (tag do tipo item) · **Tag ID exato:** `aces_spell_utils:ritual_focus` · **Constante Java:** `ASTags.RITUAL_FOCUS` · **Estado:** ✅ contrato declarativo estático source-pinned; membership runtime não certificado.

## Fonte e contrato

- [`ASTags.java` da revisão pinada](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/ASTags.java) — declaração de `TagKey`; `mod_version=1.2.7.2-1.21.1`.
- **Uso/semântica do source:** Foco de escola consumido por `ASSchoolRegistry.RITUAL` (`aces_spell_utils:ritual`).
- **Valores conhecidos:** Nenhum datapack de valores para esta tag de item foi encontrado na árvore source pinada; outros mods/datapacks podem fornecer seus membros.
- **Target, range, AoE, projétil, tipo de dano, mana, cooldown e duração:** a tag apenas seleciona membros; não representa spell/cast nem fixa parâmetros de magia.
- **Hook:** consulta de `TagKey` apenas no registry correspondente; não presume consumo, efeito, gate ou implementação no Black Arcana.

## Proveniência, risco e QA

O source público está pinado em `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`. JAR anotado na modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, **sem verificação source→classfile nesta tranche**. O `build.gradle` declara Iron's `3.16.2`, pack informa `3.16.4`. Membership datapack pode mudar com outros mods/pack. **`mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutation=NO_MUTATION`.** Não iniciar casting nem reimplementar transações por leitura de tag.

## Contrato técnico certificado — declaração e fronteiras

- **Produtor:** `ASTags.RITUAL_FOCUS`, `TagKey<Item>` criado via `ItemTags.create` com identificador `aces_spell_utils:ritual_focus`, namespace do mod.
- **Consumidor e causalidade:** ASSchoolRegistry.RITUAL recebe ASTags.RITUAL_FOCUS ao construir a escola; o argumento é TagKey<Item>, não um ItemStack nem uma execução de casting.
- **Valores e parâmetros:** identidade e registry fixados pelo código; ausência de `data/aces_spell_utils/tags/item/` na árvore source inventariada. Não equivale a tag vazia no modpack: addons e datapacks podem fornecer membros no reload. Nenhum valor de dano, alcance, alvo, área, duração, mana ou cooldown pertence a este objeto.
- **Estado, autoria e persistência:** declaração de chave estática; associação de itens pertence ao sistema de tags do registry/datapack. Sem estado de caster, ownership de efeito, NBT, transação ou mutação própria. Não inferir semântica de desbloqueio ou Mastery por membership.
- **Interoperabilidade:** consulta de membership pela chave real no registry de itens; alterações de tags por datapack são externas ao contrato, e nenhum hook mutador de perks é verificado. `NO_MUTATION`, `fail-closed`.
- **Reprodução:** confrontar `src/main/java/net/acetheeldritchking/aces_spell_utils/utils/ASTags.java` e `src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASSchoolRegistry.java` na revisão `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac` com o manifesto source; conferir constante, path, registry e ausência dos recursos de membership próprios. SHA-256 dos dois arquivos source confrontados nesta tranche. SHA-256 do JAR publicado (proveniência anterior): `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. Modlist atual: Iron's 3.16.4, build Ace 3.16.2; sem homologação de linkage, conteúdo runtime ou equivalência binária nova.
