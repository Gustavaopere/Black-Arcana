# End Mayhem

**✅ Contrato técnico estático** · Alshanex’s Familiars 5.1 · baseline histórica 4.0.3 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O cast solicita um efeito no próprio conjurador. Durante sua duração, o efeito procura entidades próximas e solicita um portal visual e um projétil para cada posição selecionada da lista. Há sete variantes de projétil no sorteio. Dano, colisão, área e deslocamento seguem os consumidores específicos e o host Iron’s. [Prova e reprodução](../EXACT-4.0.3-END-MAYHEM.md)

| Identidade | Valor |
|---|---|
| Registro da magia | `alshanex_familiars:end_mayhem` · `PetSpellRegistry.MAYHEM` |
| Classe | `net.alshanex.alshanex_familiars.spells.EndMayhemSpell` |
| Efeito registrado | `alshanex_familiars:end_mayhem` · `EffectRegistry.MAYHEM` · categoria HARMFUL |
| Tipo e progressão | LONG · escola Ender · raridade mínima RARE · nível máximo declarado 8 |
| Contagem semântica | `COUNTED_EXACT` · uma magia do provider |

## Revalidação no publisher 5.1

O contrato estático foi revalidado para Alshanex 5.1, Iron’s Spells 3.16.4 e FamiliarsLib 2.1. Das 33 classes do recorte histórico, 31 têm os mesmos bytes, incluindo o spell, o efeito, as duas registries e as sete variantes de projétil. Nos dois classfiles alterados, `DragonWarriorPetEntity` e `AbstractSpellCastingPet`, a comparação confirma os métodos do goal e os helpers de qualidade, dono e aliança usados neste recorte. As definições de dano `ender_magic` e `fire_field` e as tags auditadas preservam os mesmos bytes. [Evidência 5.1 e reprodução](../EXACT-5.1-END-MAYHEM.md)

O Dragon Warrior mantém o atraso pedido de 2.000 a 2.400 ticks e a conversão dos intervalos de qualidade padrão para nível pedido 0. Na 5.1, `getCompendiumSpells` também inclui `MAYHEM` na lista consultada por `FamiliarCompendium.spellsOf`. A apresentação usa o mesmo ID listado nesta ficha. A cadeia de atributos, o ciclo de vida do pet e a execução efetiva pela IA seguem pendentes de validação em jogo.

## Sete eixos do contrato histórico revalidado

| Eixo | Contrato documentado |
|---|---|
| Identidade | JAR Alshanex 4.0.3, publisher `1171602/8675568`, SHA-1 `e5051c2385a426d05bf203ba8081a23d891f6686`. O host examinado é Iron’s 3.16.3, publisher `855414/8680204`, SHA-1 `017fd8140c477f9ae602cf95594f1c23bef1d6e3`. |
| Comportamento | `onCast` adiciona MAYHEM ao caster. `EndMayhemEffect` processa a lista de alvos quando a duração restante é múltipla de 30 e solicita os spawns nativos. |
| Parâmetros | Amplificador, duração, limite de alvos e dano solicitado seguem as fórmulas abaixo. `getAmplifierForLevel` é privado. O getter de duração é público e não há getter próprio de raio nesta classe. |
| Targeting | Consulta de LivingEntity na caixa do portador expandida por `(10,4,10)`, filtro de friendly-fire do Iron’s e distância quadrática estrita menor que 100. A seleção preserva a ordem da lista retornada. |
| Custos | Mana nominal do host deriva de base 70 e incremento 10 por nível acima do primeiro. Cast base 40 ticks e cooldown declarado 120 s têm aplicação efetiva condicionada às fórmulas, configurações e eventos do host. |
| Integração | Alshanex mantém efeito, sorteio e projéteis próprios. Iron’s mantém preparação, custo, cooldown, poder, dano e classes herdadas. `mutating_hook=NOT_VERIFIED`. |
| Validação | Hashes, classes, descritores e âncoras de execução constituem a prova estática. Cliente/servidor do pack, atribuição, colisões, dano aceito e efeitos de mundo permanecem `physical_qa=NOT_TESTED`. |

## Fórmulas efetivas e dano exibido

Use `L` para o nível, `M` para `MANA_MULTIPLIER` e `P(c)` para o poder do caster. No Iron’s 3.16.3, `getEntityPowerMultiplier(c)` calcula o produto `POWER_MULTIPLIER × SPELL_POWER(c) × SchoolType.getPowerFor(c)`. Com caster null, esse método retorna o multiplicador configurado da magia. O helper de dano de End Mayhem possui seu próprio fallback P=1 para portador null.

| Grandeza | Fórmula ou valor no caminho examinado |
|---|---|
| Mana consultada | `trunc((70+10×(L−1))×M)`, em `AbstractSpell.getManaCost @0–29` |
| Amplificador gravado no efeito | `A=8+trunc((L−1)×P_cast)`, em `getAmplifierForLevel @0–14` |
| Duração inicial do efeito | `T=trunc((20+2×(L−1)×P_cast)×20)` ticks, em `getDurationTicks @0–19` |
| Limite de posições da lista | `A+10`, usado em `subList(0,min(size,A+10))` |
| Dano solicitado ao projétil | `D=7+(A−7)×P_tick`, em `EndMayhemEffect.getDamageFromAmplifier @0–34`, seguido de `setDamage @347` |
| Cast efetivo LONG | `round(40×float(2−softCapFormula(CAST_TIME_REDUCTION)))` com caster, em `getEffectiveCastTime @0–54` |
| Cooldown consultado | `trunc(COOLDOWN_IN_SECONDS×20)`, valor declarado de referência 2400 ticks antes do processamento de cooldown do host |

Para o exemplo aritmético `M=P_cast=P_tick=1`, L1 produz mana 70, A8, T400 ticks e D8. L8 produz mana 140, A15, T680 ticks e D15. São derivações estáticas com esses fatores, sem captura da configuração efetiva do pack. Os casts numéricos e a multiplicação usam os tipos e arredondamentos do bytecode.

`getUniqueInfo @11–20` calcula o mesmo helper de dano a partir do amplificador consultado naquele momento e o formata com precisão 2. Também mostra raio 10 e duração derivada de T. O efeito mantém A da aplicação, enquanto o dano de cada processamento consulta novamente o poder do portador. Mudanças de atributos durante o efeito podem separar o snapshot do display do valor solicitado aos projéteis. D é o valor escrito em `setDamage`. Dano aceito, multiplicidade de hits, resistências, áreas secundárias e deslocamentos são fechados por cada variante e pelos consumidores Iron’s. [Cadeias por variante](../EXACT-4.0.3-END-MAYHEM.md)

## Preparação, admissão e aplicação

`attemptInitiateCast` do host é server-side. Verifica cast em andamento, `canBeCastedBy`, condições pré-cast e cancelamento de `SpellPreCastEvent` antes de iniciar `MagicData`, guardar o item e chamar `onServerPreCast`. A admissão consulta modo Adventure quando configurado, aprendizado, origem do cast, recast, mana e cooldown, com ramos próprios para creative. End Mayhem herda `checkPreCastConditions=true`. Seus overrides `allowCrafting=false` e `allowLooting=false` limitam essas vias de aquisição. A presença do registro não comprova obtenção Survival por outro caminho.

Em `castSpell`, o host posta `SpellOnCastEvent`, usa o custo e nível resultantes e decide o débito por `CastSource.consumesMana`, recast e configuração creative. O callback da magia ocorre depois dessa fase. Cooldown passa pelo manager nativo. O cast base 40 não substitui o cálculo de cast efetivo. Black Arcana não deve repetir essas operações nem contornar o evento de preparação.

`EndMayhemSpell.onCast @5–26` solicita `MobEffectInstance(MAYHEM,T,A,false,false,true)` no caster, com partículas do status ocultas e ícone visível. Descarta o booleano de `addEffect @29` e chama `AbstractSpell.onCast @38`, que encaminha o som de conclusão. Aplicação, imunidade, merge de status e renovação dependem do host. O próprio callback não reserva uma segunda transação ou fornece um token de ação aceita para Mastery.

O uso por familiar também tem consumidor identificado. `DragonWarriorPetEntity.createAttackGoal(FF) @179–200` entrega MAYHEM a `WarlockAttackGoal.setSingleUseSpell`, com 2000/2400 e os dois floats convertidos em int. O host usa esses pares para o sorteio de atraso inicial e nível da habilidade. Os dois intervalos padrão de qualidade do FamiliarsLib, 0,1–0,3 e 0,4–0,6, produzem um pedido de nível 0 nessa conversão. O caminho inspecionado de `SpellData` preserva o inteiro. A aceitação do cast pela IA continua em QA. São parâmetros do goal, separados do cooldown do cast.

## Seleção e friendly-fire

`shouldApplyEffectTickThisTick(II)Z` testa a duração restante módulo 30. `applyEffectTick @15–33` consulta a caixa expandida e o predicado exige distância² menor que 100. Depois usa os primeiros candidatos até o limite A+10. Não há ordenação própria por distância, teste de linha de visão ou gate explícito de alive no predicado observado.

A chamada do predicado é **`DamageSources.isFriendlyFireBetween(candidato,portador)`** em `lambda @0–2`. O helper Iron’s primeiro substitui cada `IMagicSummon` por seu summoner quando disponível. Consulta veículo comum `@62`, PvP de dois Players `@96`, regras de team `@118–136` e, quando não há team no primeiro argumento, `candidato.isAlliedTo(portador) @139`. A orientação dos argumentos importa no fallback.

Para pets de FamiliarsLib 1.7.1, `AbstractSpellCastingPet.isAlliedTo` delega também a `isAlliedHelper`. Esse helper aceita o próprio summoner `@11–23` e outro pet com summoner não-null idêntico `@145–161`. O resultado participa do filtro quando esse fallback é alcançado. O ramo anterior de team e as interfaces efetivamente implementadas continuam relevantes. A exclusão de self depende da chamada Minecraft de veículo comum. No snapshot mapped local inspecionado, ela compara identidade de `getRootVehicle` nos offsets 1/5/8, incluindo self e objetos normalizados para o mesmo summoner. Esse snapshot local não constitui pin CI do Minecraft nem prova de equivalência do host físico.

## Projéteis e significado do efeito

Cada alvo selecionado recebe uma tentativa de portal visual e outra de projétil `@291–356`. A posição é amostrada na hemisfera superior de raio 10 em torno do centro corporal do alvo, e a direção normalizada aponta para esse centro. O helper usa `nextInt(20)+1`. Os números abaixo descrevem o sorteio próprio, sem prometer colisão ou dano aceito.

| Sorteio | Variante e consequência a verificar no contrato específico |
|---|---|
| 1 | Dragon Egg, com área e DragonCircle derivado de `AoeEntity`, incluindo fonte de dano `FIRE_FIELD` |
| 2 | Chorus Flower, com dano e tentativas de teleporte sujeitas ao evento NeoForge e ao host |
| 3–6 | End Stone, com callbacks próprios de dano e impulso |
| 7–9 | Purpur Bricks, com callbacks próprios de dano e impulso |
| 10–12 | Purpur Pilar, com callbacks próprios de dano e impulso |
| 13–16 | `MagicArrowProjectile` do Iron’s |
| 17–20 | `MagicMissileProjectile` do Iron’s |

Os projéteis customizados chamam callbacks da superclasse antes de seus efeitos próprios. Os retornos dos spawns do efeito são descartados. A análise completa de colisão, lifetime, owner, área, teleporte, descarte e dano por variante está vinculada ao [relatório específico](../EXACT-4.0.3-END-MAYHEM.md). O nome `FIRE_FIELD` identifica a fonte de dano observada. Incêndio, destruição de terreno e permissão de região exigem seus consumidores concretos. Teleporte e impulso alteram o estado das entidades e tornam a integração sensível a políticas de mundo e PvP.

## Integração e limites

Atores, vítimas e fontes de dano preservam a autoria nativa. Cast, status, seleção de alvo, portal visual, projétil e tick de área são fases da mesma cadeia. O evento utilizável para progressão ainda requer um boundary causal e deduplicação comprovados. RPG Skill Tree e Enshrouded podem consultar estes parâmetros para planejamento de perks, com mutações e execução sujeitas ao contrato do provider. WorldEffectPolicy Black Arcana não intercepta automaticamente os callbacks internos de outro mod.

QA físico deve cobrir início cancelado, cast interrompido, efeito recusado/renovado/removido, mudança de poder durante o status, team/friendly-fire, caster e pets de mesmo dono, bordas de distância, variantes, dano aceito e teleportes cancelados. Save, unload, morte, logout e uso por Dragon Warrior também exigem observação no pack. `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `mutation=NO_MUTATION`. O catálogo estático individual não homologa o universo integral do provider. [Proveniência, descritores e reprodução](../EXACT-4.0.3-END-MAYHEM.md)
