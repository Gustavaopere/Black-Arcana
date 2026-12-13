# Luminous Device

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:luminous_device` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.luminous_device`. **Interpretação funcional** — Reserva portátil de fontes de luz com modos de conjuração e limpeza liberados na bancada.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`overrideOtherStackedOnMe` aceita inserção e retirada por clique secundário. `accepts` testa `#apprenticecodex:luminous_device_storable` ou éter compatível via Malum. `LuminousDevicePickupEvent.onEntityItemPickup` intercepta Pre para itens sem outro dono, semelhantes aos já guardados ou selecionados. Enche dispositivos no inventário e mão secundária e tenta inserir o resto no inventário antes de sinalizar Post. `use` ou `useOn` no modo de item troca temporariamente a mão pela cópia selecionada. Exige saldo e delega o uso ao próprio item. O servidor gasta uma unidade se a interação consumir a ação, salvo instabuild.

`ClientConfirmLuminousDeviceSelectionPacket` transmite a seleção. `getAllowedSpell` autoriza [Mage Light](../holy/mage-light.md) com `enhanced_mage_light` ou [Wizardlamp](../holy/wizardlamp.md) com `mana_wizardlamp`. O modo CLEAN requer `clean`. As três receitas estão em `data/apprenticecodex/recipe/spellcaster_workbench/luminous_device_*_upgrade.json`. `use` com magia no servidor exige jogador livre, nível `getLevelFor(1, jogador)` e reserva suficiente.

## Efeitos, custos e parâmetros

`LuminousDeviceServerConfig` permite 1024 itens no total e 2000 de mana M por padrão. Com a melhoria Wizardlamp, M vira o máximo entre o limite original e o melhorado (5000). Esses valores e as recuperações de limpeza aceitam 0 a 2147483647. A recarga troca poção exclusivamente de mana instantânea pelo vidro ou extrai uma dose do Spellcaster’s Flask. Primeiro efeito com L = amplificador + 1 + Glow Energy do frasco, bônus zero na poção, L positivo, recupera `int(25L + M × 0,05L)` limitado pelo espaço. Exige troca bem-sucedida no cursor.

Mage Light pede posição válida antes de iniciar. O alcance efetivo é o máximo entre o normal R e `mageLightExtendedRange` (32, 0–64 blocos). Alvo antecipado do cliente limitado também por interação + 1. A alternativa é o raio dos olhos até colisão sem fluidos, com célula substituível e suporte para a luz. Para distância d e custo base C não negativo, cobra `ceil(C × max(1, d/R))` até 2147483647, ou C se R ≤ 0,000001. Wizardlamp usa o custo normal. O criativo com gasto desligado paga zero. A limpeza via `useOn` examina o cubo inclusivo do bloco clicado ±4 em cada eixo (raio 0–16). Por sucesso de `BlockTools.tryBreakBlockByPlayerHands` em MAGE_LIGHT_TORCH ou WIZARDLAMP_LANTERN recupera 20 ou 50 de mana, respectivamente, até M. Impõe 20 ticks de recarga mesmo com zero remoções. Dano e projétil próprios são N/A.

## Autoria, estado e sincronização

`CUSTOM_DATA.LuminousDevice` guarda Contents, SelectedStack, SelectedSpell, Mode, Mana e Upgrades no stack. O servidor notifica saldo e replica configurações. `tryCastSelectedSpell` cobre temporariamente o déficit pessoal do custo normal para `attemptInitiateCast` (SWORD, mão usada). Recusa desfaz o empréstimo. Aceitação desconta a reserva do dispositivo de imediato. `ItemManaBypassCastEvent` controla empréstimo por UUID, zera custo do evento compatível e libera a reserva pessoal. Início aceito não comprova colocação no mundo.

## Interoperabilidade

Uma perk de custo em `manaCostAt` precisa respeitar o empréstimo e a proteção de blocos. Mastery só pela colocação aceita ou uma limpeza com remoção, nunca por pickup ou recarga. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/luminousdevice/LuminousDevice.java) · `registry.ItemRegistry.<clinit>` BCI 2330–2341 para `LUMINOUS_DEVICE`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.luminousdevice.LuminousDevice` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `LuminousDevice` · `InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)` · BCI 0–183
- `LuminousDevice` · `InteractionResultHolder<ItemStack> tryCastSelectedSpell(Level, Player, InteractionHand, ItemStack)` · BCI 0–498
- `LuminousDevice` · `InteractionResult cleanLightSources(UseOnContext, Player, ItemStack)` · BCI 0–273
- `LuminousDevice` · `LuminousDevice$ManaRefillPlan createManaRefillPlan(ItemStack, ItemStack, Player)` · BCI 0–155
- `MageLightCastProfile` · `int manaCostAt(double)` · BCI 0–55
- `ManaPotionRecoveryHelper` · `int getRecovery(ItemStack, int, int)` · BCI 0–102
- `LuminousDevicePickupEvent` · `void onEntityItemPickup(ItemEntityPickupEvent$Pre)` · BCI 0–151

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar raio estendido, poção na capacidade, perda de alvo e região protegida.
