# Fire Fist

**✅ Contrato técnico estático** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

Fire Fist lança três projéteis paralelos a partir da direção da mira. O impacto em bloco pode solicitar uma explosão de raio escalável. O dano manual de área usa duas caixas de expansão fixa, uma para impacto em bloco e outra para impacto em entidade. [Auditoria dos três JARs](../EXACT-5.1-FIRE-FIST.md)

| Identidade | Valor |
|---|---|
| Magia | `alshanex_familiars:fire_fist` |
| Binding | `PetSpellRegistry.HIKEN` → `spells.HikenSpell` |
| Projétil | `alshanex_familiars:hiken` · `HikenEntity` |
| Identidade e versão | Alshanex publisher 5.1 · CF 1171602/9681347 · SHA-1 `063a3422929d55ff2d96f5a3b4822ef3d933ac8e` |
| Dependências auditadas | Iron’s 3.16.4 e FamiliarsLib 2.1 |
| Contagem | `COUNTED_EXACT` · uma magia do provider. A execução pelo familiar usa o mesmo ID. |

## Parâmetros, custo e alvo

| Campo | Contrato do bytecode |
|---|---|
| Escola e progressão declaradas | Fire · RARE · máximo 5 |
| Preparação | `LONG` com 10 ticks de base. O cálculo efetivo usa o atributo de cast do Iron’s e seu soft cap. |
| Mana | `trunc((60 + 15 × (L−1)) × MANA_MULTIPLIER)`. Eventos e origem do cast governam o débito aceito. |
| Cooldown | 20 s declarados. `getSpellCooldown` consulta `COOLDOWN_IN_SECONDS × 20` e trunca, antes do processamento de cooldown do host. |
| Poder | Para um conjurador vivo, `S = L × POWER_MULTIPLIER × SPELL_POWER × poder da escola`, com os arredondamentos do Iron’s. |
| Dano e raio | `D = 5 + 5 × S`. `getUniqueInfo` exibe `D/3`, valor gravado em cada um dos três projéteis. `getRadius = 2 + trunc(S)`. |
| Seleção inicial | Direção de olhar do conjurador, sem busca inicial de um alvo vivo. As vítimas são resolvidas pela colisão e pelas consultas de área. |
| Corpo e velocidade | Registro 2 × 2 blocos. Velocidade nominal 1,15 bloco/tick na direção recebida, sem gravidade. |

Em `S=1`, cada projétil pede cerca de 3,33 de dano na área manual, e o raio fica em 3. Com `S=5`, cada um pede 10 e o raio fica em 7. O resultado líquido depende do caminho de impacto, do host e da vítima. Os três projéteis e a explosão opcional podem alcançar sobreposições.

`HikenSpell.onCast @17–153` cria três `HikenEntity` com o conjurador como owner. A origem usa a posição dos olhos, meio bloco para frente e meia altura do ator subtraída em Y. As posições laterais são 0, 0,5 e 1 bloco no mesmo sentido. Todos usam a direção de olhar, sem abertura angular própria. `setDamage @76`, `setExplosionRadius @88` e `setInfinitePiercing @147` antecedem `addFreshEntity @153`, cujo retorno é descartado. Depois roda o callback base do Iron’s.

O Iron’s controla checks pré-cast, mana, eventos, cooldown e autorização por origem. `allowCrafting` e `allowLooting` do Alshanex retornam falso. A obtenção do cast de jogador por outras vias segue sem validação física. `ScorcherPetEntity` injeta HIKEN no `WizardAttackGoal` como spell de uso único por instância de goal, com atraso sorteado de 400–500 em ticks elegíveis. Os intervalos de qualidade padrão são convertidos em inteiros, produzindo nível pedido 0 nessa rota. A conclusão depende dos gates do goal e do host. [Rota de IA e offsets](../EXACT-5.1-FIRE-FIST.md#rota-do-scorcher)

## Impacto, dano e ciclo de vida

| Colisão | `HikenEntity.onHit(HitResult)` |
|---|---|
| Bloco | No servidor, pode solicitar `Explosion` com potência `R/2`, fogo e `DESTROY` quando a config `SPELL_GREIFING` está ativa e `ExplosionEvent.Start` é aceito. O caminho manual consulta a caixa do projétil inflada em **3**, exige owner e continua após o ramo de explosão. Pede descarte ao final. |
| Entidade | No servidor, consulta a caixa do projétil inflada em **2** e não pede descarte nesse ramo. A posição do ponto de impacto não substitui a caixa consultada. O evento de impacto de entidade do host governa a entrada no callback. |

Nos dois caminhos, a área manual testa se a candidata está viva, se é o owner e se está aliada ao owner pelo teste unilateral. Ela solicita `LivingEntity.hurt` com fonte de HIKEN e dano armazenado. O retorno booleano é descartado, seguido de pedido de impulso de magnitude 1 para fora e escrita de **200 fire ticks**. O tipo da source pela escola padrão é `irons_spellbooks:fire_magic`. O teste de colisão herdado e o filtro de área classificam alvos em momentos diferentes. O raio `R` alimenta a explosão opcional e a apresentação de impacto. As expansões **3** e **2** são constantes no corpo.

O limite de vida herdado pede descarte quando `tickCount > 300`. Antimagia, colisão de bloco, eventos e contexto de ticking podem encerrar o voo. O override de entidade segue sem descarte ou consumo local de pierce, de modo que a multiplicidade efetiva precisa ser observada. Dano aceito, fogo, blocos afetados e proteção de mundo dependem do host. [Regras de movimento e colisão](../EXACT-5.1-FIRE-FIST.md#trajetória-e-impacto)

## Integração e validação

Alshanex controla a criação dos projéteis e o impacto. Iron’s controla admissão e custo. RPG Skill Tree e Enshrouded podem usar os valores documentados para modelar tamanho, dano, escala, tempo e filtros de alvo. Uma integração futura precisa atribuir o cast antes de deduplicar explosão, área manual e colisões repetidas para Mastery.

A sonda reproduz a análise do publisher nas versões declaradas. A igualdade de bytes com a cópia instalada está pendente. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `mutation=NO_MUTATION`. [Identidade do pacote e reprodução](../EXACT-5.1-FIRE-FIST.md)
