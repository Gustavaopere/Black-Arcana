# Chainsaw

**Dossiê técnico estático — 11/12/2026.** `technical_perk_dossier: 1`; taxonomia `enchantment`; escopo **N2 de identidade e mecânica delimitadas abaixo**. Mutação por perk `NOT_VERIFIED / CONDITIONED`; QA físico `NOT_TESTED`. **+0 spells e +0 novas identidades**: detalha encantamento já pertencente ao inventário do provider.

## Identidade, versão e dados padrão

Provider **Apothic Enchanting**, `mod_id=apothic_enchanting`; registry **`apothic_enchanting:chainsaw`**, nome de exibição separado do ID. JAR **`ApothicEnchanting-1.21.1-1.6.2.jar`**, versão 1.6.2/MC 1.21.1/NeoForge; inventário histórico e publicação com SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, SHA-256 **`652406bc2e4c2d8488c93d35d38202390897e0ec6b4bc60b4813ce2fb6ad69f6`**, 5.415.666 bytes, CurseForge **1063926/8797650**. Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`**. Registro/chave em `dev.shadowsoffire.apothic_enchanting.Ench.Enchantments`; efeito **`apothic_enchanting:chainsaw`**. [Chaves][keys], [recurso exato][resource].

O recurso `data/apothic_enchanting/enchantment/chainsaw.json` tem SHA-256 **`22c540d5c01d79c4493013b2d80547c9b8dd955c7619c73a2e085a4cdb045b7f`** e bytes iguais entre o JAR consultado e o resource gerado do pin. As âncoras de bytecode abaixo foram conferidas no JAR; não equivalem a executar o modpack ou provar reprodutibilidade integral do build. [Escopo comum](../EXACT-1.6.2-N2-SCOPE.md) · [manifesto de evidência](../EXACT-1.6.2-N2-EVIDENCE.json). Prosa é factual/parafraseada; não importa código, assets ou traduções upstream.

| Campo do JSON padrão | Valor |
|---|---|
| Nível máximo / peso | 1 / 1 |
| Custo mínimo de seleção no nível L | 55+0×(L−1) |
| Custo máximo de seleção | 200+0×(L−1) |
| Anvil cost | 10 |
| Itens suportados / slots declarados | `#minecraft:axes` / `mainhand` |

Esses custos são metadados de enchanting/anvil, **não mana, dano, cooldown ou débito por proc**. Tags/JSONs e limites efetivos carregados podem mudar por datapack/config; nível máximo padrão não prova um cap universal dos comandos/modifiers. O resource do provider inclui este ID em `minecraft:non_treasure`; isso não garante uma rota Survival nem a rolagem final de um item. [Dados][resource], [tag][non-treasure].

## Admissão e reconhecimento da árvore

`ApothEnchEvents#breakSpeed(BlockEvent.BreakEvent)` — este overload, apesar do nome — roda em **LOW** e chama `enchantments.ChainsawTask#attemptChainsaw`. Lê mainhand e presença do component Unit CHAINSAW; exige **`player.getClass()==ServerPlayer.class`**, servidor, isTree e !instabuild para submeter task `apothic_enchanting:chainsaw_task`. FakePlayer/subclasses não satisfazem a igualdade exata e não reabrem a mesma fila por esta rota. Não exige sneaking, nível>1, cooldown ou confirmação posterior do bloco original. Cancelamento por listener que rode depois da submissão não é rollback documentado da fila. [Listener][event], [ingresso][task].

`isTree(Level,BlockPos,BlockState)` exige bloco inicial #minecraft:logs, sobe enquanto a coluna continua LOGS e procura **qualquer LEAVES na caixa 5×5×5** centrada na primeira posição acima da coluna que deixou de ser LOGS. Não verifica espécie, naturalidade, distância de jogador ou limite local de altura nessa subida. Construção de logs perto de folhas pode satisfazer o teste. [Heurística][tree].

## Fila, geometria, custo e término

Constructor privado guarda UUID owner, **referência do ItemStack axe**, ServerLevel e seed da posição inicial por Y. `execute()` incrementa contador próprio e trabalha somente a cada **segunda chamada**; a frequência real do scheduler Placebo é eixo separado. Para fila de menor Y, tira uma posição e examina box relativa **X/Z −1..+1, Y 0..+1**, 18 posições incluindo o centro que é ignorado: até 17 vizinhos. Só tenta LOGS. Depois de `MiscUtil.breakExtraBlock`, reinspeciona o mundo: se deixou de ser LOGS, enfileira aquela posição e soma uma mudança. O booleano do helper não é o critério da fila. [Execução][task].

A condição de budget é **breaks>5 após varrer todos os vizinhos de uma seed**, não cap rígido de 5 ou 6 blocos. Pelo laço observado, até 5 mudanças podem preceder a última seed e mais 17 ocorrer nela: limite derivado de **22 mudanças por chamada útil**, não um cap de árvore inteira. Sem tamanho total, range global, visited-set persistente ou deadline por task local. A propagação é lateral/ascendente; não persegue logs em Y−1 a partir da seed corrente. A fila encerra ao ficar vazia ou quando axe.isEmpty no começo de uma chamada útil; não revalida a mão atual, distância, owner online ou component de enchant a cada bloco. [Laço][task].

`MiscUtil.breakExtraBlock(ServerLevel,BlockPos,ItemStack,UUID)` cria/obtém FakePlayer para o UUID, copia posição e efeitos do jogador real se encontrado e põe a ferramenta na mão do fake. Verifica destroySpeed/harvest, publica CommonHooks.fireBlockBreak e respeita cancelamento, GameMasterBlock e blockActionRestricted. No ramo survival chama tool.mineBlock, removeBlock e playerDestroy quando harvest+remoção foram aceitos; pode disparar onPlayerDestroyItem. Portanto **há desgaste/drop/callbacks de mineração nativos**, não remoção sem custo nem garantia de quebrar tudo. `removeBlock` usa onDestroyedByPlayer e só depois destroy se houve remoção. [Helper][break-helper], [remoção][remove].

O helper não é política universal de claims/WorldEffectPolicy; são os gates/callbacks de fakeplayer observados. A task exata não possui logout-cancel, cast token, serialização/restart ou refund próprios; integração/scheduling de Placebo e proteções do pack precisam QA. Não prometer operação atômica ou reverter os primeiros logs se um bloco posterior negar a quebra.

## Eixos de integração e concepção

| Eixo | Contrato e limite |
|---|---|
| Nível / escala | Component Unit e max_level padrão 1; nenhum multiplicador por nível ou chance RNG. Suporte axes/mainhand no dado padrão. |
| Target / alcance / LOS | Heurística inicial e propagação nos vizinhos acima; sem alcance ofensivo/LOS ou retarget de entidade. Não é esfera de derrubada com raio fixo total. |
| Dano / cast / recurso | Sem dano a entidade, mana, cast time ou cooldown próprio. Desgaste/loot seguem tool.mineBlock/mineração; **N/A** para escola/projétil. |
| Hook de perk | **B / BreakEvent e component identificados**; task/setter internos não são API mutadora per-player homologada. Alterar orçamento/área/claims por perk **CONDITIONED**, não criar segunda task. |
| Causalidade | Quebra inicial→task UUID/ferramenta→múltiplas quebras fakeplayer→drops. Não multiplicar mastery/custo de cast por cada expansão automática sem contrato explícito. |

Assinatura ocupada: derrubada incremental de logs com reconhecimento por folhas e orçamento parcial. Outro nome/VFX não cria magia original. Apothic/Placebo/host possuem a fila e mineração; RPG mantém progressão contratada e Black Arcana sua autoridade de mundo/runtime.

## Validação N2 e QA delimitada

Recurso exato e JAR: attemptChainsaw **@25 getClass/@28 ServerPlayer/@54 isTree/@92 submitTask**; execute **@190 breakExtraBlock/@245 incrementa mudanças/@252 constante 5**; MiscUtil.breakExtraBlock **@195 fireBlockBreak/@202 isCanceled/@336 mineBlock/@347 removeBlock**. [Evidência](../EXACT-1.6.2-N2-EVIDENCE.json). N2 cobre o algoritmo/limites descritos; QA pendente de árvore densa, logs construídos/modded, ferramenta quebrando/movida, logout/unload, cancelamento tardio, claims/fakeplayer e frequência real do Placebo. Não bloqueia a documentação N2 nem aprova automação Black Arcana.

[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L352-L365
[effects]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L261-L315
[non-treasure]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L1-L23
[resource]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/chainsaw.json#L1-L24
[event]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L265-L271
[task]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/ChainsawTask.java#L25-L80
[tree]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/ChainsawTask.java#L83-L92
[break-helper]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/util/MiscUtil.java#L111-L177
[remove]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/util/MiscUtil.java#L188-L194
