# Alex's Caves Continued 1.0.10 — poções: registro e brewing

**Estado:** ⚠️ descoberta estática; nenhum novo certificado emitido. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, provider OPEN. Base da investigação: main `1a77b1a976284e94f950660ca33245c6f8f8ed0b`, PR #1275 integrado; 184/184 contratos do recorte anterior preservados, 623/2514 globais.

## Autoridade e evidência reutilizada

- Modlist física sibling #019: [Alex's Caves Continued 1.0.10](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/main/PROJECT-INSTRUCTIONS/modlist/World%20Gen/%E2%9C%85-alexs-caves-continued%20v1.0.10.md).
- Publisher `alexscaves-1.0.10-neoforge+1.21.1.jar`, 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. [Igualdade física/publisher](EXACT-1.0.10-ARTIFACT-AUDIT.md). Minecraft 1.21.1, NeoForge 21.1.250 documental, Java 21. Sem novo dump instalado.
- [Manifesto de efeitos](EXACT-EFFECT-CONTRACTS-1.0.10.json), blob `fb0838c1f3c5877a6c745f424e358053757ba840`; classe `com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry` SHA-256 `f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82`. `<clinit>()V @11–19` cria DeferredRegister em Registries.POTION, namespace alexscaves.
- `ProperBrewingRecipe` SHA-256 `e10fb81be98d1089bd41166840bb7e87e226931b514f85b5d0d09f38b8682420`; `isInput(ItemStack)Z` exige stack não nulo e igualdade de item/dados por ACCompat.sameItemSameData.
- [Registro de itens, manifesto](EXACT-ITEM-REGISTRY-CONTRACT-1.0.10.json), blob `dcc334aff29b9e9caeca0b78e438c08f55c3b513`: declara `com/github/alexmodguy/alexscaves/AlexsCaves.registerBrewingRecipes(Lnet/neoforged/neoforge/event/brewing/RegisterBrewingRecipesEvent;)V`, Code SHA-256 `d8ebce1d1a630e56bb95b07fc7f4a825410c037f7c826840cd1077cc3fe5e354`, 18 bytes, 8 instruções; class SHA-256 `4f4dce8345d5161b2aa9f22aa5b859bcfc4611219a82480bd2856558442e0abe`. A projeção anterior sela a declaração e hash, não o encadeamento completo.
- [Jelly Bean](items/jelly-bean.md) já documenta PotionContents, produtores/consumidores de stack e liquidação de status. Reutilizar [run 46085223794](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46085223794/job/140793111170), não reabrir certificado.

## Inventário observado, em ordem alfabética

Campos da [relação SHA-exata](INTEGRATION-SCOPE-INVENTORY-1.0.10.json) em remaining_family_inventory.potion_registry_fields. Campos não equivalem automaticamente a IDs distintos. A duração abaixo é argumento nominal ao construtor MobEffectInstance(Holder,int) @30–33 das factories com descritor `()Lnet/minecraft/world/item/alchemy/Potion;`, em ticks; não é garantia da duração de splash/lingering ou runtime modificado.

| Campo | Nome de payload demonstrado | Factory | Duração | Aquisição ancorada |
|---|---|---|---:|---|
| DEEPSIGHT_POTION | deepsight | lambda$static$10 | 3600 | Awkward + LANTERNFISH |
| GLOWING_POTION | NÃO VERIFICADO | pendente | — | pendente |
| HASTE_POTION | NÃO VERIFICADO | pendente | — | pendente |
| LONG_DEEPSIGHT_POTION | long_deepsight | lambda$static$11 | 9600 | Deepsight + REDSTONE |
| LONG_GLOWING_POTION | NÃO VERIFICADO | pendente | — | pendente |
| LONG_HASTE_POTION | NÃO VERIFICADO | pendente | — | pendente |
| LONG_MAGNETIZING_POTION | long_magnetizing | lambda$static$9 | 9600 | Magnetizing + REDSTONE |
| LONG_SUGAR_RUSH_POTION | long_sugar_rush | lambda$static$19 | 3600 | Sugar Rush + REDSTONE |
| MAGNETIZING_POTION | magnetizing | lambda$static$8 | 3600 | Awkward + FERROUSLIME_BALL |
| STRONG_HASTE_POTION | NÃO VERIFICADO | pendente | — | pendente |
| STRONG_HUNGER_POTION | NÃO VERIFICADO | pendente | — | pendente |
| SUGAR_RUSH_POTION | sugar_rush | lambda$static$18 | 1800 | STRONG_SWIFTNESS + SWEET_TOOTH |

Âncoras `registerBrewing(Consumer)V`: Magnetizing @0–44, Long Magnetizing @49–82, Deepsight @87–131, Long Deepsight @136–169, Sugar Rush @386–430, Long Sugar Rush @435–468. Conferir factories e bootstrap em conjunto, especialmente o intervalo @170–385 ainda não projetado e o vínculo de registry ID. [Deepsight](effects/deepsight.md), [Magnetizing](effects/magnetizing.md), [Sugar Rush](effects/sugar-rush.md) continuam certificados; estes payloads não são novos efeitos/casts.

## Próxima coleta e regra de parada

O modo `--potion-registry-only` da [sonda existente](../../../../docs/qa/alexscaves_1010_jelly_bean_potion_probe.py) projeta somente registro, factories por descritor, bootstrap, helper de brewing, callback de registro e fronteira de execução da receita. Usa o mesmo [workflow](../../../../.github/workflows/alexscaves-1010-jelly-bean-potion.yml) e artefatos pinados, executa duas vezes e compara os relatórios; não altera os checks prévios de Jelly Bean. Seletores opcionais de engine são candidatos, não prova de ABI; ausência é reportada. Não há mutação ou execução do jogo. Primeira execução do novo modo pendente.

Após obter os relatórios: confirmar IDs/instâncias, parâmetros, ingredientes, condições e consumidores relevantes; reaproveitar os contratos de efeito e aplicação existentes. Somente então decidir fichas individuais de payload e registrar eventual alteração de denominador com IDs e justificativa. Sem hook seguro, fail-closed. Não estender a análise a toda infraestrutura de brewing nem transformar variantes em novas raízes semânticas. O recorte anterior 184/184 não é universo integral.
