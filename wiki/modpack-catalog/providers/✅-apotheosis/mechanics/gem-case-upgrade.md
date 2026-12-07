# Gem Case Upgrade

**✅ Contrato técnico estático — upgrade de pureza usando contadores persistentes.**

## Identidade

Apotheosis 8.9.0, Minecraft 1.21.1/NeoForge/Java 21; release `7dd7cec26830074f1745529eb8f1f533092733d0`, JAR físico previamente documentado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada indica 8.8.0; não presume equivalência de versão ou instalação atual. Ação GemCaseMenu.onButtonClick(int):void → GemCaseTile.upgradeGem(DynamicHolder<Gem>,Purity):boolean → GemUpgradeMatch.findMatch/execute. Usa as mesmas PurityUpgradeRecipe stock do [Gem Cutting](../items/gem-purity-upgrade.md), mas processamento diferente de assemble/decrementInputs; não recensear novamente as cinco receitas.

## Ativação, targeting, custos e parâmetros

Placebo ButtonClickPayload serverbound delega ao container atual se IButtonContainer, não chama stillValid explicitamente nesse handler. GemCaseSelectPayload server aceita holder no menu ativo; setSelectedGem usa holder bound ou null. onButtonClick decodifica shift bit 0x1000 e purity BY_ID(id & 0xFFF), out-of-bounds ZERO→CRACKED; sem gema selecionada ou alvo cracked retorna. Ordem CRACKED, CHIPPED, FLAWED, NORMAL, FLAWLESS, PERFECT. Máximo 1 tentativa normal, 64 shift; para na primeira falha, som por sucesso. Não é processamento ilimitado/automático por tick. getUpgradeMatch rejeita contador da pureza alvo >=maxCount. Exige >=2 da pureza imediatamente anterior, busca na ordem de recipes PurityUpgradeRecipe com rec.purity==anterior. Examina seis slots upgradeMats em ordem crescente: primeiro match SizedIngredient left, continue; depois procura right (ou right antes de left, se left falhar naquele slot); não reutiliza o mesmo slot; aceita alternativas do primeiro getMatch que satisfaz item/quantidade. Algoritmo guloso sem backtracking, pode rejeitar combinação que exigiria outro pareamento. Se não houver receita/slots retorna null. A cada execução debita 2 gemas do par anterior, credita 1 do próximo, extractItemInternal dos dois slots pelos counts da receita; não usa assemble de stack nem o incremento de pureza armazenada da cutting table. Sem checagem extra de minPurity na rota de upgrade além da representação do armazenamento; não promover correção de NBT corrompido. Sem XP, mana ou cooldown próprio. Os materiais e quantidades das cinco receitas estão em [Gem Cutting dossier](../EVIDENCE-8.9.0-GEM-CUTTING-SALVAGING.md); custo é determinado pelos ingredientes aceitos na receita selecionada, não fixo por gema.

## Estado e integração

Mapa/handler do tile, setChanged, despacha packet server, onContentsChanged notifica menus. Contadores atualizados antes de extrair materiais; não afirmar atomicidade/transação em caso de falha excepcional. Não reproduzir botão, não debitar duas vezes, não usar ausência de cap de rede como autorização. Limite normal de menu stillValid é <16 blocos e tile válido, não garantia de revalidação dentro do callback. [Armazenamento](gem-case-storage.md).

## Authority e validação

Não executar a ação por fora do produtor nativo. `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`. Prova estática pinada e limites no [dossiê](../EVIDENCE-8.9.0-GEM-CASE-CROSSBOW.md); não nova paridade binária, execução de menu ou QA física.
