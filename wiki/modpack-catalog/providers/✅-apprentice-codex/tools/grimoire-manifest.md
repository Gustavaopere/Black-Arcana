# Grimoire Manifest

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:grimoire_manifest` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.grimoire_manifest`. **Interpretação funcional** — Foco portátil que disponibiliza Manifestation Grimoire na roda de magias.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

A implementação de `IPresetSpellContainer.initializeSpellContainer` só atua em stack existente, não vazio e ainda sem `ISpellContainer`. `InitialSpellContainerHelper.setInitialContainer` solicita o registro MANIFESTATION_GRIMOIRE. Se o DeferredHolder estiver desvinculado, a magia for nula, none ou estiver desabilitada, o contêiner é gravado sem a magia. A posse do item não invoca entidade automaticamente.

## Efeitos, custos e parâmetros

Uma posição, índice 0, nível inicial 1, bloqueada. As flags permitem participação na roda e dispensam a exigência de estar equipado pelo contêiner. Stack máximo 1, raridade épica. Custo, área, dano, recarga e duração próprios da inicialização são N/A. O ato de conjurar é do portador por Iron's. Consultar [Manifestation Grimoire](../ender/manifestation-grimoire.md) para a execução e o ciclo da entidade.

## Autoria, estado e sincronização

`ISpellContainer.set` grava uma cópia imutável no componente do stack. Inventário e seleção de Iron's fazem a replicação. A rotina preserva componentes anteriores inclusive vazios, sem vínculo adicional a UUID. Não há sessão de uso paralela criada pelo item.

## Interoperabilidade

Uma perk de nível poderia observar a resolução de SpellData antes do cast. Alterar a inicialização afetaria apenas novos componentes. Mastery uma vez pela magia executada, sem crédito pelo item ou pela entidade auxiliar. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/magicitem/GrimoireManifest.java) · `registry.ItemRegistry.<clinit>` BCI 2109–2120 para `GRIMOIRE_MANIFEST`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.magicitem.GrimoireManifest` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `GrimoireManifest` · `void initializeSpellContainer(ItemStack)` · BCI 0–30

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar registro habilitado e desabilitado, cópia de stack vazio já inicializado e cast pela roda.
