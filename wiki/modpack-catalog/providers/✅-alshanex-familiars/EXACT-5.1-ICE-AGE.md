# Ice Age no publisher 5.1

**Contrato técnico estático** · `alshanex_familiars:ice_age` · Alshanex 5.1, Iron’s 3.16.4 e FamiliarsLib 2.1.

O recorte verifica o tamanho, o SHA-1 e o SHA-256 dos três JARs publicados e sela os métodos, os recursos e os vínculos de bootstrap observados. A identidade física da cópia instalada continua pendente. [Selo 5.1](EXACT-5.1-ICE-AGE.json) · [Ficha de Ice Age](spells/ice-age.md)

| JAR publisher | Arquivo | Bytes | SHA-1 |
|---|---:|---:|---|
| Alshanex 5.1 | [9681347](https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/9681347) | 27.068.800 | `063a3422929d55ff2d96f5a3b4822ef3d933ac8e` |
| Iron’s 3.16.4 | [9702219](https://www.curseforge.com/minecraft/mc-mods/irons-spells-n-spellbooks/files/9702219) | 13.900.016 | `6a3758ab1861176cebe5fb0b3b536a0b3f678213` |
| FamiliarsLib 2.1 | [9681334](https://www.curseforge.com/minecraft/mc-mods/familiarslib/files/9681334) | 817.995 | `01bc16e87f101c609e00c62d232470eb6eea1443` |

## Canalização, alvo e IA

- **Registro e custo.** `PetSpellRegistry.<clinit> @24–34` instancia `IceAgeSpell` e atribui `ICE_AGE`. Em `MagicManager.lambda$tick$0 @159–210`, o caminho de jogador testa uma reserva de duas vezes o custo consultado para as origens que consomem mana. `AbstractSpell.castSpell` lê o custo do evento de cast para a operação de débito. [Fórmulas e custo](spells/ice-age.md)
- **Raio da onda.** `IceAgeSpell.onServerCastTick @5–51` soma 2 ao campo de instância `initialRadius` quando `(remaining + 1) % 10 == 0`. A onda é solicitada se o valor cabe em `R = 6 + 1,5L`. `onServerCastComplete @0–16` zera a variável. O registro usa a instância capturada em `lambda$registerSpell$0`, relevante para testar casts sobrepostos e cancelamentos. [Selo](EXACT-5.1-ICE-AGE.json)
- **Seleção.** `freezeAround @124–148` consulta a caixa do conjurador expandida em `(r, 4, r)`. As entradas dinâmicas `@129` e `@143` vinculam o predicado de aliança e linha de visão e o consumidor de dano. O consumidor aplica distância² estrita menor que `r²`, repete a checagem de aliança e exclui `FrozenEntity`. [Selo](EXACT-5.1-ICE-AGE.json)
- **Frostling.** `createAttackGoal @56–77` configura `ICE_AGE` em `setSingleUseSpell`, com espera sorteada de 400 a 600 ticks elegíveis. As conversões `f2i @74/76` dos limites padrão de qualidade do FamiliarsLib solicitam nível 0. `shouldAIStopCasting @2–9` testa distância² maior que 120. `getCompendiumSpells @77` inclui o mesmo ID já catalogado. [Selo](EXACT-5.1-ICE-AGE.json)

## Congelamento e fragmentos

O pedido de dano da onda usa a fonte Ice do Iron’s. `IceAgeSpell.getDamageSource @6–8` grava 80 em `freezeTicks`. No consumidor `DamageSources.postHitEffects @79–108`, o evento pós-dano para vítima que passa em `canFreeze` solicita a soma de 160 ao contador atual. [Selo](EXACT-5.1-ICE-AGE.json)

`lambda$freezeAround$1 @59–62` descarta o retorno do pedido de dano. O ramo `@133–187` compara a vida atual com 10% da vida máxima, em limite estrito, ou com o dano pedido, em limite inclusivo. Exclui jogadores e exige `freezeable_entities`. Em `@193–299`, o código solicita a estátua com dano de fragmento e timer de 200, aplica invisibilidade, chama `kill` e `remove` na vítima e tenta inserir a estátua. [Selo](EXACT-5.1-ICE-AGE.json)

`EntityRegistry.<clinit> @395–405` liga `frozen_entity` à fábrica de 0,5 × 0,5 bloco. `FrozenEntity.tick @70–137` atualiza dimensões quando necessário e solicita `hurt` ao fim da contagem. `hurt @26–38` solicita os fragmentos e descarta a estátua no ramo elegível. `spawnIcicleShards @0–178` cria oito `IcicleProjectile` com passo angular de 45°, movimento inicial nominal de 0,55 e dono resolvido. O projétil usa a fonte de Icicle quando atinge uma entidade. [Selo](EXACT-5.1-ICE-AGE.json)

## Terreno e ciclo do gelo

`freezeAround @153–161` fornece o bloco do conjurador e o raio inteiro. `FrozenUtils.freezeSurroundingBlocks @0–121` seleciona posições em disco horizontal inclusivo com deslocamento Y de −3 a +3. As faces podem ocupar vizinhos além desse recorte. [Selo](EXACT-5.1-ICE-AGE.json)

| Ramo | Escrita solicitada |
|---|---|
| `FrozenUtils @124–352` | Suporte de forma cheia, sem fluido e elegível pelas tags. Vizinhos que são ar ou pertencem a `freeze_destroyable` recebem `ice_surface_block`. Vizinhos com a superfície existente podem ganhar outra face. |
| `FrozenUtils @354–443` | Água vira gelo fosco. Blocos de `freeze_ignore` exigem `SPELL_GREIFING` para essa conversão. As duas posições imediatamente acima da origem são preservadas nesse ramo. |
| `FrozenUtils @446–481` | Lava vira magma. O ramo também preserva as duas posições imediatamente acima da origem. |

As cinco chamadas de `Level.setBlockAndUpdate` descartam o retorno. Os JSONs publicados de `freeze_ignore` e `freeze_destroyable` têm os mesmos bytes e são consultados em ramos distintos. A fábrica em `BlockRegistry.lambda$static$1 @32` habilita random ticks. `IceSurfaceBlock.randomTick @2–43` pede derretimento com chance de 1/2 por random tick recebido ou quando a luz de bloco supera `11 − getLightBlock`. `melt @4–38` remove o bloco em dimensão ultraquente ou escreve ar e notifica o vizinho. A duração efetiva depende da execução desses callbacks. [Selo](EXACT-5.1-ICE-AGE.json)

## Reprodução e limites

Execute da raiz do repositório com Python 3 e `javap` do Java 21. Os caminhos abaixo correspondem aos três arquivos da tabela. O modo `--verify` compara o resultado com o JSON versionado. [Sonda](../../../../docs/qa/alshanex_51_ice_age.py) · [Selo](EXACT-5.1-ICE-AGE.json)

```bash
python3 docs/qa/alshanex_51_ice_age.py \
  --alshanex alshanex.jar --irons irons.jar --familiarslib familiarslib.jar --verify
```

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `mutation=NO_MUTATION`. A aceitação dos casts pela IA, o débito de mana em sessões reais, o isolamento multiplayer, as proteções do terreno, a persistência da estátua e a atribuição de Mastery exigem QA. [Inventário publisher 5.1](PUBLISHER-5.1-INVENTORY.md)
