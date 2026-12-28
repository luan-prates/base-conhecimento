---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Video"
aula: 5
titulo: "TDD das validações de video"
duracao: "11:48"
status: transcrita
conteudo_id: 9372
video_id: "1388d985-6b3b-4c64-86d4-c28676d813ca"
temas: []
---

# TDD das validações de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Video](f330-m22-entidade-video.md)

← [Finalizando a modelagem da entidade de video](../m22-entidade-video/f330-m22-a04-finalizando-a-modelagem-da-entidade-de-video.md) · [Implementando o video validator](../m22-entidade-video/f330-m22-a06-implementando-o-video-validator.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar a parte dos testes da validação. Então vamos fazer um TDD do Validator de vídeo. E a gente vai fazer uma coisa diferente aqui hoje. Diferente do que a gente andou fazendo, a gente vai separar a classe de teste do validador numa classe específica pra ela. Porque como o domínio é muito grande, e a gente tem bastante validação de Constraints de Validator tanto para a criação quanto para a atualização, então pra não ficar muita coisa numa classe só de vídeo-teste, é melhor a gente separar em duas. Então vamos ir até os testes aqui.

**[00:49]** A gente já tem aqui a classe de vídeo-teste, e a gente vai criar uma outra classe chamada Video Validator Test. Beleza? Então nesse cara a gente vai fazer os testes de validação como se a gente estivesse validando nossa entidade, igual como a gente já faz sem muito segredo. Então bora lá, vamos primeiro criar aqui todos os cenários de validação, depois a gente vem implementando eles, que eu acho que é mais fácil. Então o primeiro deles é Given new title when calls validate should receive error. Beleza. Então esse aqui é o primeiro teste. Vamos colocar aqui. Enquanto a gente faz os outros, fail. Beleza. Então esse é o primeiro. Segundo, Given empty title, então a gente sabe que é erro. Given, empty, ou melhor, Given title with length greater than 255 when calls should receive an error. Beleza.

**[02:28]** Given empty description. Given description with length greater than 4000. Beleza. Given new launched at, então sempre tem que ter um ano de lançamento. E por último, o Given new rating. O rating também é obrigatório aqui nesse cenário. Beleza, então esses são todos os testes que a gente vai fazer agora para a parte da criação, basicamente a parte de verificação do nosso vídeo. Então vamos começar implementando o nosso querido teste. Vamos lá até o vídeo aqui, vamos até usar esse primeiro cara aqui como um bom exemplo e copiar aqui. A gente vai alterar, claro, mas vamos copiar aqui para ter uma base. Então basicamente a gente tem todas as propriedades que são obrigatórias. A gente quer testar aqui agora, esse aqui é o null title, então aqui para o título a gente vai colocar null. O que a gente vai fazer agora é o seguinte, a gente vai instanciar o vídeo com as propriedades que a gente tem. Então ele volta para o Given,

**[04:13]** então é o Given com todos esses caras aqui. E aí a gente vai simplesmente instanciar aqui o nosso validator. Então a gente vai precisar instanciar o nosso validator aqui no WAN, então New Validator Video Validator, esse cara ainda não existe, e o handler vai ser um New Trolls Validation Handler, e o Validate vai ficar para já já na verdade. Então esse cara vai vir para cá, Final Validator, aqui no WAN a gente vai passar assertions.assertTrolls, DomainException.class e Validator.validate. Beleza, então Final Validation Error.

**[05:29]** Perfeito, então deixa eu quebrar a linha aqui para a gente conseguir ver direitinho. E aí através do erro aqui a gente vai trabalhar a comparação dele. Então deixa eu tirar tudo isso aqui. Primeiro, ExpectedErrorCount e ExpectedErrorDescription, então ActualError.getErrors.size e ActualError.getErrors.get0.message. ExpectedErrorCount, FinalVar, ExpectedErrorCount igual a 1, ExpectedErrorMessage igual a string de validação que no caso name should not be null. A gente já conhece bastante esse cara.

**[06:35]** Então ExpectedErrorMessage, perfeito agora sim. Então deixa eu copiar isso aqui, a gente vai precisar desse cara para os demais testes. Então o ActualVideo a gente acabou nem usando aqui. O ActualVideo tem que usar, tem que passar para cá, não é this. Esse teste aqui é EmptyTitle, então título vazio, should not be empty. Ok, vamos copiar, passar para cá, então quantidade de caracteres, vamos copiar isso aqui, tem quantos caracteres? 101, caramba, é bastante caracter. Vamos copiar isso aqui tudo aqui, vamos copiar tudo isso aqui, passar para cá para o title. Beleza, então ele deveria, should not be, vamos dar uma olhada aqui no GeneralTest, a gente copia a descrição dele, aqui ó, perfeito. Então name must be between 1 e 255 caracteres. Ok, agora vamos para o próximo que é a nossa querida Description, então ela não pode ser vazia. E esse cara a gente até pode

**[08:18]** voltar para o nome normal né, deixa eu pegar, System Design Interviews, ok. Então, Description should not be empty. Beleza, agora vamos fazer os outros né, que é mais fácil, então Rating, então aqui ó, a Description, Rating, Rating, Rating, aqui Null, Rating should not be Null, perfeito, e aqui é Rating. Agora o de cima que é do LaunchedAt, então var Rating.l e o LaunchedAt Null, LaunchedAt should not be Null, perfeito. Bom, agora vai faltar apenas esse aqui que é a descrição com mais de 4.000 caracteres né, então eu vou recorrer aqui ao gerador de LeroLero 2.0,

**[10:07]** o fabuloso tá, então vou copiar aqui um textão e vou aqui passar para o nosso Description. Beleza, então tem bastante coisa aqui, eu tenho certeza que tem mais de 4.000, acertei. Opa, deixa eu identar aqui porque o meu toque não permite que fique assim e voltar um para cá, beleza, então vou copiar esse cara aqui, Description, vamos copiar o textinho aqui de cima porque ele vai ser o mesmo, então Description should not be Null, LaunchedAt, Description, Rating 1 e 4.000 caracteres, perfeito, LaunchedAt agora ele vai ter um valorzinho aqui que é 2022. Excelente, então vamos rodar esses nossos testes né, obviamente todos eles vão quebrar por compilação e na próxima aula a gente vai implementar aqui de fato o nosso Validator. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Finalizando a modelagem da entidade de video](../m22-entidade-video/f330-m22-a04-finalizando-a-modelagem-da-entidade-de-video.md) · [Implementando o video validator](../m22-entidade-video/f330-m22-a06-implementando-o-video-validator.md) →
