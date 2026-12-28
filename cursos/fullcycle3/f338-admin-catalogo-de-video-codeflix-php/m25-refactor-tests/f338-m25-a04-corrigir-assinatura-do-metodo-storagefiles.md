---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 4
titulo: "Corrigir assinatura do método storagefiles"
duracao: "01:22"
status: transcrita
conteudo_id: 8719
video_id: "f8f6102f-822d-4664-839a-220c23f616c2"
temas: []
---

# Corrigir assinatura do método storagefiles

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Utilizar dataproviders para testar exceções de ids nos casos de uso](../m25-refactor-tests/f338-m25-a03-utilizar-dataproviders-para-testar-excecoes-de.md) · [Testes unitários testar upload media do vídeo](../m25-refactor-tests/f338-m25-a05-testes-unitarios-testar-upload-media-do-video.md) →

## Transcrição

**[00:00]** A parte boa da gente fazer esse detalhe bem minucioso dos nossos testes, é que agora a gente consegue pegar alguns bugzinhos que provavelmente passariam batidos inclusive em um teste de integração. Então, observe que todos os nossos testes que a gente roda aqui, ele está alertando a gente, ó, falando aqui ó, que então o parâmetro vai diz, declarado, antes de um parâmetro que é de preenchimento obrigatório, ou seja, antes de um campo de preenchimento obrigatório. Ou seja, antes de um outro parâmetro que é de preenchimento obrigatório. E está falando exatamente que lá no nosso BaseVideo, na linha 100, vamos ver isso e já vamos corrigir. Vamos abrir com o nosso BaseVideo useCase, na linha 100, que é aqui, e perceba, a gente coloca o nosso ids, ele é de preenchimento opcional, mas o repositor é de preenchimento obrigatório, inclusive o singular também é de preenchimento obrigatório, ou eu deixo todos os preenchimentos obrigatórios, ou eu tiro a obrigatoriedade desse cara aqui, ou seja, eu tiro a opcionalidade desse cara, ou eu deixo assim, ou deixo opcional todos, não tem meio termo, porque se eu quiser deixar ele opcional, a gente vai ter que ir mais para trás, antes dos obrigatórios, vai quebrar aí tudo para a gente aqui, então simplesmente a gente escreve, acredita que vai resolver, o que a gente faz agora, roda os testes aqui, e vamos ver se tem algum alert, perfeito, não tem nenhum alert, está tudo em paz, pegamos mais um bugzinho aí, isso aí, e bora para o nosso próximo vídeo.

---

← [Utilizar dataproviders para testar exceções de ids nos casos de uso](../m25-refactor-tests/f338-m25-a03-utilizar-dataproviders-para-testar-excecoes-de.md) · [Testes unitários testar upload media do vídeo](../m25-refactor-tests/f338-m25-a05-testes-unitarios-testar-upload-media-do-video.md) →
