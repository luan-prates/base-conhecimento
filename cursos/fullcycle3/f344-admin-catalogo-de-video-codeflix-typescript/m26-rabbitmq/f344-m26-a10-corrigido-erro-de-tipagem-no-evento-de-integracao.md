---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 10
titulo: "Corrigido erro de tipagem no evento de integração"
duracao: "05:22"
status: transcrita
conteudo_id: 12183
video_id: "39bc96fc-2709-4056-94f8-0a315540135f"
temas: []
---

# Corrigido erro de tipagem no evento de integração

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Publicando eventos de upload dos videos no RabbitMQ](../m26-rabbitmq/f344-m26-a09-publicando-eventos-de-upload-dos-videos-no.md) · [ApplicationService e Scope Request](../m26-rabbitmq/f344-m26-a11-applicationservice-e-scope-request.md) →

## Transcrição

**[00:00]** Saudades, beleza? Quantians, vocês sabem que o nosso CodeFlix está surgindo do catálogo. Eu quero reservar essa aula justamente para poder fazer uma correção lá naquela questão do nosso evento de integração que tem aquele formato que não é o formal, que a gente tem que enviar ali o source ID e o file path, porque eu fui rodar o mpx-tsc-no-emit e ele estava dando um erro em outros lugares, porque ele estava falando que não era compatível ali com a integration event. Então, mesmo colocando aquele comentário como a gente colocou ali do tsc-expect-error, ele resolve naquele lugar, nos outros que ele vai consolidar a tipagem não resolve. Então, vamos lá, pessoal. Vou pegar aqui o arquivo primeiro do videoaudio-media-replaced-event.

**[00:58]** Eu fiz essa modificação aqui. As variáveis padrões da interface não tem para onde a gente correr, elas têm que estar presentes aqui, mas tem um artifício no TypeScript. Acho que a gente não... Nós chegamos a utilizar o declare lá no SQLite, se eu não me engano, se eu estou enganado ou não. Nós utilizamos lá. Então, eu já expliquei lá atrás, mas só para refrescar a memória, porque às vezes tem alguma variável ali no seu JavaScript que não é uma variável que exista realmente quando você vai fazer, por exemplo, um object ponto.

**[01:46]** Talvez essa variável vai ser... Qual que é xpto? Se xpto não existe, você tem como configurar ali o objeto para que quando tente acessar alguma coisa, ele puxe alguma outra informação, um método e tal. Então, a gente pode ter esse tipo de comportamento. E aí, é comum colocar o declare. Como eu expliquei lá atrás, o declare é apenas decorativo. Você está informando que ele existe, mas na hora que o TypeScript vai compilar, isso aqui é absolutamente descartado. No JavaScript gerado. Então, a gente não vai ter. Então, aqui é apenas decorativo mesmo. É só tomar o cuidado para não tentar colocar nenhum valor aqui, porque a gente não vai ter variável de forma geral.

**[02:36]** Aí teria-se o problema do resource id do file path, porque se eles forem declarados aqui, eles vão desvirtuar... o contrato do evento. Porque nós delimitamos que no contrato pode ter essas quatro variáveis. Então, outro artifício para poder colocar variáveis que a gente não quer que apareçam é justamente usando a notação de índice. Eu pego ali o this e passo qual é aqui. O que eu quero é o armazenamento. É a mesma coisa de fazer um this ponto, mas aqui o TypeScript vai desconsiderar isso. No momento que eu estiver acessando as variáveis, ele só vai me dar o autocompletar delas.

**[03:23]** Delas que estão aqui no declare. Essas aqui não. Então, a gente resolve o nosso problema. O que é importante sempre, ainda mais nesse estágio do projeto que a gente já tem tantas coisas, é o TSC ficar limpinho. Sempre fique rodando ele para poder garantir que não tem nenhum erro, senão você acaba perdendo o valor. Eu tenho outras modificações que eu não quero mostrar nessa aula. Essa aqui é de testes que a gente vai ver na próxima. Aproveitando aqui no AppMod, eu não estava gostando da ordem dos módulos. Como a gente já conversou que a ordem dos módulos não vai influir no resultado, não altera o produto final.

**[04:11]** Mas é interessante que a gente coloque ali os módulos mais fundamentais acima e os módulos funcionais mais abaixo. Inclusive, agora eu acho que vou até tirar esse ReptMQ daqui. Estava comentando, não tem sentido mais. Então, foi outra modificação que eu fiz. E no UseCaseMod, isso aqui vai ser uma modificação que a gente vai eu vou falar disso depois. Então, a gente viu esse arquivo, viu esse, esse aqui não precisa, esse aqui já viu, e os testes. É isso aí, pessoal. Então, essa modificação aí, obviamente, é só tipagem. Ela não muda o comportamento do código que já está construído.

**[05:01]** Faça essa modificação aí, mas não que você esteja necessariamente programando, replicando o código. Não replicando o que está na aula, mas a questão é o conceito, o artifício. Na hora que eu fui executar ali, eu falei, poxa, aqui vai ser o declare para poder resolver essa questão. Então, vamos evoluindo. É isso aí, e até a próxima.

---

← [Publicando eventos de upload dos videos no RabbitMQ](../m26-rabbitmq/f344-m26-a09-publicando-eventos-de-upload-dos-videos-no.md) · [ApplicationService e Scope Request](../m26-rabbitmq/f344-m26-a11-applicationservice-e-scope-request.md) →
