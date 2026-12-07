# AddShaderEffectPacket — payload Ace's Spell Utils 1.2.7.2

**CustomPacketPayload.Type:** `aces_spell_utils:add_shader_effect` · **Direção:** S2C `playToClient` · **Protocolo do registrar:** `4.0.0` opcional · **Estado:** ✅ contrato estático source-pinned delimitado; binário/QA/host não homologados.

## Fonte e codecs

- [`AddShaderEffectPacket.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/network/AddShaderEffectPacket.java) define `TYPE`, `STREAM_CODEC`, construtores de read/write e `IPayloadContext`.
- O [`PayloadHandler.register`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/network/PayloadHandler.java) usa `RegisterPayloadHandlersEvent`, `event.registrar("aces_spell_utils").versioned("4.0.0").optional()`, `playToClient(TYPE, STREAM_CODEC, handle)`. Nenhum `playToServer` é registrado no mesmo arquivo. Contrato **S2C de apresentação**, não autoridade de cast ou dano.
- **Payload e ordem dos campos:** Dois campos `String modid` e `String location`, escritos com `writeUtf` e lidos com `readUtf` na mesma ordem; `CustomPacketPayload.codec(write, new)`.

## Efeito e consumidores

`handle(packet, IPayloadContext)` chama `context.enqueueWork(() -> PayloadHandler.handleClientBoundShaderEffect(packet.modid,packet.location))`. No cliente, usa `Minecraft.getInstance().gameRenderer.loadEffect(ResourceLocation.fromNamespaceAndPath(modid, location))` se houver `LocalPlayer`.

**Targeting e parâmetros:** Cliente receptor conectado; sem seleção de entidade/alvo de magia, alcance, custo, cooldown ou dano. O path é endereço do recurso visual, não mira.

**Risco/limite do contrato:** Nenhuma whitelist/validação explícita de namespace/path está nesta classe. O shader é substituição/estado visual do cliente; não pressupor sucesso de `loadEffect` ou existência de resource pack. Não despachar como intento de cast.

## Boundary de integração, proveniência e aceitação

- A Ace é autoridade sobre a apresentação, o decoder e os handlers da Ace; Iron's e outros providers conservam casting/custos host-native. Black Arcana mantém servidor como autoridade sobre seus próprios hits, target, mana, Strain, Corruption, Arcane Danger e WorldEffectPolicy. RPG Skill Tree não pode usar visual S2C como evento de Mastery.
- Não copiar payload class/codec para outro mod; se for necessária compatibilidade, comprovar API e versão no JAR exato, handshake opcional, lados e formato dos campos. Sem hook mutador corroborado: **fail-closed**.
- Source: `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`, release `1.2.7.2-1.21.1`; JAR da modlist `aces_spell_utils-1.2.7.2-1.21.1.jar` (SHA-1 anotado `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, sem prova classfile). Dependência `build.gradle` Iron's `3.16.2`; host instalado `3.16.4`: não testado.
- **Aceitação:** handshake S2C do protocolo 4.0.0, decode com entradas válidas/inválidas, recebimento em side cliente, load/unload/relog, duração/cancelamento de VFX e interop render. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutation=NO_MUTATION`. **0 spells autônomos novos**.

## Contrato técnico estático — revisão 05/12/2026

- **Identidade:** Ace's Spell Utils / `aces_spell_utils`, Minecraft 1.21.1, NeoForge, Java 21; versão instalada `1.2.7.2-1.21.1` segundo [modlist ordinal #003](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`, release [8789930](https://www.curseforge.com/minecraft/mc-mods/aces-spell-utils/files/8789930), SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca` e SHA-256 `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be` de proveniência publisher conforme [evidência anterior](../EVIDENCE-AND-PROVENANCE.md). A modlist também atualizou o host Iron's (#342) para 3.16.4; fonte Ace compila contra 3.16.2, sem paridade de host inferida.
- **Ativação e consumidor:** Construtor (String modid,String location), construtor (FriendlyByteBuf) e write(FriendlyByteBuf) com dois UTF; handle(packet, IPayloadContext) agenda handleClientBoundShaderEffect(String,String). LocalPlayer nulo impede loadEffect(ResourceLocation.fromNamespaceAndPath(modid,location)).
- **Parâmetros:** TYPE aces_spell_utils:add_shader_effect; protocolo opcional 4.0.0, playToClient; campos modid, location nessa ordem; nenhuma whitelist local ou duração.
- **Targeting:** Receptor é o cliente para o qual produtor enviar o pacote; nenhum alvo/raio/hitbox de combate. O construtor público permite producer externo; escolha de destinatário cabe ao chamador, não ao codec.
- **Custos e efeitos:** Nenhuma mana, cooldown, dano, cura ou cast. N/A para custo de recurso mágico. Não há timer próprio no handler.
- **Autoria, estado e persistência:** Estado de shader do cliente é mutado se houver LocalPlayer, sem persistência própria ou atribuição de dano. Sucesso de renderer/resource e handshake do host não observados.
- **Interoperabilidade:** Registrar apenas S2C; ponto observável codec/handler e GameRenderer. Não transformar visual em intenção de cast nem reconhecer Mastery por packet. Encerramento separado em [remove](remove_shader_effect.md). `NO_MUTATION`, fail-closed.
- **Validação reproduzível:** fontes oficiais relidas no commit `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`: [AddShaderEffectPacket.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/network/AddShaderEffectPacket.java), [PayloadHandler.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/network/PayloadHandler.java). Localizar os símbolos, condições e valores acima; confrontar os caminhos e hashes de origem no [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). O contrato certifica somente a cadeia causal declarada da fonte pinada para este objeto, grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; SHA do JAR é proveniência da release, sem nova inspeção de bytecode nem comprovação de equivalência dos métodos. Config/datapack instalado, linkage host 3.16.4 e QA física não verificados. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
