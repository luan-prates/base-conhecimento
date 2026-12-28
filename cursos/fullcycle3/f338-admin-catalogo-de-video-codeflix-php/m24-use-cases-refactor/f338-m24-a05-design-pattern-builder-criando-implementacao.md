---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use Cases Refactor"
aula: 5
titulo: "Design pattern builder criando implementação"
duracao: "08:30"
status: transcrita
conteudo_id: 8581
video_id: "99563eb3-e0f4-4b69-8c1a-4e2195762cba"
temas: []
---

# Design pattern builder criando implementação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use Cases Refactor](f338-m24-use-cases-refactor.md)

← [Design pattern builder criando a interface](../m24-use-cases-refactor/f338-m24-a04-design-pattern-builder-criando-a-interface.md) · [Usando o builder no use case](../m24-use-cases-refactor/f338-m24-a06-usando-o-builder-no-use-case.md) →

## Transcrição

**[00:00]** Então agora o que a gente vai fazer? Justamente implementar essa interface que vai obviamente fazer o nosso passo a passo do nosso Builder de vídeo. Então, aqui dentro de VideoBuilder, eu vou criar aqui um BuilderVideo, que agora é a classe real, que vai construir justamente esse objeto pra gente. Perceba que o Builder eu posso criar o vídeo de várias formas, eu poderia ter aqui um CreateBuilderParts, ou seja, eu escrevia o vídeo de forma diferente. Isto é válido, coloquei o nome errado. Então a primeira coisa para receber o recheio de um Builder, ele precisa implementar a nossa interface Builder. Uma vez que implementou ela, precisa ter todos estes métodos aqui.

**[01:10]** E agora a gente vai criar estes métodos então. Vou colocar aqui uma expressão, meio de status. Coloquei nossa entity. Entity aqui ficou errado, deixa eu ver aqui. Não, está certo. Beleza.

**[01:57]** Agora sim, não tem erro mais, deixa eu ver. Vídeo. Vídeo de outro projeto, deixa eu fechar aqui e abrir de novo. Fechei o Vascode, abri ele aqui de novo. Não sei se continua dando erro, o vídeo aqui está ok. E vamos continuar com a implementação. Primeira coisa, para a criação da entidade, o básico da entidade. Então, basicamente, antes de fazer este passo aqui, a gente tem que fazer algo importante, que é o seguinte, para fazer parte do próprio path. Então a gente define aqui o construtor, e o construtor basicamente vai chamar um método reset, que vai justamente resetar esta entidade aqui, ou seja, se a gente quer criar a nossa entidade, não tem como resetar ela.

**[02:45]** Não tem como criar aqui a nossa propriedade, vou atribuir aqui. Ele é protegido, posso criar ele privado, porque eu vou ter um método retorno a ele, então private, vai ser do tipo Entity, que já é a nossa entidade de vídeo. A gente tem que receber aqui também vídeo as Entity, dá na mesma. Porque vídeo é uma Entity. Deixa eu escolher o comum depois de novo. Então, no reset, basicamente, o nosso papel aqui, neste constructor, este reset, é private function reset, resetar o valor desta Entity, passa para NULL.

**[03:32]** Então eu faço desdentity, recebe NULL. Pronto, aí com isso eu já zero o valor desta Entity. No momento da criação da entidade, o que a gente faz? Então eu faço NULL, Entity, e armazeno este Entity, e atributo a Entity. Apenas isso. Este Entity aqui, como a gente trabalha com vídeo, então é importante a gente falar aqui, um vídeo. Pronto. E agora no processo da criação da Entity, a gente tem que colocar as informações básicas dela. Onde a gente tem as informações básicas para a criação da Entity, é aqui no nosso próprio use case.

**[04:19]** E eu vou jogar esta lógica para lá. Dei o nosso createEntity, depois a gente vai fotografar isto para ficar bem melhor. Este processo de validação não pode ficar aqui mais, porque eu vou jogar isto para lá. Deixa eu deixar este cara aqui, eu posso deixar no início do nosso exec. Antes de criar a nossa Entity, a gente faz isto. Depois a gente cria esta Entity através do Builder, que é o que a gente está fazendo nele agora. Eu venho aqui no nosso createEntity, eu vou dar um CTRL X neste cara aqui. Sem medo, dou um CTRL X aqui, vou só dar um CTRL C. Depois a gente muda esta nossa use case. E eu passo o valor. Eu passo o título, a descrição, o ano, a duração, o opening, o rating.

**[05:08]** Beleza! Então criamos o básico da nossa entidade. Vídeo. Agora vamos adicionar a mídia. Bem fácil. Agora eu faço aqui. É exatamente o mesmo que fiz aqui. Vamos adicionar o vídeo. Vou criar a mídia e no final vou chamar a nossa Entity e crio o vídeo. Vamos cortar aqui o nosso objeto de valor. Aqui eu passo o TEF. Então você já criou o nosso objeto de valor e está atribuindo este objeto de valor na nossa entidade. Aqui eu estou dando este setVideoFile. Aqui tem a nossa Entity. Ah, por que? Não, está certo. A gente criou o objeto dela. Entity está pegando.

**[06:01]** Entity. Ok. Depois a gente verifica isso. Aqui eu criei o nosso Entity. O negócio é que este método não foi chamado. Acho que é por isso que ele está entendendo que Entity não é nada. Ele já não vai aceitar criando novo. Não diz Entity. Tete vídeo. Beleza. Vou continuar aqui e depois a gente corrige. Agora o setTrailer. Você vê o TEF. Então eu crio a nova mídia com o trailer e aqui o processo já... Como a gente não tem o status, aqui eu tenho o status. Eu percebo que eu não precisaria passar o status. Eu já poderia deixar o status definido no nosso próprio builder. Mas eu vou passar assim mesmo.

**[06:47]** Então eu passo o status. Aqui eu não preciso passar o status, porque eu posso pegar o nosso método de status completo. Porque não tem nenhum processamento. E aqui eu seto o nosso trailer. Beleza. Vamos ver para os outros. Thumb. Um Thumb. Passo o Entity. SetThumb. New Image. Tem qualquer subjeto de valor. Onde eu passo o path da nossa Thumb. Agora eu seto o ThumbHalf. Pegar aqui o do UseCase. ThumbHalf.

**[07:35]** Pegar aqui do UseCase. SetThumbHalf. O Banner. Eu seto o Banner. SetBannerFile. E perfeito. No final aqui eu simplesmente retorno a nossa Entity. Ok. Iniciei o meu BaseCode e tudo voltou a funcionar magicamente. O BaseCode aqui está dando uns bugados. Não o BaseCode em si, mas as extensões dele. Aqui no geral está certo. Então o nosso Builder para criação agora está ok. Agora basta simplesmente utilizar o nosso UseCase. A gente vai retornar o nosso UseCase e jogar essas possibilidades da criação do nosso objeto de entidade, de vídeo, para ele.

**[08:27]** Então o Builder está feito. Ele fez a parte dele.

---

← [Design pattern builder criando a interface](../m24-use-cases-refactor/f338-m24-a04-design-pattern-builder-criando-a-interface.md) · [Usando o builder no use case](../m24-use-cases-refactor/f338-m24-a06-usando-o-builder-no-use-case.md) →
