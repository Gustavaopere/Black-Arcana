# Salvaging eternal_starlight thermal springstone tools

**Estado:** ⚠️ condicionado — target não localizado na modlist declarada; receita comprovada na fonte, sem certificado individual.

## Identidade e proveniência

- Apothic Compats 0.2.4.2 (`apothic_compats`), Minecraft 1.21.1, NeoForge 21.1.250, Java 21.
- Recipe ID `apothic_compats:salvaging/eternal_starlight/thermal_springstone_tools`, tipo `apotheosis:salvaging`; [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/recipe/salvaging/eternal_starlight/thermal_springstone_tools.json), blob `a705337153f0d016c02ee7d965fb3aecf3bcf1d7`.
- Condição `neoforge:mod_loaded`: `eternal_starlight`; target sem versão instalada comprovada. [Proveniência](EVIDENCE-AND-PROVENANCE.md).

## Dados e execução

- Ingredient (alternativas quando array; um item por processamento): `[{"item":"eternal_starlight:thermal_springstone_axe"},{"item":"eternal_starlight:thermal_springstone_pickaxe"},{"item":"eternal_starlight:thermal_springstone_shovel"},{"item":"eternal_starlight:thermal_springstone_sword"},{"item":"eternal_starlight:thermal_springstone_hoe"}]`.
- Output `eternal_starlight:thermal_springstone_ingot`, stack base count 1, min_count=0, max_count=1.
- Host Apotheosis 8.8.0: `SalvagingRecipe.matches(SingleRecipeInput,Level)` testa ingredient; `SalvagingMenu.findMatch(Level,ItemStack)` consulta todas as receitas correspondentes. `getSalvageCounts(OutputData,ItemStack)`: lower=0; upper=1 se não damageable ou maxDmg<=0; senão max(0, Math.round(1*(maxDmg-damage)/maxDmg)), divisão inteira antes de round. `getSalvageCount` sorteia nextInt(lower,upper+1). Outras receitas podem acrescentar resultados.
- Custo: consome uma unidade no fluxo aceito, inclusive rendimento zero. Menu 12 entradas (max 1), seis saídas; tile entrada virtual 0, saídas 1..6, precheck de capacidade e RNG mesmo em simulate. Não é cast, sem mana/cooldown/dano/target entidade; output guardado pelo host.

## Interoperabilidade e limites

Consumidor, assinaturas, blobs e persistência: [EVIDENCE-SALVAGING-0.2.4.2.md](EVIDENCE-SALVAGING-0.2.4.2.md). Pontos observáveis recipe ID, match, cálculo e saída; não duplicar RNG/consumo. NO_MUTATION, fail-closed. Não certificar sem confirmar target/registry e versão pertinente. Sem QA física, SHA-256 do JAR ou prova de carregamento/ordem dos datapacks.
