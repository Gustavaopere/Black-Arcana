# Gem Purity Upgrade

- Identidade: `apotheosis:purity_upgrade` / Gem Cutting Table; cinco receitas stock
- Provider: Apotheosis 8.9.0; Minecraft 1.21.1 / NeoForge; fonte `7dd7cec26830074f1745529eb8f1f533092733d0`.
- Artefato anteriormente documentado: SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`; modlist publicada ainda declara 8.8.0. Não há nova equivalência binária ou confirmação da instalação.
- Contrato estático Nível 2; `NO_MUTATION`; hook `NOT_VERIFIED`; QA física `NOT_TESTED`.

## Comportamento e targeting

Ação de inventário, não magia. `GemCuttingMenu.clickMenuButton(Player,int):boolean` trata id 0, percorre receitas do tipo GEM_CUTTING na ordem fornecida pelo recipe manager e executa a primeira que satisfaz matches: assemble, decrementInputs, substituição do slot base, som e trigger GEM_CUTTING para ServerPlayer. Sem match retorna false. Slots base 0 (limite 1), top 1, left 2, right 3. stillValid verifica a mesa; removed usa clearContainer no contexto do menu. Sem alvo externo, projétil, alcance ofensivo ou duração.

`PurityUpgradeRecipe.matches(CuttingRecipeInput,Level):boolean` resolve UnsocketedGem para base/top; exige holder vinculado, pureza efetiva igual à da receita e igualdade de holder/pureza entre as duas gemas (não identidade do stack, nem outros componentes). UnsocketedGem.of aplica max(pureza mínima da gema, componente armazenado); getPurity default CRACKED. A aceitação do slot base/top exclui perfect. Os lados exigem SizedIngredient compatível em quantidade; a validação de inserção dos lados é apenas por ingrediente, não garante quantidade suficiente.

## Parâmetros e custos

| Pureza efetiva de entrada | Dust à esquerda | Uma alternativa à direita |
|---|---:|---|
| cracked | 1 | 3 mysterious_scrap_metal ou 1 timeworn_fabric |
| chipped | 3 | 9 mysterious_scrap_metal ou 3 timeworn_fabric ou 1 luminous_crystal_shard |
| flawed | 5 | 27 mysterious_scrap_metal ou 9 timeworn_fabric ou 3 luminous_crystal_shard ou 1 arcane_sands |
| normal | 7 | 27 timeworn_fabric ou 9 luminous_crystal_shard ou 3 arcane_sands ou 1 godforged_pearl |
| flawless | 9 | 27 luminous_crystal_shard ou 9 arcane_sands ou 3 godforged_pearl |

Todos os materiais acima são apotheosis. Consome 1 gema equivalente do top e quantidade do ingrediente correspondente de cada lado; o base é substituído pelo resultado, não consumido separadamente. Não há custo de XP/mana/charge nem cooldown explícito. `assemble(CuttingRecipeInput,HolderLookup.Provider):ItemStack` copia o base e incrementa **a pureza armazenada**, por GemItem.getPurity(out).next(), não a pureza efetiva usada em matches. Purity.next incrementa ordinal, satura em PERFECT. Assim, componente abaixo da pureza mínima pode não mudar a pureza efetiva após uma execução; não presumir normalização ou salto garantido. O holder da gema e demais componentes do base são mantidos pela cópia. Sem receita stock para perfect.

## Produtor, consumidores e integração

Produtor: ApothRecipeProvider.addPurityUpgrade; cinco JSONs stock no dossiê. Consumidores: GemCuttingMenu, PurityUpgradeRecipe, GemCuttingRecipe.getMatchOrThrow, UnsocketedGem, GemItem.setPurity e Purity.next. O componente de pureza persistido é a fronteira de leitura posterior para bônus da gema; as magnitudes de cada bônus permanecem nas fichas de gemas. BasicGemCuttingRecipe é infraestrutura genérica de receitas, não um segundo efeito stock demonstrado pelo gerador. Não reexecutar assemble/decrementInputs nem contornar a autoridade do menu; revalidar inputs e identidade antes de qualquer integração futura. Nenhum hook aprovado.

## Validação

Leitura de fonte pinada e cinco JSONs, tabela de blobs e limites em [EVIDENCE-8.9.0-GEM-CUTTING-SALVAGING.md](../EVIDENCE-8.9.0-GEM-CUTTING-SALVAGING.md). Sem teste físico; não inferir comportamento de datapack customizado ou de 8.8.0 a partir desta ficha.

## Versão declarada 8.8.0 — contrato estático ativo

141/141 receitas geradas iguais (inclui cinco gem_cutting); classes de cutting, Purity, GemItem e UnsocketedGem invariantes na comparação de árvores. Apoth.java 8.8.0 registra GEM_CUTTING, PURITY_UPGRADE e mesa. Fórmula e custos da ficha mantidos; efeitos da gema dependem dos perfis 8.8.0.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
