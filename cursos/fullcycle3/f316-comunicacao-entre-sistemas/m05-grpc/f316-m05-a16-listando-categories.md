---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "gRPC"
aula: 16
titulo: "Listando categories"
duracao: "02:59"
status: transcrita
conteudo_id: 9950
video_id: "f3b7c05f-d030-4cb3-a3be-6cf8df85a9de"
temas: []
---

# Listando categories

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [gRPC](f316-m05-grpc.md)

← [Criando categoryList no protofile](../m05-grpc/f316-m05-a15-criando-categorylist-no-protofile.md) · [Buscando uma categoria](../m05-grpc/f316-m05-a17-buscando-uma-categoria.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente conseguiu gerar aqui as nossas categories. Agora o que a gente vai fazer? Nós vamos fazer a implementação desse listcategories aqui. Como que nós vamos fazer isso? Vou chegar agora aqui e se você perceber eu vou precisar resolver, vamos dizer assim, essa nossa interface. Então como que a gente vai fazer? Vamos lá. Nada muito diferente do que a gente já trabalhou aqui antes. Então eu vou criar aqui uma função, que vai ser um método de ser... Será que o meu versicode vai me ajudar com o meu copilot? Eu acho que não completamente, mas vamos ver se vai funcionar.

**[00:51]** Olha só, eu tenho listcategories, que tem o context, o blank, que é em branco mesmo, a gente não vai fazer nada, e o retorno é o nosso category list. Para a gente ter o category list, nós temos que pegar todas as categorias. A gente tem aqui no nosso DB, vamos aqui, cadê aqui? No nosso DB a gente tem um find all, que é o que nós estamos querendo no momento. Então o que eu vou fazer? Eu vou chegar aqui no meu list e eu vou mudar esse cara pra find all aqui pra gente. Ele vai buscar, se não encontrar retorna erro, e depois disso o que nós vamos fazer? Nós vamos criar a nossa response, vamos fazer um loop e vamos dar um append nesse cara aqui.

**[01:43]** Então eu vou ter várias categorias agora aqui pra mim, dentro desse meu response, e no final das contas eu vou pegar o meu objeto de output, que é o meu category list, e retornar as minhas categorias que eu queria. Então com isso galera, nós já temos essa parada funcionando. Vamos ver se vai funcionar aqui. O que eu vou fazer? Eu vou rodar o meu servidor, vou aqui no Evans, vou entrar novamente na Evans, vou aqui na minha categoria e vou dar um call list categories. E agora no list categories eu tenho a listagem de todas elas aqui. Então já conseguimos já conseguimos andar um pouco com isso. Está bonitão, está tudo funcionando, mas nós temos algumas outras coisas que a gente vai querer gerar. A gente pode pegar, por exemplo, uma única categoria passando um parâmetro. Então vamos seguindo pessoal, vamos seguindo, mas eu espero que você já tenha pegado a ideia de tudo que a gente está fazendo.

**[02:57]** Então vamos nessa!

---

← [Criando categoryList no protofile](../m05-grpc/f316-m05-a15-criando-categorylist-no-protofile.md) · [Buscando uma categoria](../m05-grpc/f316-m05-a17-buscando-uma-categoria.md) →
