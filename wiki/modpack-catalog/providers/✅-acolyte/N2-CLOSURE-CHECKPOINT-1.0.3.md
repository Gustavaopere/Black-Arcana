# Reconciliação estática Nível 2 — Acolyte 1.0.3

Estado: **prova de universo semântico reconciliada; registro no ledger e índices ainda pendentes de publicação e CI.**

- Base Black Arcana: `72ddfd6dccc153cb1d27ab8c483ad6639a2625b2`.
- Modlist e dossiê: `Gustavaopere/neoforge-rpg-skilltree@ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd`; versão declarada 1.0.3.
- Publisher: acolyte-1.0.3.jar, 621837 bytes; SHA-1 ad0abc821f3f8a6573ac19a50970fc1bc46b4275; SHA-256 73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256.
- [Manifesto](ARTIFACT-CATALOG-MANIFEST-1.0.3.json) e [fechamento documental](ARTIFACT-CATALOG-CLOSURE-1.0.3.md): 359 arquivos, 93 classes, 74 fichas; todos os objetos referenciados pelo manifesto.
- Comparação na revisão acima: conjuntos de caminhos das 74 fichas da árvore Git, manifesto e certificados idênticos; zero caminhos de evidência ausentes; 74 certificados COMPLETE_PERK_READY com o mesmo SHA-256. PR [#1361](https://github.com/Gustavaopere/Black-Arcana/pull/1361) preservou os selos; [auditor publisher](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47684220020) e [índices](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47684219963) aprovados naquele HEAD, não neste.
- O universo relevante do artefato publicado possui prova documental e contratos estáticos individuais. Não se afirma identidade instalada canônica, equivalência a source, config efetiva, QA física, ou integração mutadora. NO_MUTATION / fail-closed.

## Alteração canônica pendente

Adicionar somente o registro abaixo em `providers` do ledger (não substituir objetos, preservar todas as mudanças concorrentes); atualizar as frases históricas de README e fechamento publisher que ainda negam universo estático, mantendo flags individuais e gates publisher; executar gerador/checker existentes e CI. O envio integral do ledger de 5.188.082 caracteres falhou com erro HTTP/2; sandbox sem resolução DNS do GitHub. Este checkpoint não altera o status do ledger e não autoriza merge parcial.

```json
{
  "✅-acolyte": {
    "universe_closed": true,
    "evidence": "wiki/modpack-catalog/providers/✅-acolyte/ARTIFACT-CATALOG-CLOSURE-1.0.3.md",
    "version": "1.0.3",
    "artifact_sha1": "ad0abc821f3f8a6573ac19a50970fc1bc46b4275",
    "artifact_sha256": "73fe745bbb0016fbc00af9ba14c0ecfe0a1d8a7d72a7892557739182b3486256",
    "artifact_size_bytes": 621837,
    "claim_scope": "STATIC_TECHNICAL_CATALOG_ONLY",
    "object_count": 74,
    "scope_note": "Universo semântico estático do publisher: 359 arquivos/93 classes, 74 fichas; identidade instalada canônica NOT_VERIFIED, NO_MUTATION, QA NOT_TESTED."
  }
}
```

Comandos após reconciliação: `python scripts/catalog/generate_perk_ready_indexes.py`; `python scripts/catalog/generate_perk_ready_indexes.py --check`; `python scripts/catalog/check_perk_ready_indexes.py`; `git diff --check`. CI exigida no HEAD/base finais. Não reabrir fichas válidas nem modificar runtime.
