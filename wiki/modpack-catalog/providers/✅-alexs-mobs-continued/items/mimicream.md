# Mimicream

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:mimicream`.
- Registro binário: AMItemRegistry.<clinit> @1170–1181; factory $38.
- Classes/declaracões relevantes: Registro de item confirmado; receita e serializer ainda não projetados..

## Comportamento e escopo

Dossiê §3/config: uso especial de duplicação de item. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver recipe, matching, blacklist, quantidade, componentes copiados, custo/estado de dano e autoridade. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato observado no binário — receita especial

Recurso `data/alexsmobs/recipe/mimicream_repair_recipe.json`, type `alexsmobs:mimicream_repair`, SHA-256 `5d51fa10069cac4f44653ca99fead59fce34a1d82a5ade461a727200b7660137`. Classe RecipeMimicreamRepair SHA-256 `6715a26f6a2c568e59c9535ea2622dd6180a96c47596cd92fdd2113efed5c3aa`. `matches` Code `f33bbe7a30c623cd931e2357c37e44e460bfb52c35bce2d49014d856fdf89b30`: gate AMConfig.mimicreamRepair, varre slots, mantém último item danificável não blacklistado e conta slots de Mimicream (não total de unidades); aceita candidato não vazio e >=8 slots. Não há rejeição explícita dos demais itens nesse corpo. `assemble` Code `0c7d390e5b32549e45c792ad32d70b05b1954d0fd5db18cedf301ac2fe9e8ad2`: repete seleção, copia candidato, resolve MENDING e chama EnchantmentHelper.updateEnchantments com lambda; remove `Items` da tag da Ghostly Pickaxe se presente e define dano do resultado igual a maxDamage. Não descrever como reparo completo. Ainda faltam corpo de blacklist, lambda de encantamentos, getRemainingItems, serializer e consumo real pelo host. Não afirmar preservação do original ou duplicação efetiva antes dessas provas.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeções binárias, sem executar jogo. Estado permanece PARTIAL; `NO_MUTATION`.

## Fechamento N2 — processamento stock e provas SHA-exatas

Estados PARTIAL anteriores são históricos neste escopo; demais fases de integração continuam separadas.

- **identity:** alexsmobs:mimicream; AMItemRegistry.<clinit> @1170–1181 factory $38 Code 6ae14c27d48e90f48347dcba6e6ce723e65f604c4ff159016f152a0ce6123e99 instancia Item(Properties) comum. Receita independente RecipeMimicreamRepair class 6715a26f6a2c568e59c9535ea2622dd6180a96c47596cd92fdd2113efed5c3aa. AMRecipeRegistry.<clinit> Code 636e03deed87059953757bdc6f91cdd926593cf610c7ff970a714d282df95e05 @11–24 registra alexsmobs:mimicream_repair, bootstrap2 lambda$static$0. RecipeMimicreamRepair.getSerializer Code 6f942adfb7f792adcb3da65616fb6d18853bccef4540f319e461006887a366f8 retorna MIMICREAM_RECIPE. JSON SHA 5d51fa10069cac4f44653ca99fead59fce34a1d82a5ade461a727200b7660137.
- **behavior:** matches e assemble conforme seção anterior. isBlacklisted Code 95204e695c85714ba7c322d8b20395e892a74f1bddf3850b4390c59171003807 resolve BuiltInRegistries.ITEM.getKey, compara toString em AMConfig.mimicreamBlacklist, false se key null. assemble copia candidato, remove Items da custom tag apenas se Ghostly Pickaxe; AMCompat.setTag Code e3376526e50ad25f99a95ec94a3d8448a6e19cf3960a6168a2278b82c13a188f escreve CUSTOM_DATA (remove se null). Lambda $2 Code 59df25295a707862dc4405ef43c5ef2c2fd883bed4b33fd96183ac6601f627fc removeIf; $1 Code 437276268706d71e5466b79d85753ef1d9069ebcd2053c9dfb083fa8eea88170 e $0 Code 90d544346635184d76c64fbc228eeebd7b4f2710a03fde34e7128ea5c0c4e02d comparam chave de encantamento com MENDING; remove Mending, não todos os encantamentos. Resultado dano=maxDamage, não reparo pleno.
- **parameters:** canCraftInDimensions Code a23e863a99c64deb399168e49d688c2dd8de0bb2152a8b5682a8e65b0c168659 exige largura>=3 e altura>=3. matches exige config mimicreamRepair, >=8 slots com Mimicream e candidato danificável não blacklistado; usa último candidato. CommonConfig ctor Code d755b2b14f83001d4d4dd78fb8f9a313898d8915daaa1e568a42e530846e4cf8 @236–285 declara default mimicreamRepair=true e blacklist [alexsmobs:blood_sprayer,alexsmobs:hemolymph_blaster]. Config atual não comprovada. assemble não repete gate booleano de config, não deve ser invocado isoladamente para burlar matching.
- **targeting:** Alvo é stack danificável candidato em CraftingInput; sem caster explícito, dano a entidade, status, alcance, mana ou duração. Cópia do stack, alteração do dano e Mending/Items; não afirmar preservação absoluta de todos os componentes sob mods.
- **costs:** Loot Mimicube source e0dda181b999b3df09c4a4f7fd41e55f1b621ed8 blob acc01194efb58b2f7ce5f889cc6b16626a4a6199, 410 bytes sem newline final, SHA aff3e1e9bced11258ccfe31c675ff9975ba5fed42595ddec47050da81506ad34 idêntico a data/alexsmobs/loot_table/entities/mimicube.json do publisher; um pool roll1, set_count min -1 max1 declarado, não afirmar drop negativo efetivo nem chance sem host. getRemainingItems Code e8758e90e1474dbab0db45fab2db59b9bad7847d9c0fa75ce253a394bf9aa3bf: lista EMPTY por slot; se AMCompat.hasCraftingRemainder, coloca remainder; senão primeiro stack danificável recebe cópia count1 e encerra loop. Não aplica blacklist nessa escolha, pode diferir do último candidato de assemble. Débito/inventário efetivo depende do host; prova de resultado/remainder solicitados, não duplicação ilimitada ou preservação universal.
- **integration:** Pontos observáveis: matches, isBlacklisted, contagem, assemble, removeIf, dano e getRemainingItems; preservar fluxo de crafting nativo. Não emitir output/remainder adicional ou replicar stack. Contrato N2 abrange receita stock e condições de modificação; settlement de CraftingMenu, compatibilidade com outros mods, config implantada e QA são separados. Uso alimentar de Mimicream como catalisador de Mimic Octopus está documentado em entities/mimic-octopus.md e não representa outra receita. NO_MUTATION, hook/dispatch NOT_VERIFIED, QA NOT_TESTED.
- **validation:** CI 47890804971 jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451 ZIP SHA 3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26, interoperability-followup.json SHA dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7; 16021416851 interoperability.json SHA 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b; 16015359633 residual.json SHA d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd. Reproduzir workflow alexsmobs-230-differential, --interoperability-followup-output; hashes recalculados. Loot source https://github.com/Codx-org/AlexsMobsContinued/tree/e0dda181b999b3df09c4a4f7fd41e55f1b621ed8/src/main/resources/data/alexsmobs/loot_tables/entities : somente equivalência dos bytes dos recursos individuais comprovada, não do source integral.
