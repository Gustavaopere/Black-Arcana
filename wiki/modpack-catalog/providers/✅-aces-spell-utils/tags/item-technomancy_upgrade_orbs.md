# technomancy_upgrade_orbs — Ace's Spell Utils 1.2.7.2

**Registry associado:** `minecraft:item` · **tag:** `aces_spell_utils:technomancy_upgrade_orbs` · **símbolo:** `ASTags.TECHNOMANCY_UPGRADE_ORB` · **estado:** ✅ contrato declarativo estático source-pinned; membership runtime não certificado.

## Contrato e consumers

- [`ASTags.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/ASTags.java) declara a tag no registry correto. Contrato de unificação de upgrade orbs Technomancy.
- **Membros do source:** Sem membros/receitas definidos nas fontes do provider.
- Nenhuma lista de membros da tag de item foi comprovada em `data/aces_spell_utils/tags/item/` nessa fonte.
- **Limites:** não é receita, magia, ação autônoma, evento de cast nem entidade nova. Mana, cooldown, range, targets, duration, projectile dimensions e dano não são declarados nesta tag. O registry de item não é registry de spell.
- **Integração:** consultar a tag pela API real do provider/host; sem inventar mutador nem pipeline Black Arcana, sem atribuir Mastery por pertinência à tag.

## Validação

Source `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`; JAR catalogado `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, sem bytecode parity. `build.gradle` depende de Iron's `3.16.2`, modpack usa `3.16.4`. Confirmar carregamento das tags, membros, datapacks e consumers em servidor dedicado. `physical_qa=NOT_TESTED`; `mutating_hook=NOT_VERIFIED`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutation=NO_MUTATION`.

## Contrato técnico certificado — declaração e fronteiras

- **Produtor:** `ASTags.TECHNOMANCY_UPGRADE_ORB`, `TagKey<Item>` criado via `ItemTags.create` com identificador `aces_spell_utils:technomancy_upgrade_orbs`, namespace do mod.
- **Consumidor e causalidade:** ASTags.TECHNOMANCY_UPGRADE_ORB declara a tag de unificação de orbes de upgrade para addons. A declaração não executa receita, consumo, upgrade ou transação; nenhum consumidor adicional é certificado aqui.
- **Valores e parâmetros:** identidade e registry fixados pelo código; ausência de `data/aces_spell_utils/tags/item/` na árvore source inventariada. Não equivale a tag vazia no modpack: addons e datapacks podem fornecer membros no reload. Nenhum valor de dano, alcance, alvo, área, duração, mana ou cooldown pertence a este objeto.
- **Estado, autoria e persistência:** declaração de chave estática; associação de itens pertence ao sistema de tags do registry/datapack. Sem estado de caster, ownership de efeito, NBT, transação ou mutação própria. Não inferir semântica de desbloqueio ou Mastery por membership.
- **Interoperabilidade:** consulta de membership pela chave real no registry de itens; alterações de tags por datapack são externas ao contrato, e nenhum hook mutador de perks é verificado. `NO_MUTATION`, `fail-closed`.
- **Reprodução:** confrontar `src/main/java/net/acetheeldritchking/aces_spell_utils/utils/ASTags.java` na revisão `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac` com o manifesto source; conferir constante, path, registry e ausência dos recursos de membership próprios. SHA-256 dos dois arquivos source confrontados nesta tranche. SHA-256 do JAR publicado (proveniência anterior): `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be`. Modlist atual: Iron's 3.16.4, build Ace 3.16.2; sem homologação de linkage, conteúdo runtime ou equivalência binária nova.
