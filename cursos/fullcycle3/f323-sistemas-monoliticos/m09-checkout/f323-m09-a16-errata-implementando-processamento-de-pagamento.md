---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 16
titulo: "Errata - Implementando processamento de pagamento"
duracao: ""
status: material
conteudo_id: 10923
video_id: ""
temas: []
---

# Errata - Implementando processamento de pagamento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Implementando processamento de pagamento](../m09-checkout/f323-m09-a15-implementando-processamento-de-pagamento.md) · [Finalizando teste do caso de uso](../m09-checkout/f323-m09-a17-finalizando-teste-do-caso-de-uso.md) →

## Conteúdo

Olá alunos.

Durante a aula “Implementando processamento de pagamento” o Wesley realizou uma mudança na composição do arquivo client.model.ts, complementando assim as informações de Address do Client.

Essas alterações geraram impacto dentro do context de Client e isso gerou alguns erros nos testes relacionados, para facilitar a correção destes arquivos vamos deixar uma lista abaixo de quais devem ser corrigidos com as novas informações adicionadas pelo Wesley.

```
caminho: client-adm / domain
arquivo: client.entity.ts

caminho: client-adm / facade
arquivo: client-adm.facade.interface.dto.ts
arquivo: client-adm.facade.spec.ts

caminho: client-adm / repository
arquivo: client.model.ts
arquivo: client.repository.spec.ts
arquivo: client.repository.ts

caminho: client-adm / usecase / add-client
arquivo: add-client.usecase.dto.ts
arquivo: add-client.usecase.spec.ts
arquivo: add-client.usecase.ts

caminho: client-adm / usecase / find-client
arquivo: find-client.usecase.dto.ts
arquivo: find-client.usecase.spec.ts
arquivo: find-client.usecase.ts
```

---

← [Implementando processamento de pagamento](../m09-checkout/f323-m09-a15-implementando-processamento-de-pagamento.md) · [Finalizando teste do caso de uso](../m09-checkout/f323-m09-a17-finalizando-teste-do-caso-de-uso.md) →
