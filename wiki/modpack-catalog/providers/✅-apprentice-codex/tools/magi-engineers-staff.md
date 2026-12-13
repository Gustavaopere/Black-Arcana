# Magi-Engineer's Casting Staff-Device

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:magi_engineers_staff` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.magi_engineers_staff`. **Interpretação funcional** — Conversão condicionada entre sistemas de mana e canalização de magias Magitech. Magitech ausente da modlist verificada.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`available` consulta `ModList.isLoaded("magitech")`. Sem a dependência, o uso falha, a conversão não executa e o perfil de calibração fica vazio. Com ela, `begin` exige o mesmo stack na mão, sem SpellCasterItem principal se usar a secundária, sem outra sessão aberta e magia ThreadBound selecionada e permitida por `canCast`. O servidor rejeita quem já conjura em Iron’s. Carga ou canalização abre uso por até 72000 ticks. `tick` cancela se a mão mudou e libera se `canContinuousCast` falhar.

## Efeitos, custos e parâmetros

Ataque +3 e velocidade de ataque −3 em MAINHAND (ADD_VALUE). Encantabilidade 22. A cada múltiplo de 10 ticks do jogador, por stack empunhado no servidor, `convertMana` exige capacidade Magitech abaixo do máximo e saldo finito ≥10 em Iron’s. Só pede +4000 unidades internas (4 kJ) se o saldo cair 10 com erro <0,0001. O consumidor externo decide o crédito final.

`outgoing` calcula dano × max(0, potência projetada + elemento projetado − 1). EMBER, GLACE, SURGE, PHANTOM, TREMOR, MAGIC, FLOW, HOLLOW e LOGOS mapeiam para Fire, Ice, Lightning, Holy, Ender, Evocation, Nature, Blood e Eldritch. Fallback pela escola mais forte. Projeção soma desvio da base em relação ao default e aplica aditivos, multiplicadores de base e totais, excluindo modificadores de SpellCasterItem secundário. Piso 0 e, em `coefficient`, 0,001. Os três slots da bancada admitem repetição. Para velocidade de carga, velocidade de recarga, lançamento e eficiência, base (1, 1, 1,5, 1). Em centésimos, fluorita de alta pureza adiciona (0, 0, −15, 5), cristais Magic (−5, −5, 0, 5), Surge (5, 0, 0, −10), Glace (0, 5, 0, −10) e Hollow (0, 0, 10, −10). Alvo, dano-base, duração e custo de magia próprios são N/A. Dependem da ISpell externa.

## Autoria, estado e sincronização

`CalibrationAdjustmentStorage` lê ajustes do stack. `ACTIVE` é transitório com chave fraca por entidade e referência à mão, magia e stack. `finish` encerra com CANCEL se sobrar carga ou END caso contrário. `cancel` força carga pendente e chama `end`. `SyncMagiEngineersStaffCastPacket` comunica fases à dimensão e `SyncManaPacket` o saldo ao jogador.

## Interoperabilidade

A capability de mana é a fronteira opcional. Uma perk no coeficiente precisaria preservar a exclusão de mão secundária. Sem Mastery na ausência do mod e sem duplicar cast por conversão ou fase visual. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/magiengineersstaff/MagiEngineersStaff.java) · `registry.ItemRegistry.<clinit>` BCI 1718–1729 para `MAGI_ENGINEERS_STAFF`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.magiengineersstaff.MagiEngineersStaff` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `MagiEngineersStaff` · `InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)` · BCI 0–36
- `MagiEngineersStaff` · `void inventoryTick(ItemStack, Level, Entity, int, boolean)` · BCI 0–60
- `MagiEngineersStaffCompat` · `boolean begin(Player, ItemStack, InteractionHand)` · BCI 0–263
- `MagiEngineersStaffCompat` · `void convertMana(Player)` · BCI 0–127
- `MagiEngineersStaffCompat` · `float outgoing(LivingEntity, float, Element)` · BCI 0–58
- `MagiEngineersStaffCalibration` · `double base(ItemStack, Holder<Attribute>, HolderLookup$Provider)` · BCI 0–199

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar com e sem Magitech, duas mãos, cancelamento e tanque quase cheio.
