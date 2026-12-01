# Acolyte 1.0.3 — contratos estáticos SHA-exatos (`profiles/` + `systems/`)

## 1. Identidade do artefato e cadeia de evidência

| Campo | Valor verificado |
|---|---|
| Artefato físico | `acolyte-1.0.3.jar`, mod ID `acolyte`, versão runtime `1.0.3` |
| Tamanho | **621837 bytes** |
| SHA-1 | `ad0abc821f3f8a6573ac19a50970fc1bc46b4275` |
| SHA-256 | `73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256` |
| Dump `javap` completo | `javap_all.txt`, SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df` |
| Publisher | CurseForge `1534642 / 8098233`; Modrinth `S1u5j9dB / r0BSsxdc` |
| Dossiês anteriores | [ITEMS-REMAINING](EXACT-1.0.3-ITEMS-REMAINING-BYTECODE-CONTRACTS.md) e [ENTITIES](EXACT-1.0.3-ENTITIES-BYTECODE-CONTRACTS.md) (64 fichas já certificadas) |

O diretório autorizado por `MODS_PATH.txt` é `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods`. O JAR físico lido ali tem os **mesmos** tamanho, SHA-1 e SHA-256 do publisher documentado em [BINARY-CONTRACTS-1.0.3.md](BINARY-CONTRACTS-1.0.3.md): igualdade publisher↔instalado é **evidência suplementar**. O gate canônico permanece `installed_artifact_identity=NOT_VERIFIED`. Leitura somente-leitura; nenhum JAR, config, save ou launcher foi alterado.

Comandos reproduzíveis (JDK 21, Windows):

```powershell
Get-FileHash -Algorithm SHA1   'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
Get-FileHash -Algorithm SHA256 'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\acolyte-1.0.3.jar'
& 'C:\Program Files\Java\jdk-21.0.12\bin\javap.exe' -classpath '<JAR autorizado>' -p -s -c -constants <classe>
Get-FileHash -Algorithm SHA256 'C:\Projetos - IA\OpenCode-GitHub\scratch\acolyte-103-evidence\javap_all.txt'
python 'C:\Projetos - IA\OpenCode-GitHub\scratch\acolyte-103-evidence\verify_profiles_systems.py'
```

Dumps, scripts e relatórios ficam em `scratch/acolyte-103-evidence/` (fora do repositório). O catálogo não publica disassembly, assets nem implementação; registra apenas classe, método, descritor, PC e constante necessários ao contrato.

## 2. Recorte, universo e consumidores

Este dossiê cobre **10 objetos independentes**, em ordem alfabética dentro de cada família:

Perfis:

- [`profiles/demon-archer.md`](profiles/demon-archer.md)
- [`profiles/demon-mage.md`](profiles/demon-mage.md)
- [`profiles/demon-warrior.md`](profiles/demon-warrior.md)
- [`profiles/human-archer.md`](profiles/human-archer.md)
- [`profiles/human-mage.md`](profiles/human-mage.md)
- [`profiles/human-warrior.md`](profiles/human-warrior.md)

Sistemas:

- [`systems/archetype-loadout-pipeline.md`](systems/archetype-loadout-pipeline.md)
- [`systems/gamerules.md`](systems/gamerules.md)
- [`systems/recruit-confirmation-protocol.md`](systems/recruit-confirmation-protocol.md)
- [`systems/recruitment-contract.md`](systems/recruitment-contract.md)

As 64 fichas anteriores permanecem certificadas nos dossiês anteriores; com este lote o recorte observado passa a **74/74 fichas individuais**. `provider_universe_closed=false`: o inventário identificado no manifesto não prova o universo integral do provider. A barra de contratos é um recorte observado, não encerramento do provider nem homologação integral para perks.

| Objeto | Classe / recurso | Consumidores ou produtores observados |
|---|---|---|
| 6 fichas de perfil | `data/acolyte/archetype/{demon,human}/{archer,mage,warrior}.json` | 50 entradas vivas (7/11/7/7/11/7, peso 76 por pool), `finalizeSpawn` e goals da role |
| Pipeline de loadout | `ArchetypeLoader`, `ArchetypeProfile`, `ArchetypeUtils`, `ModUtils` | seis subclasses de entidade, NBT de perfil/skin e `exemple.json` como schema |
| Gamerules | `ModGameRules`, `ModUtils`, três consumidores de tick | predicados naturais, marcadores de estrutura e Horn Merchant |
| Protocolo de confirmação | `RecruitMenu`, `RecruitScreen`, `PacketConfirmRecruit`, `NetworkHandler` | `HumanEntity#openRecruitScreen`, inventário do jogador e goal de Stay |
| Contrato de recrutamento | `IRecruitableCompanion`, `HumanEntity` | três subclasses Human, packet de confirmação e NBT de propriedade |

Nenhum consumidor Black Arcana foi acrescentado; não há implementação, adapter ou runtime na `main`.

## 3. Bytecode verificado

Cada linha foi resolvida no dump SHA-256 `e34118d84cb58941c77906ba274c7b2b8a06ca2031c8e9a6d18c895beae420df` por classe, método e tokens presentes. `PC final` é o último offset do corpo selecionado. A presença de um token é checagem de bytecode, não prova de aceitação do efeito em runtime. A tabela é gerada a partir das mesmas checagens do verificador em `scratch/acolyte-103-evidence/verify_profiles_systems.py`.

| # | Verificação | Classe | Método | PC final | Fatos observados |
|---:|---|---|---|---:|---|
| 1 | bootstrap do loader | `ArchetypeLoader` | `<clinit>` | 23 | chave `archetype` registrada no reload listener |
| 2 | descoberta de recursos | `ArchetypeLoader` | `prepare` | 39 | resource manager, profiler e lista de nomes `.json` |
| 3 | parse por recurso | `ArchetypeLoader` | `lambda$prepare$2` | 189 | prefixo de diretório/sufixo `.json` removidos; exceção descarta a lista parcial |
| 4 | substituição do mapa | `ArchetypeLoader` | `apply` | 41 | mapa parsed substitui o mapa anterior |
| 5 | ID de perfil | `ArchetypeLoader` | `getProfileById(String,String)` | 44 | `Map.getOrDefault` + `stream().filter().findFirst().orElse(null)` |
| 6 | roll sem biome | `ArchetypeLoader` | `rollProfile(String,Random)` | 21 | lista da chave passada diretamente a `rollWeighted` |
| 7 | roll com biome | `ArchetypeLoader` | `rollProfile(String,Random,ServerLevelAccessor,BlockPos)` | 94 | filtra por `matchesBiome` antes de ponderar |
| 8 | sorteio ponderado | `ArchetypeLoader` | `rollWeighted(List,Random)` | 106 | `Random.nextInt(sum)` e primeira soma acumulada acima do draw |
| 9 | parse do perfil | `ArchetypeProfile` | `fromJson(JsonObject)` | 917 | defaults, stats, slots, spells, biomes e lista de profiles |
| 10 | matching de biome | `ArchetypeProfile` | `matchesBiome(ServerLevelAccessor,BlockPos)` | 114 | OR entre IDs exatos e tags `#namespace:tag`; array vazio é irrestrito |
| 11 | aplicação de stats | `ArchetypeUtils` | `applyProfileStats(LivingEntity,...)` | 92 | captura/reset de seis atributos-base e overrides reconhecidos |
| 12 | aplicação de slot | `ArchetypeUtils` | `applySlot(Mob,...)` | 32 | resolução de item, drop chance 0 e mainhand somente se vazio |
| 13 | localização de textura | `ArchetypeUtils` | `getTextureLocation(SynchedEntityData,...)` | 79 | custom skin, depois `fromNamespaceAndPath("acolyte", makeConcatWithConstants(...))` |
| 14 | resolução de pasta | `ModUtils` | `resolveBiomeFolder(...)` | 135 | ordem taiga/desert/jungle/savanna/snowy|frozen/swamp/badlands→desert; else plains |
| 15 | goals Demon Archer | `DemonArcherEntity` | `registerArchetypeGoals()V` | 160 | `UniversalRangedGoal` + barrage/single-use da role |
| 16 | goals Demon Mage | `DemonMageEntity` | `registerArchetypeGoals()V` | 196 | `WizardAttackGoal`, barrage, single-use e mobilidade |
| 17 | goals Demon Warrior | `DemonWarriorEntity` | `registerArchetypeGoals()V` | 205 | melee, barrage, single-use e mobilidade |
| 18 | goals Human Archer | `HumanArcherEntity` | `registerArchetypeGoals()V` | 143 | `UniversalRangedGoal` + barrage/single-use da role |
| 19 | goals Human Mage | `HumanMageEntity` | `registerArchetypeGoals()V` | 196 | `WizardAttackGoal`, barrage, single-use e mobilidade |
| 20 | goals Human Warrior | `HumanWarriorEntity` | `registerArchetypeGoals()V` | 172 | melee, barrage, single-use e mobilidade |
| 21 | spawn Demon | `DemonEntity` | `finalizeSpawn(...)` | 203 | seis atributos, variante 0–2, roll, stats, skin, goals, equipamento e host |
| 22 | spawn Human | `HumanEntity` | `finalizeSpawn(...)` | 203 | mesmas etapas compartilhadas com a família demon |
| 23 | propriedade | `IRecruitableCompanion` | `isRecruited()` | 14 | default: UUID do dono não nulo |
| 24 | dono por jogador | `IRecruitableCompanion` | `isOwnedBy(Player)` | 13 | default: compara `Player.getUUID()` ao UUID armazenado |
| 25 | objeto dono | `IRecruitableCompanion` | `getOwner()` | 26 | default: `level.getPlayerByUUID` no nível atual; null sem UUID |
| 26 | preço default | `IRecruitableCompanion` | `getRecruitCost()` | 1 | `iconst_1`: 1 esmeralda; Human sobrepõe |
| 27 | prazo default | `IRecruitableCompanion` | `getContractDurationTicks()` | 3 | `long 24000`: 24.000 ticks; Human sobrepõe |
| 28 | contrato ativo | `IRecruitableCompanion` | `hasActiveContract()` | 16 | default: `contractEndTime > 0`, sem exigir dono |
| 29 | ticks restantes | `IRecruitableCompanion` | `getRemainingContractTicks(Level)` | 26 | default: 0 se inativo, senão `max(0, end−gameTime)` |
| 30 | fração restante | `IRecruitableCompanion` | `getContractProgress(Level)` | 27 | default: `remaining / getContractDurationTicks()`, sem clamp |
| 31 | expiração default | `IRecruitableCompanion` | `onContractExpired()` | 61 | mensagem, limpa dono/fim e `discard()`; Human sobrepõe sem chamar o default |
| 32 | relógio de contrato | `IRecruitableCompanion` | `tickContract(Level)` | 34 | default: somente servidor, ativo e restantes ≤ 0 disparam expiração |
| 33 | contratação default | `IRecruitableCompanion` | `recruit(Player,Level)` | 59 | default: define dono, fim = gameTime + duração e mensagem |
| 34 | serialização | `IRecruitableCompanion` | `serializeCompanion(CompoundTag)` | 33 | `OwnerUUID` (quando não nulo) e `ContractEndTime` |
| 35 | desserialização | `IRecruitableCompanion` | `deserializeCompanion(CompoundTag)` | 52 | `OwnerUUID` e `ContractEndTime`, fallback −1 |
| 36 | preço Human | `HumanEntity` | `getRecruitCost()` | 60 | switch de tier 1/2/3/4 → 5/7/9/11; perfil nulo → 1 |
| 37 | prazo Human | `HumanEntity` | `getContractDurationTicks()` | 65 | switch de tier 1/2/3/4 → 24k/48k/72k/96k; perfil nulo → 72k |
| 38 | contratação Human | `HumanEntity` | `recruit(Player,Level)` | 60 | chama o default e emite 10 partículas de aldeão feliz |
| 39 | liberação Human | `HumanEntity` | `onUnRecruit()` | 64 | fumaça, limpa dono/fim/estadia; não descarta |
| 40 | expiração Human | `HumanEntity` | `onContractExpired()` | 64 | mesma liberação; não envia `contract_expired` nem descarta |
| 41 | tick Human | `HumanEntity` | `tick()` | 40 | host tick, depois `tickContract(level)` |
| 42 | morte Human | `HumanEntity` | `die(DamageSource)` | 72 | mensagem ao dono, limpa propriedade/fim e delega ao host |
| 43 | interação Human | `HumanEntity` | `mobInteract(Player,InteractionHand)` | 63 | sem dono ou dono atual abre menu; outro jogador delega ao host |
| 44 | ícones de spell | `HumanEntity` | `getAllProfileSpells()` | 139 | ordena listas, deduplica e limita a oito |
| 45 | auxiliar de ícones | `HumanEntity` | `addSpellArray(List,List)` | 48 | omite null e duplicados |
| 46 | abertura do menu | `HumanEntity` | `openRecruitScreen(ServerPlayer)` | 225 | snapshot de 14 campos e `HumanEntity$1#createMenu` |
| 47 | snapshot serializado | `HumanEntity` | `lambda$openRecruitScreen$6(...)` | 147 | writeInt×3, writeFloat×4, writeBoolean, writeUtf, resource, writeLong×2 + tier |
| 48 | save Human | `HumanEntity` | `addAdditionalSaveData(CompoundTag)` | 88 | interface + estadia, perfil, skin e raiva |
| 49 | load Human | `HumanEntity` | `readAdditionalSaveData(CompoundTag)` | 147 | restaura estado e reconstrói selectors/profile |
| 50 | factory da entidade | `HumanEntity` | `lambda$new$0()` | 22 | fornece a entidade ao container do menu |
| 51 | registro do menu | `ModMenuRegistry` | `<clinit>()V` | 27 | identidade `acolyte:recruit_menu` e factory |
| 52 | factory do menu | `ModMenuRegistry` | `lambda$static$0()` | 8 | `MenuType` com o construtor de `RecruitMenu` |
| 53 | construtor do menu | `RecruitMenu` | `RecruitMenu(int,Inventory,...)` | 164 | 14 campos lidos do buffer na ordem documentada |
| 54 | inventário do menu | `RecruitMenu` | `addPlayerInventory(Inventory)` | 102 | 27 slots + 9 hotbar |
| 55 | validade do menu | `RecruitMenu` | `stillValid(Player)` | 1 | sempre true; sem distância |
| 56 | shift+clique | `RecruitMenu` | `quickMoveStack(Player,int)` | 3 | devolve vazio; sem rota de transferência |
| 57 | tela inicial | `RecruitScreen` | `init()V` | 273 | ramifica apenas na flag de recrutado do destinatário |
| 58 | render de stats | `RecruitScreen` | `renderStats(GuiGraphics,int,int)` | 290 | saúde, armadura e duração; retrato vivo quando o ID resolve |
| 59 | ícones na tela | `RecruitScreen` | `renderSpellIcons(GuiGraphics,int,int)` | 128 | no máximo 8 ícones, duas colunas; ignora null/`none` |
| 60 | moldura de tier | `RecruitScreen` | `renderTierFrame(GuiGraphics,int,int)` | 76 | limite visual 1–4 |
| 61 | registro do payload | `NetworkHandler` | `onRegisterPayloads(...)` | 35 | play-to-server sob a versão de protocolo `"1"` |
| 62 | handle do packet | `PacketConfirmRecruit` | `handle(PacketConfirmRecruit,IPayloadContext)` | 14 | `enqueueWork` da operação |
| 63 | ações do handler | `PacketConfirmRecruit` | `lambda$handle$2(...)` | 209 | unrecruit → order → já recrutado → esmeralda → recruit/reabertura |
| 64 | contagem de esmeralda | `PacketConfirmRecruit` | `hasEnoughEmeralds(ServerPlayer,int)` | 63 | soma `Inventory.items` com `ItemStack.is(EMERALD)` |
| 65 | remoção de esmeralda | `PacketConfirmRecruit` | `removeEmeralds(ServerPlayer,int)` | 72 | percorre índices e `shrink(min(restante,count))` |
| 66 | codec encode | `PacketConfirmRecruit` | `lambda$static$0(FriendlyByteBuf,PacketConfirmRecruit)` | 36 | `writeInt` + três `writeBoolean` (7 bytes de campo) |
| 67 | codec decode | `PacketConfirmRecruit` | `lambda$static$1(FriendlyByteBuf)` | 23 | `readInt` + três `readBoolean` |
| 68 | type ID do packet | `PacketConfirmRecruit` | `<clinit>()V` | 33 | `ResourceLocation.fromNamespaceAndPath("acolyte","confirm_recruit")` + `StreamCodec.of` |
| 69 | gamerules | `ModGameRules` | `<clinit>()V` | 75 | cinco `GameRules$BooleanValue.create(true)` + `register` |
| 70 | init das gamerules | `ModGameRules` | `init()V` | 0 | chamado pelo construtor de `AcolyteMod` no PC 4 |
| 71 | regra de marcador demon | `DemonSpawnMarkerBlockEntity` | `tick(...)` | 251 | leitura em PCs 23–29; bloqueia só o tick estrutural |
| 72 | regra de marcador human | `TavernSpawnMarkerBlockEntity` | `tick(...)` | 145 | leitura em PCs 58–64; bloqueia só o tick estrutural |
| 73 | regra do merchant | `HornMerchantSpawner` | `tick(ServerLevel,ZZ)I` | 74 | leitura em PCs 37–43, depois da redefinição do timer |
| 74 | predicado demon | `ModUtils` | `checkDemonSpawnRules(...)` | 86 | gate da regra natural em PCs 15–28, somente com `ServerLevel` |
| 75 | predicado human | `ModUtils` | `checkHumanSpawnRules(...)` | 111 | mesmo gate natural em PCs 15–28 |

## 4. Fronteira funcional comprovada

A cadeia causal foi interrompida na fronteira observável. Os seis JSONs vivos foram lidos do JAR pinado e as 50 linhas de stats, slots e equipamento conferidas contra as tabelas das fichas: **0 divergências**. `exemple.json` é schema com comentários, não sétimo pool. IDs de perfil são ordinals por ordem de lista, não registry identities. `applyProfileStats` entrega valores-base ao host; dano final, quality→level, mana e cast pertencem a Iron's/vanilla. O prefixo `generic_skin/` de `getTextureLocation` vem da string de `makeConcatWithConstants`, enquanto os 42 PNGs e as constantes de fallback `plains/human0.png` foram confirmados no JAR e no dossiê de entidades.

No recrutamento, a interface define apenas defaults; `HumanEntity` sobrepõe preço e prazo. A confirmação recomputa o preço no servidor, exige `HumanEntity` e não acrescenta gate de distância/LOS. A expiração real de Human **libera sem descartar**, diferente do default da interface. Menu e packet são snapshots: nenhum deles carrega preço, duração ou UUID confiável do cliente. As cinco gamerules são lidas por consumidores específicos; os defaults `true` do registro não provam valores do mundo em execução.

A segunda leitura crítica corrigiu os PCs do `IRecruitableCompanion` após re leitura direta da interface (o parser tradicional captura apenas `class`, não `interface`), confirmou que o codec do packet está em `lambda$static$0`/`lambda$static$1` e não em métodos `encode`/`decode`, e revisou o gate natural de `checkDemonSpawnRules`/`checkHumanSpawnRules` para PCs 15–28 (métodos até 86 e 111). Nenhuma divergência material permaneceu.

`installed_artifact_identity=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `mutating_hook=NOT_VERIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`. Comparação física de hash exata: confirmada (evidência suplementar).
