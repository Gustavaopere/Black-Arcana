# Salvaging allthemodium allthemodium tools

**Estado:** ⚠️ condicionado — target não localizado na modlist declarada; receita comprovada na fonte, sem certificado individual.

## Identidade e proveniência

- Provider Apothic Compats 0.2.4.2, mod ID `apothic_compats`; Minecraft 1.21.1, NeoForge 21.1.250, Java 21.
- Recipe ID `apothic_compats:salvaging/allthemodium/allthemodium_tools`, tipo `apotheosis:salvaging`; [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/recipe/salvaging/allthemodium/allthemodium_tools.json), blob `5a69fb97eca6ccd55499ad28fc6d1e9d5dd8c669`.
- Condição `neoforge:mod_loaded`: `allthemodium`. Target sem versão instalada comprovada; não presumir registro de seus itens. Modlist pinada em [evidência compartilhada](EVIDENCE-AND-PROVENANCE.md).

## Dados e execução

- Inputs alternativos (um item por processamento): `allthemodium:allthemodium_axe`, `allthemodium:allthemodium_pickaxe`, `allthemodium:allthemodium_shovel`, `allthemodium:allthemodium_sword`, `allthemodium:allthemodium_hoe`.
- Output: `allthemodium:allthemodium_ingot`, stack base count 1, min_count=1, max_count=2.
- Host Apotheosis 8.8.0: `SalvagingRecipe.matches(SingleRecipeInput,Level)` testa ingredient; `SalvagingMenu.findMatch(Level,ItemStack)` consulta todas as receitas correspondentes. `getSalvageCounts(OutputData,ItemStack)`: lower=1; upper=2 se não damageable ou maxDmg<=0; senão max(1, Math.round(2*(maxDmg-damage)/maxDmg)), divisão inteira antes de round. `getSalvageCount` sorteia nextInt(lower,upper+1). Outras receitas podem acrescentar resultados.
- Custo: consome uma unidade no fluxo aceito, inclusive quando rendimento sorteado zero. Menu 12 entradas (max 1) e seis saídas; tile entrada virtual 0, saídas 1..6, precheck de capacidade e RNG mesmo em simulate. Não é cast, não tem mana/cooldown/dano/target entidade; output guardado pelo host, não pelo addon.

## Interoperabilidade e limites

Contrato do consumidor, assinaturas, blobs, persistência e comandos de reprodução: [EVIDENCE-SALVAGING-0.2.4.2.md](EVIDENCE-SALVAGING-0.2.4.2.md). Ponto observável: recipe ID, match, cálculo e saída; não duplicar RNG ou consumo. Nenhum hook mutador homologado; NO_MUTATION, fail-closed. Não certificar sem confirmar target/registry e sua versão pertinente. Sem QA física, sem SHA-256 do JAR, sem comprovação de carregamento/ordem dos datapacks.
