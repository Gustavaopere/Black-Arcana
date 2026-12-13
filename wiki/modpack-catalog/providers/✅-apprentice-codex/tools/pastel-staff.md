# Pastel Staff

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:pastel_staff` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.pastel_staff`. **Interpretação funcional** — O cajado guarda uma cor e uma afinidade e oferece bônus de potência conforme a escola armazenada.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`initializeSpellContainer` só prepara stack sem contêiner. Cria uma posição para a roda e tenta gravar [Palette Shift](../eldritch/palette-shift.md) I travada. A magia é o produtor da alteração. `getDefaultAttributeModifiers` e `PastelStaffAttributeEvent.onItemAttributeModifier` leem a afinidade ao montar atributos. O evento parte dos modificadores padrão, limpa a lista e reinsere os reconstruídos.

## Efeitos, custos e parâmetros

Tier (3, −3), encantabilidade 22. `buildAttributeModifiers` filtra IDs com caminho iniciado por `pastel_staff_affinity_` e a chave `apprenticecodex:pastel_staff_base_spell_power`. Sempre adiciona +0,10 em SPELL_POWER. Com escola e atributo resolvidos por `SchoolRegistry.getSchool` e `MagicTools.resolveSchoolPowerAttribute` adiciona também `amplify_tinted_magic / 100` nesse atributo, padrão 20/100, parâmetro inteiro 0–1000. Ambos em MAINHAND via ADD_MULTIPLIED_BASE. Alvo é o portador. Custo de mana, projétil, alcance, duração e recarga dos modificadores são N/A. O custo de trocar a cor pertence à magia.

## Autoria, estado e sincronização

`DataComponents.CUSTOM_DATA` contém StoneTintColor com máscara RGB de 24 bits (padrão branco) e StoneAffinitySchool como ID textual. O stack preserva os dados e o inventário os replica. Cor isolada não determina potência. Sem ID válido, fica só o bônus geral.

## Interoperabilidade

Uma perk de afinidade em ItemAttributeModifierEvent precisa controlar a ordem de reconstrução para não perder modificadores. Mastery por cast aceito, sem crédito por reaplicar atributo. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/pastelstaff/PastelStaff.java) · `registry.ItemRegistry.<clinit>` BCI 2160–2171 para `PASTEL_STAFF`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.pastelstaff.PastelStaff` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `PastelStaff` · `void initializeSpellContainer(ItemStack)` · BCI 0–52
- `PastelStaff` · `ItemAttributeModifiers buildAttributeModifiers(ItemStack, ItemAttributeModifiers)` · BCI 0–205
- `PastelStaffAttributeEvent` · `void onItemAttributeModifier(ItemAttributeModifierEvent)` · BCI 0–79
- `PastelStaffServerConfig` · `PastelStaffServerConfig define(ModConfigSpec$Builder)` · BCI 0–33

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar troca de mão, escola inválida, dois bônus e outro listener de atributos.
