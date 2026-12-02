# End Mayhem no publisher 5.1

**Contrato técnico estático revalidado** · `alshanex_familiars:end_mayhem` · Alshanex 5.1, Iron’s 3.16.4 e FamiliarsLib 2.1.

O recorte compara os seis JARs usados nas duas versões do contrato. A sonda fixa tamanho, SHA-1 e SHA-256 de cada JAR e verifica o hash do selo histórico. A identidade física da cópia instalada continua pendente. [Selo 5.1](EXACT-5.1-END-MAYHEM.json) · [Selo histórico 4.0.3](EXACT-4.0.3-END-MAYHEM.json)

| Publisher atual | Arquivo | SHA-1 |
|---|---:|---|
| Alshanex 5.1 | [9681347](https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/9681347) | `063a3422929d55ff2d96f5a3b4822ef3d933ac8e` |
| Iron’s 3.16.4 | [9702219](https://www.curseforge.com/minecraft/mc-mods/irons-spells-n-spellbooks/files/9702219) | `6a3758ab1861176cebe5fb0b3b536a0b3f678213` |
| FamiliarsLib 2.1 | [9681334](https://www.curseforge.com/minecraft/mc-mods/familiarslib/files/9681334) | `01bc16e87f101c609e00c62d232470eb6eea1443` |

## Classes, comportamento e dano

**31/33 classes auditadas são byte-idênticas** às da prova anterior. São 13 do Alshanex, 17 do Iron’s e uma do FamiliarsLib. A paridade inclui a magia, o efeito, os registros, as sete variantes de projétil e os caminhos auditados do host para cast, custo, friendly-fire e dano. Os JSONs `ender_magic` e `fire_field` preservam `exhaustion=0.0` e `scaling=when_caused_by_living_non_player`. A tag `irons_spellbooks:ender_magic`, a tag `neoforge:is_magic` e as quatro tags de magias do Dragon Warrior também têm bytes idênticos. [Parâmetros e variantes](spells/end-mayhem.md)

O predicado de `EndMayhemEffect.applyEffectTick` captura o portador em `aload_1 @27`. A entrada dinâmica em `@28` resolve o bootstrap de `LambdaMetafactory` para `lambda$applyEffectTick$0(LivingEntity,LivingEntity)Z`. A consulta de `LivingEntity @33` usa esse predicado e a caixa expandida em `(10,4,10)`. O helper de friendly-fire recebe candidato e portador nessa ordem e o filtro exige distância² menor que 100. O loop usa a ordem retornada e aplica o teto `A+10`. Cada variante mantém o seu caminho de colisão e dano. [Selo 5.1](EXACT-5.1-END-MAYHEM.json) · [Offsets e geometria históricos](EXACT-4.0.3-END-MAYHEM.md)

## Dragon Warrior e compêndio

| Classe alterada | Prova dentro do recorte |
|---|---|
| `DragonWarriorPetEntity` | `registerGoals ()V` e `createAttackGoal (FF)` conservam os corpos comparados. A rota `initializeAttackGoal(2)` continua chamando `createAttackGoal`. A configuração de `MAYHEM` em `setSingleUseSpell @200` mantém o atraso pedido de 2.000 a 2.400 ticks e converte os limites de qualidade em nível inteiro. |
| `AbstractSpellCastingPet` | Oito métodos preservam instruções e metadados de execução no recorte, incluindo qualidade, dono, aliança, inicialização e atualização do goal. Os dois intervalos padrão de qualidade continuam produzindo nível pedido 0. A classe adiciona a interface `LayerColorHolder`. |

A comparação conserva descritor, flags, offsets, operandos tipados, bootstrap usado, tamanho do código e tabela de exceções. O censo preserva as dez classes do Alshanex com referências tipadas a `MAYHEM` no recorte. As mudanças de ciclo de vida, roster, `tick`, NBT e atributos do familiar na biblioteca limitam as conclusões à cadeia estática observada.

`DragonWarriorPetEntity.getCompendiumSpells @96–107` lê `PetSpellRegistry.MAYHEM` para incluir a magia na lista apresentada. `FamiliarCompendium.spellsOf @9` chama o método na referência do pet. As instruções `@38–53` excluem `null` e `NONE`, leem o ID de cada magia e o inserem num conjunto. Esse consumidor apresenta um registro já contado no catálogo. [Métodos e hashes](EXACT-5.1-END-MAYHEM.json)

## Reprodução

Execute da raiz do repositório com Java 21 e os JARs publisher das duas versões nos caminhos abaixo. A CI baixa os seis arquivos e exige igualdade com o relatório versionado. Os testes verificam que o comparador preserva o tipo do operando e o destino do bootstrap ao normalizar índices da constant pool. [Sonda](../../../../docs/qa/alshanex_51_end_mayhem.py) · [Workflow](../../../../.github/workflows/alshanex-51-end-mayhem.yml)

```bash
python3 docs/qa/alshanex_51_end_mayhem.py \
  --alshanex alshanex-5.1.jar --old-alshanex alshanex-4.0.3.jar \
  --irons iron-3.16.4.jar --old-irons iron-3.16.3.jar \
  --familiarslib familiarslib-2.1.jar --old-familiarslib familiarslib-1.7.1.jar \
  --verify
```

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `mutation=NO_MUTATION`. A aceitação pela IA, o dano efetivo, a deduplicação de Mastery e a compatibilidade do modpack em jogo seguem pendentes. [Inventário publisher 5.1](PUBLISHER-5.1-INVENTORY.md)
