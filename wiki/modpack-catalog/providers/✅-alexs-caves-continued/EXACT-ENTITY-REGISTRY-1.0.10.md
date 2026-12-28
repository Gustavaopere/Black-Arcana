# Entidades vivas — Alex's Caves Continued 1.0.10

O [mapa de registro](EXACT-ENTITY-REGISTRY-1.0.10.json) cruza **43 IDs com ovo**, suas fábricas de dimensões e atributos e os hashes das classes com o [manifesto histórico 1.1.3](ARTIFACT-CATALOG-MANIFEST-1.1.3.json). Em 36 casos o hash da classe principal coincide e em sete difere. Igualdade de uma classe não garante paridade das dependências. As conclusões funcionais desta revisão referem-se somente à versão 1.0.10.

## Origem e reprodução

A [modlist do RPG](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md) registra em #019 o arquivo `alexscaves-1.0.10-neoforge+1.21.1.jar`. O [dossiê](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/World%20Gen/%E2%9C%85-alexs-caves-continued%20v1.0.10.md) indica o mesmo SHA-1 do [publisher, arquivo 8856293](https://edge.forgecdn.net/files/8856/293/alexscaves-1.0.10-neoforge%2B1.21.1.jar), `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`. São 75.279.314 bytes, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`.

No JDK 21, a partir da raiz do repositório e com `JAR` apontando para esse arquivo, conferir os pontos de referência com os comandos abaixo. O último aceita uma lista de IDs separados por vírgula.

```sh
sha1sum "$JAR"
sha256sum "$JAR"
javap -classpath "$JAR" -p -v com.github.alexmodguy.alexscaves.server.item.ACItemRegistry
javap -classpath "$JAR" -p -v com.github.alexmodguy.alexscaves.server.entity.ACEntityRegistry
python3 docs/qa/alexscaves_1010_entity_probe.py --jar "$JAR" --javap "$(command -v javap)" --manifest113 'wiki/modpack-catalog/providers/✅-alexs-caves-continued/ARTIFACT-CATALOG-MANIFEST-1.1.3.json' --entities atlatitan,boundroid
```

## Como interpretar os números

- `ACItemRegistry.<clinit>` carrega o nome em `egg_offset` e o supplier do tipo antes de chamar `spawnEgg`. O bootstrap da concatenação em `spawnEgg` @4 gera `spawn_egg_` seguido do nome. O ovo é um caminho de criação da criatura. Não prova disponibilidade em Survival nem atribuição de ataques ao usuário.
- `ACEntityRegistry.<clinit>` usa o mesmo nome em `entity_offset` na chamada de registro. A lambda indicada pelo manifesto fornece a largura e altura (blocos) passadas a `EntityType.Builder.sized`. São dimensões iniciais. Crescimento, pose, partes destacadas e escala em runtime podem alterar a geometria usada por um ataque.
- `ACEntityRegistry.initializeAttributes` liga o tipo à fábrica `createAttributes()` em `attribute_factory_offset`. O mapa contém somente valores adicionados expressamente pela fábrica. Valores herdados não se presumem zero. `FOLLOW_RANGE` é atributo de seguimento e `MOVEMENT_SPEED` é entrada do controlador de movimento. Não utilizar o primeiro como raio de acerto nem o segundo como velocidade fixa em blocos por tick.
- Há 44 chamadas de fábricas de atributos para esses registros. `BOUNDROID_WINCH` @64–81 reutiliza `BoundroidEntity.createAttributes` @75 e acompanha o Boundroid. O guincho não tem outro ovo e é tratado como parte da mesma mecânica. Para entidades derivadas como projéteis, segmentos e nuvens, seguir a ficha do produtor.

`STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. Os hashes e offsets provam o recorte do artefato publicado. Resolução de tags, configuração efetiva, inserção no mundo e aceitação dos eventos exigem teste no servidor.
