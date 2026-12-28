---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 18
titulo: "Criar implementação do usecase de atualizar categoria"
duracao: "08:41"
status: transcrita
conteudo_id: 7531
video_id: "aa0babdd-c16d-47c9-9582-d2b2d80d2a77"
temas: []
---

# Criar implementação do usecase de atualizar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Criar teste de unidade para usecase de atualizar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a17-criar-teste-de-unidade-para-usecase-de-atualizar.md) · [Melhorar os testes de unidade do usecase de atualizar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a19-melhorar-os-testes-de-unidade-do-usecase-de.md) →

## Transcrição

**[00:00]** Agora que o nosso teste está criado, o que a gente vai fazer agora? Vamos criar a nossa implementação do nosso UseCase de Update. Command Source, Core, UseCase, Category. Vamos criar aqui o nosso Category, que é justamente o UpdateCategoryUseCase. Vou pedir algum outro aqui. Se alguém souber de alguma extensão aí que já faz o Saldo Complete, seria interessante. Todas que eu testei sempre dão algum bug. UpdateCategoryUseCase, perfeito. Como sempre, injeta no consultor. Você pode até pedir algum outro aqui, já que a gente já fez muitas vezes. O nosso repasse.

**[00:47]** Vamos criar o nosso Execute. Vou abrir o meu teste aqui, porque aí facilita para a gente. O nosso Execute vai ter um DTO de entrada e um DTO de saída. Vamos criar esse DTO. UseCase, DTO.

**[01:32]** Vamos criar aqui um novo diretório, que vai ser o nosso UpdateCategory. E o nome vai ser CategoryUpdateInputDTO. CategoryUpdateInputDTO. Correr no meio e mudar o namespace. Que é o nosso UpdateCategory. O nome dele é CategoryUpdateInputDTO. A gente vai receber aqui uma string com o ID do registro que eu vou editar. Eu preciso ter um name, que é o nome que eu estou utilizando.

**[02:22]** O ID dele é obrigatório. O name é obrigatório. A description. A string. Vai ser opcional. Vou deixar com NULL na verdade, porque isso vai ser importante depois da verificação. Pode ser String ou NULL. Mas o valor de POO é NULL. E eu vou deixar esse Execute também. O valor de POO vai ser NULL.

**[03:07]** O valor de POO vai ser TRUE de ativo. Perfeito. Então nós já temos o nosso DTO de entrada. Namespace está correto. Agora clica em importe-o. E vamos criar agora o nosso DTO de saída. Ctrl-Shift-S. E eu renomei ele para CategoryUpdateOutputDTO. Renomei o nome da classe também, nunca esqueça. Basicamente vai tornar o nome, o name, a description, que pode ser NULL, e o Execute. Apenas isso. Vamos importar.

**[03:52]** Perfeito. Então agora que a gente já fez as operações. Primeira coisa. Aqui você concorda comigo que eu já tenho um ID do registro? Então eu vou lá no nosso repositor. E chamo o método findById. E eu pego aqui o ID que está no meu DTO de entrada. Lembra quando eu disse que muita gente joga isso aqui para a infra? Eu já poderia fazer isso aqui. Em Update eu passaria para lá todos os dados que eu quero autorizar. Certo? Então ele me devolve para a infra. Certo? Então ele me devolve a categoria. E agora o que eu vou fazer?

**[04:39]** Eu vou pegar essa categoria que eu recebi, ou seja, a categoria que está no banco. Com os dados que estão no banco, não os dados que eu estou autorizando. Chamo o método Update. No Update eu posso passar aqui o name. Qual vai ser o nome? Vai ser o nome recebido no meu DTO. Esse nome é obrigatório. E a Description eu vou fazer uma verificação. Eu vou verificar se a Description, ou seja, o Input Description com o valor diferente é NULL. Eu passo ele. Caso contrário, eu pego o valor que já tinha. Description. Perfeito. Então veja. Se o valor recebido no meu controller for diferente de NULL, eu passo esse valor para atualizar.

**[05:27]** Se esse valor for igual a NULL, aí eu pego o valor que já tinha e simplesmente mantenho. A gente já fez o Update, ou seja, agora minha entidade já está atualizada. E por fim agora eu passo a chamada do Repositor novamente. Dessa vez passando o método Update. O que é o método Update que tem? Deixa eu ver aqui. Eu posso passar para lá a entidade que eu quero atualizar. Perfeito. Que é justamente a entidade já com os valores atualizados. E ele me devolve. Eu preciso retornar True. Porque eu já tenho a entidade atualizada aqui, mas ele me devolve a entidade atualizada. Então eu chamo aqui de categoria Updated. E por último a gente retorna o nosso DTO de saída com os dados da categoria atualizada.

**[06:15]** Então retorne NULL. Agora que a gente passou os dados. O que é que a gente passou para lá? O ID. Vou pegar daqui, lá de cima. Aqui eu vou passar o Name. Vou passar a Description. E vou passar o ListActive. Apenas isso. E o nosso DTO de saída. Perfeito. Nossa implementação está OK. Vamos dar um CTRL J.

**[07:02]** E vamos ver se esse teste vai passar. Se passar de primeiro. Ele só coloca. Claro que não ia. Vamos ver aqui onde está o erro. No Mock do repositório. Lá no nosso teste. A linha 23. Vamos abrir aqui o nosso teste. A linha 23 no Mock do repositório. To receive. Claro né. Eu deixei Mock do repositório. Essa é a desvantagem de você copiar. MockEntity. Para vários outros erros.

**[07:52]** Lá na linha 32. Os valores passados pelo construtor. Do DTO de entrada. Falta importar também. Errado esse nome. Output. Aí. Se importou. Beleza. Passou. Por pouco não passou de primeira.

**[08:37]** Mas passou.

---

← [Criar teste de unidade para usecase de atualizar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a17-criar-teste-de-unidade-para-usecase-de-atualizar.md) · [Melhorar os testes de unidade do usecase de atualizar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a19-melhorar-os-testes-de-unidade-do-usecase-de.md) →
