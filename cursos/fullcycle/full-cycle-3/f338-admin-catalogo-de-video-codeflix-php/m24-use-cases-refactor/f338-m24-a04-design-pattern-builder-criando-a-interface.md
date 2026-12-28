---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use Cases Refactor"
aula: 4
titulo: "Design pattern builder criando a interface"
duracao: "05:40"
status: transcrita
conteudo_id: 8579
video_id: "853964ef-a5a1-4715-91e4-07e423b23213"
temas: []
---

# Design pattern builder criando a interface

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use Cases Refactor](f338-m24-use-cases-refactor.md)

← [Design pattern builder](../m24-use-cases-refactor/f338-m24-a03-design-pattern-builder.md) · [Design pattern builder criando implementação](../m24-use-cases-refactor/f338-m24-a05-design-pattern-builder-criando-implementacao.md) →

## Transcrição

**[00:00]** Então agora vamos criar a nossa entidade que vai definir todos os passos necessários para a construção e o processo de evolução da nossa entidade, do nosso objeto complexo. Então como esse Builder é bem específico, ou seja, todo Builder é bem específico de um objeto em si, eu vou deixá-lo amarrado aqui com o build, então vai ficar dentro de SourceCore, dentro de UseCase e dentro de build. Dentro de build eu vou criar um novo diretório, vai ser justamente o nosso Builder, e a primeira coisa que a gente vai fazer é definir o nosso contrato, ou seja, a nossa interface vai definir os passos. Então eu vou criar aqui um Builder, pode ser um Builder mesmo, um bem genérico, definir um space dela, então tá dentro de Core, UseCase, Visual, Builder.

**[00:55]** Obviamente eu podia jogar essa interface lá dentro de interface, mas aqui como é algo bem específico de Builder, eu quero deixar aqui para ficar mais visualmente melhor, na minha opinião. Então interface, vou chamar ela de Builder, pode chamar de BuilderVideo também, faz sentido. E quais são os passos para a criação do nosso objeto de criação de vídeo? Então vamos ter aqui um CreateEntity, o retorno aqui é Void, não precisa retornar nada, porque a gente fez um método para recuperar essa entidade que eu criei aqui, vou botar um método. Eu podia até chamar de CreateVideo, não tem problema, já que esse Builder aqui, ele vai ligar diretamente com as questões de vídeo, mais tranquilo.

**[01:42]** Aí para a minha criação desse vídeo aqui, como tem vários parâmetros que eu posso receber no vídeo, eu posso obviamente passar que eu quero receber o título, quero receber a descrição, quero receber as informações X, Y, Z, mas perceba que a gente está em um processo bem complexo e manual, e a gente já tem um DTO que faz isso, então o que eu vou receber? Eu vou receber um objeto mesmo, eu vou chamar de Input, simples, então eu passo para cá no DTO e cria minha entidade com esses dados, eu vou criar aqui o meu BasicEnt, ou seja, a informação básica da minha entidade. Depois disso, se a gente olhar aqui no nosso próprio use case, o que a gente faz? Quando a gente faz o upload de um vídeo, de uma imagem, do vídeo, a gente se torna o vídeo. Então, o que eu vou fazer? Vou chamar um outro processo, outro passo, de AddVideo, que é de VideoFile, ou simplesmente AddVideo na nossa entidade, que também vai tornar void, e no vídeo o que a gente recebe?

**[02:39]** É basicamente para montar um vídeo, ou seja, esse processo que a gente fez aqui, de criação do NewMedia, eu não vou fazer aqui mais, a gente vai fazer dentro do nosso Builder. Então, eu vou precisar do FilePath e do MediaStatus, então o FilePath, vou chamar de Path, para ficar mais genérico, ou FilePath, tanto faz, e o MediaStatus, que é do tipo objeto de valor, não objeto de valor, é nome, chamado MediaStatus, então para adicionar o vídeo é isso. Vamos aqui adicionar Media, fica melhor, adicionar Media, MediaVideo, e agora aqui o próximo é para adicionar, justamente, o Trailer, AddTrailer, para adicionar vídeo em vídeo fica estranho, AddTrailer, e basicamente eu preciso do Path e do Status, nesse Status aqui eu posso receber, ou eu posso não receber, como o Status em si, a gente vai considerar que o Status está completo, porque não precisa de nenhum processamento, então, nem precisa ser desse cara, vou deixar mais simples.

**[03:42]** Os outros agora, o próximo passo para a criação do nosso Entidade, é o Thumb, vou criar aqui um AddThumb, e vou receber simplesmente o Path aonde foi armazenada a imagem. O próximo, ThumbHalf, e por último o Banner, perfeito, é Banner mesmo, vou deixar aqui, BannerFile, perfeito, então é isso, basicamente o processo de criação do nosso Entidade é isso, a gente cria o básico da Entidade, adiciona a Mídia de vídeo, adiciona o Trailer, adiciona o Thumb, adiciona o ThumbHalf, o Banner, e eu tenho o método de retornar para a minha Entidade, eu posso falar que eu vou retornar a Entidade, posso retornar a Entidade genérica ou posso retornar a Entidade de vídeo, tanto faz, o importante é que a gente define exatamente o que eu estou retornando, então essa aqui é a definição, aqui que entra aí o Director, ou seja, o Director me permitiria eu criar uma Class, que receberia no Constructor, por exemplo, não sei se receberia no Constructor, mas no Constructor fica mais fácil a gente manipular, e receberia no Constructor esse próprio Builder aqui, ou seja, alguma Class que vai implementar esse Builder, e eu poderia retornar em algum método, por exemplo, cria uma versão minimizada de vídeo, então eu retornaria apenas nesse processo, ou seja, criaria para mim um que retorna um outro método dentro do nosso Director, que retorna o vídeo, ou seja, retorna a Entidade de vídeo com a Mídia de vídeo, retorna para mim, retorna com o vídeo e o Trailer, outro retorna com o vídeo, o Trailer e o Banner, e um outro que retorna apenas com o básico do vídeo e com o Banner, então veja, você

**[05:27]** tem essa opção de trabalhar com esse Partner e utilizar as soluções que ele mesmo reporta para você, então é isso, a nossa Entidade, a nossa Interface do nosso Builder está pronta.

---

← [Design pattern builder](../m24-use-cases-refactor/f338-m24-a03-design-pattern-builder.md) · [Design pattern builder criando implementação](../m24-use-cases-refactor/f338-m24-a05-design-pattern-builder-criando-implementacao.md) →
