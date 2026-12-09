# Extra Gem Bonus Registry

> **Autoridade ativa — Apotheosis 8.8.0 (modlist #030).** Aplicar o complemento 8.8.0 e a fronteira de Placebo 9.9.2, sem presumir overlays de addons efetivamente carregados. [Reconciliação e consumidores](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, sem nova equivalência binária, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

**✅ Contrato técnico estático — extensão de categorias de bônus de gemas existentes.**

## Identidade e proveniência

Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte release 7dd7cec26830074f1745529eb8f1f533092733d0; JAR previamente identificado SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist publicada ainda declara 8.8.0 (SHA-1 1e4837fcaf24fe73dba1082656736d872690b303). Sem nova prova binária ou instalação atual reconciliada. Registry Placebo `extra_gem_bonuses`, codec default `apotheosis:extra_gem_bonus`; mecanismo de extensão data-driven, não uma nova gema stock. A árvore completa da release não contém entradas de recurso com esse caminho; conteúdo de addons/datapacks efetivos não inspecionado.

## Ativação, parâmetros e comportamento

`ExtraGemBonusRegistry` chama super(logger,"extra_gem_bonuses",true,false): sincronizável, sem subtipos de objeto de topo. Registra codec de record com campos obrigatórios `gem` (holder de GemRegistry) e `bonuses` (lista GemBonus.CODEC). Placebo carrega JSON mediante condições e codec; registro de ExtraGemBonusRegistry precede GemRegistry no bootstrap de Apotheosis. beginReload chama super e recria HashMultimap; onReload chama super, depois agrupa entradas pelo holder da gema. GemRegistry.onReload chama super e, exceto INTEGRATED_CLIENT, percorre cada gema e cada bônus extra desse holder. O reload integrado compartilha objetos já carregados; não reaplica overlay nesse caminho.

`Gem.appendExtraBonus` valida todas as categorias antes de adicionar à lista extra e mapear cada categoria em IdentityHashMap. Sobreposição com qualquer categoria já ocupada (base ou extra anterior) gera IllegalArgumentException; GemRegistry captura Exception por bônus, registra warning e prossegue. Não há substituição ou soma de dois bônus para a mesma categoria; não pressupor ordem estável para conflitos em HashMultimap. Não existe segundo sorteio de bônus ou multiplicador universal. A validação de purezas base de GemRegistry.validateItem percorre os bônus originais e exige pelo menos um suportado para cada pureza >= mínimo; overlay não substitui essa exigência.

## Targeting, efeitos e custos

Alvo do overlay é a definição da gema identificada por holder. Gem.isValidIn: categoria de LootCategory.forItem não NONE, presente em bonusMap, bônus suporta pureza. canApplyTo mantém a restrição unique. GemInstance.socketed eleva pureza ao mínimo da definição se bound; isValid exige holder bound, bônus presente para categoria/pureza e slot != -1. getBonus resolve por categoria e supports(purity); os consumidores de GemInstance despacham ao bônus escolhido, não à lista base. Tooltip combina lista base e extras filtradas por supports. O codec de Gem continua serializando getBonuses (lista original), não o map transitório. Sem custo, dano, cooldown, duração, chance ou cast próprios do overlay: os parâmetros de efeito pertencem ao codec concreto de bônus; custos de socketing continuam no fluxo nativo.

## Integração e validação

Authority registry/loader e resolução de categoria/pureza; não modificar map em runtime, não duplicar bônus em perks nem prometer compatibilidade quando categoria conflita. Extensão documental de datapack; hook mutador externo não homologado. `NO_MUTATION / NOT_VERIFIED / NOT_TESTED`. [Dossiê e reprodução](../EVIDENCE-8.9.0-GEM-OVERLAYS-AND-GENERATION-GATES.md).

## Versão declarada 8.8.0 — contrato estático ativo

Sete blobs iguais no dossiê EVIDENCE-8.9.0-GEM-OVERLAYS-AND-GENERATION-GATES.md; registry e consumidores Placebo 9.9.2 delimitados no dossiê de distribuição/condições; nenhum overlay externo presumido. Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Prova `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; histórico 8.9.0 preservado em `baef61e`. Não promove equivalência binária, hook mutador nem QA física. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
