# Ice Chamber no publisher 5.1

**Contrato técnico estático** · `alshanex_familiars:ice_chamber` · `STATIC_TECHNICAL_CATALOG_ONLY`

A sonda verifica tamanho, SHA-1 e SHA-256 dos três JARs distribuídos. A identidade da cópia instalada segue pendente. A prova dos consumidores compartilhados de dano, estátua, fragmentos e terreno se aplica a esses mesmos artefatos. [Selo de Ice Chamber](EXACT-5.1-ICE-CHAMBER.json) · [Auditoria dos consumidores em Ice Age](EXACT-5.1-ICE-AGE.md)

| JAR publisher | Arquivo | Bytes | SHA-1 |
|---|---:|---:|---|
| Alshanex 5.1 | [9681347](https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/9681347) | 27.068.800 | `063a3422929d55ff2d96f5a3b4822ef3d933ac8e` |
| Iron’s 3.16.4 | [9702219](https://www.curseforge.com/minecraft/mc-mods/irons-spells-n-spellbooks/files/9702219) | 13.900.016 | `6a3758ab1861176cebe5fb0b3b536a0b3f678213` |
| FamiliarsLib 2.1 | [9681334](https://www.curseforge.com/minecraft/mc-mods/familiarslib/files/9681334) | 817.995 | `01bc16e87f101c609e00c62d232470eb6eea1443` |

## Cast, mira e apresentação

`PetSpellRegistry.<clinit> @37–47` instancia `IceChamberSpell` e atribui `ICE_CHAMBER`. O construtor declara escola Ice, raridade EPIC, nível máximo 5 e cooldown de 15 s. O cast é `LONG`, com preparo base de 10 ticks. Os getters retornam alcance 30, dano `D = 1,5 × S` e congelamento adicional `F = trunc(15 × S)`, com `S` calculado pelo Iron’s. [Custos, fórmulas e integração](spells/ice-chamber.md)

`IceChamberSpell.onCast @4–10` pede `Utils.raycastForEntity` com alcance 30, checagem de blocos ativa e inflação de 0,15 nas caixas das entidades candidatas. O segmento começa nos olhos e segue a direção normalizada da mira. `RaycastBuilder.performRaycast @50–68` usa `ClipContext.Block.COLLIDER` e `Fluid.NONE` para recortar o fim do segmento. O filtro padrão `Utils.canHitWithRaycast` exige `isPickable` e `isAlive` e exclui espectadores. Aliados elegíveis entram na seleção. O builder expande a caixa do conjurador ao longo do segmento recortado e ordena as interseções retornadas pela distância à origem. Sem interseção de entidade, usa o resultado do clip de bloco. [Selo da seleção](EXACT-5.1-ICE-CHAMBER.json)

O cast solicita `RayOfFrostVisualEntity @16–37` e 50 flocos na posição do `HitResult @356–393` em qualquer ramo. O construtor do visual posiciona a origem 0,75 bloco abaixo dos olhos e guarda a distância dos olhos ao ponto atingido. `tick @0–20` pede descarte após `++tickCount > 15`. `shouldBeSaved` retorna falso. [Selo do visual](EXACT-5.1-ICE-CHAMBER.json)

## Resultado do impacto

| Resultado | Efeito solicitado |
|---|---|
| `ENTITY` | Em `@58–94`, tenta aplicar dano Ice `D`, com `freezeTicks = alvo.getTicksRequiredToFreeze() + F`, e descarta o retorno de `applyDamage`. A chamada de terreno em `@287–294` usa raio 3 e o `blockPosition()` da entidade selecionada, inclusive quando o ramo de estátua é pulado. |
| `BLOCK` | Em `@311–353`, converte as três coordenadas de `HitResult.getLocation()` com `d2i` e usa o `BlockPos` resultante como centro, com raio 3. A conversão trunca em direção a zero, o que importa para coordenadas negativas. |
| `MISS` | Segue para os efeitos visuais e para a chamada final de `AbstractSpell.onCast @404`. |

Quando `DamageSources.postHitEffects` recebe o evento pós-dano relevante, passa em `canFreeze` para o alvo e lê `freezeTicks > 0`, o Iron’s solicita adicionar `2 × (alvo.getTicksRequiredToFreeze() + F)` ao contador de congelamento. A duração efetiva precisa de confirmação em jogo. [Consumidor pós-dano](EXACT-5.1-ICE-AGE.md#congelamento-e-fragmentos)

O ramo de estátua `@95–173` exige `LivingEntity`, alvo fora do filtro de friendly fire, vida abaixo de 10% da máxima ou até o dano `D` recalculado, ausência do tipo `Player` e presença na tag `freezeable_entities`. Em `@179–284`, constrói `FrozenEntity`, grava o dano dos fragmentos e o timer de 200, aplica invisibilidade, chama `kill` e `remove` na vítima e tenta inserir a estátua. O resultado da inserção é descartado. A conversão de terreno usa o helper compartilhado `FrozenUtils.freezeSurroundingBlocks`, que opera em disco horizontal inclusivo com deslocamento Y de −3 a +3. [Estátua, fragmentos e terreno](EXACT-5.1-ICE-AGE.md)

## Rota de obtenção e reprodução

`station_only_roll` inclui `ice_chamber`. O filtro de `ArchmageRerollHelper.creatableSpells` aceita integrantes dessa tag na lista de magias ativas antes de consultar `allowCrafting` e `allowLooting`. O sorteio na estação ainda depende da raridade e dos demais filtros da operação. [Obtenção e Frostling](spells/ice-chamber.md)

Execute da raiz do repositório com Python 3 e `javap` do Java 21. Use os três JARs publicados da tabela e confira o resultado com o JSON versionado. [Sonda de Ice Chamber](../../../../docs/qa/alshanex_51_ice_chamber.py) · [Selo](EXACT-5.1-ICE-CHAMBER.json)

```bash
python3 docs/qa/alshanex_51_ice_chamber.py \
  --alshanex alshanex.jar --irons irons.jar --familiarslib familiarslib.jar --verify
```

`mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `mutation=NO_MUTATION`. A aceitação do cast e do dano, o sorteio real da estação, a autoria dos fragmentos, as proteções de terreno e a atribuição de Mastery seguem pendentes de QA. [Inventário publisher 5.1](PUBLISHER-5.1-INVENTORY.md)
