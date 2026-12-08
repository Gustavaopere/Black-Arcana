# Shark Tooth Arrow

**Estado:** ⚠️ PARTIAL — identidade e superfície funcional exatas; contrato N2 ainda não certificado.

## Identidade, comportamento e escopo

Registro item `alexsmobs:shark_tooth_arrow`, AMItemRegistry.<clinit>()V @960–971, factory observada lambda$static$23(): ItemModArrow(Properties). Receita exata: padrão vertical T/S/K, T=shark_tooth, S=tag c:rods/wooden, K=kelp; resultado 6. Classe ItemModArrow extends ArrowItem. createArrow(Level,ItemStack,LivingEntity,ItemStack)AbstractArrow @0–26: somente se this==registry SHARK_TOOTH_ARROW, cria EntitySharkToothArrow(level,shooter,stack.copyWithCount(1)); @27–36 delega ArrowItem.createArrow para outro item. Stack de munição copiada com count1 não prova consumo; caller bow/crossbow é autoridade do custo e lançamento. Identidade funcional independente: tipo de munição com produtor de projétil próprio, não duplicar entidade auxiliar como segunda ação. Faltam corpo EntitySharkToothArrow, registry entity, parâmetros de impacto, dano, recuperação, targeting/persistência e despacho host conforme aplicável. Pontos observáveis: factory, tipo de projétil, dados do stack; nenhum hook mutador.

## Evidência e próxima validação

Artefato histórico exato [CI 36949047824](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824), HEAD `59cb7ffaba397a84f64d047be4b51096e5a392e7`, artifact 11202548934, ZIP SHA-256 `e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d` recalculado; `javap-all-item-bytecode.txt` SHA-256 `16261dfe7463a42a9c3d98cdecbca16fb3129cf46db8b3198e006c760f500a07`, `javap-all-block-signatures.txt` SHA-256 `fbcb13e86a4efb7829c2909f413acc5fa288e6574994493e993968b663453330`, `javap-semantic-seams.txt` SHA-256 `d823c5f5820255f63afd81478f89a403b2016e7945a06de32d4d6ea868e18609`, `recipes-json.txt` SHA-256 `311985e03f41e5d5c2b3a01629f2d09c25e32f88c9e245b54b420bca355a64e3`, todos recalculados. Publisher 2.1.13, Minecraft 1.21.1 NeoForge, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Proveniência: [auditoria exata](../EXACT-2.1.13-ARTIFACT-AUDIT.md); não inferir igualdade física atual.

Apenas o recorte acima está comprovado; não se presume parâmetros ausentes, efeito efetivamente aceito, hook mutador, QA físico ou universo fechado. Provider mantém autoridade. `NO_MUTATION`, `NOT_VERIFIED`, `NOT_TESTED`.
