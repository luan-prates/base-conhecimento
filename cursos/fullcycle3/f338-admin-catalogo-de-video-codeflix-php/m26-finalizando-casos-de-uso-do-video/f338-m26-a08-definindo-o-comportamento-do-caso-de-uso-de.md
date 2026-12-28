---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 8
titulo: "Definindo o comportamento do caso de uso de listagem do vídeo com tdd"
duracao: "08:30"
status: transcrita
conteudo_id: 8737
video_id: "cb0d7975-c6a8-48af-9b53-1b448512bd49"
temas: []
---

# Definindo o comportamento do caso de uso de listagem do vídeo com tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Criando o caso de uso de listagem de vídeo com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a07-criando-o-caso-de-uso-de-listagem-de-video-com-tdd.md) · [Finalizando o caso de uso de listagem do vídeo com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a09-finalizando-o-caso-de-uso-de-listagem-do-video.md) →

## Transcrição

**[00:00]** Então, continuando aqui o nosso ciclo de TDD, agora então vamos definir qual que é o comportamento do nosso use case de listagem de vídeo. Então, listVideoUseCase, vamos pegar aqui o nosso use case, vou falar que lá tem um método chamado exec, vou deixar com o nome de exec para ficar diferente dos outros use case, eu posso definir de uma entrada, eu vou falar que lá vai ter um parâmetro chamado input e a entrada eu posso criar um moque dela também, exatamente como a gente fez aqui, vou criar um moque da entrada. Só que a entrada, o moque da entrada em si, eu não preciso utilizar a interface, eu poderia utilizar a interface, mas não precisa me abstrair nesse nível tão grande assim, posso passar diretamente no nosso DTO, implementação real. Então, a gente vai ter um DTO chamado DTO, o recurso, list, input, que é de entrada, video, use case, esse vai ser o padrão, exatamente como a gente fez o de cadastro e edição. Estou mocando o meu DTO de entrada, então moque, input, DTO, DTO, e aqui eu estou falando que na entrada tem que ter esse cara, então input, então diz, moque, input, DTO, perfeito. Estou dando o exec aqui porque a gente não implementou o método exec ainda, mas antes de definir aqui o namespace desse nosso use case, o nome do use case, nosso DTO, qual vai ser o namespace dele? Onde ele vai ficar?

**[01:34]** Ele vai ficar dentro de use, vai ficar dentro de core, use case, video, dentro de video a gente tem aqui o listagem, dentro de listagem vamos ter aqui os nossos DTOs, e aqui dentro eu coloco esse cara. Pronto, então já definiu onde vai ficar o nosso DTO de entrada, veja que eu não criei esse cara, neste namespace que a gente determinou ali, vai ficar dentro de use case, dentro de video, list, dentro de list a gente vai criar o nosso DTO, perfeito. Vamos criar aqui o nosso DTO, o namespace é o que a gente determinou aqui, eu estou fazendo o meu orientado ao teste, porque o teste vai determinar, se o teste for errado ou está tudo errado. Nome da class, tudo certinho. Agora que eu defini o nosso construtor, e as entradas tem que ser todas públicas, ou seja, atributos todos públicos, eu já posso definir quais são os atributos que a gente vai ter aqui no de listagem, o que que eu recebo aqui na listagem, o nosso DTO de entrada, o ID, apenas o ID, vou criar esse ID aqui em cima, para ficar mais fácil de manipular ele. Vou criar aqui o nosso ID, que é o ID, vou gerar aqui um ID novo, posso pegar até o nosso objeto de valor, para gerar esse ID, o objeto de valor está desacoplado, no dia que eu vou mandar o package, então está bem desacoplado. O ID, vou passar esse ID para o nosso mock DTO, vou receber aqui

**[03:20]** um string com o ID, e eu vou falar que lá no nosso DTO de entrada tem que ter um parâmetro ID, ou seja, uma propriedade ID, beleza. Então vem aqui no nosso DTO de entrada, que é o nosso ListInputUseQuest2, então vou criar aqui o nosso public, string ID, então preciso desse ID para fazer a listagem de um vídeo, apenas isso, obviamente posso ter outros filtros, mas aqui apenas o ID, beleza. Se eu rodar, obviamente vai falhar, porque a gente não tem um exec ainda, vou tirar um ctrl-alt-f aqui para rodar todos os testes, veja que deu um erro, porque não temos o método, método está indefinido, metaseq, vamos lá criar o nosso metaseq, que vai receber como um input o nosso DTO, vamos chamar aqui o nosso UseCase novamente, agora criamos o nosso metaseq, e aqui eu falei que tem que ter um parâmetro chamado input, que vai ser do tipo ListInputUseCase, com o nome do parâmetro, input, se eu rodar aqui agora, já não pode dar erro mais, opa, vamos ver aqui, erro, vou chamar o método exec, vamos ver se tem algum cache, uma coisa, ah tá, porque eu fiz aqui no cache, está bem com o nosso UseCase, vamos fazer com list, vídeo, UseCase, agora sim, rodo de novo,

**[05:13]** agora um outro erro, por que, está dando um erro aqui, justamente no nosso input, está falando que o input, o nosso exec, o nosso argumento, o input precisa ser do tipo CoreUseCase vídeo, ListInput, aqui está errado, vou ver o que está errado, falta importar, isso, falta importar, não deu erro aqui, tinha que ter dado, rodo aqui de novo, e passou, maravilha, então já está encaminhando, veja que o nosso ciclo de TDD para a criação desse nosso UseCase, está bem encaminhado, deixa eu ver se dá tempo, já está com 6 minutos, eu vou definir aqui a saída, vamos falar que esse retorno aqui, esse response, tem que ser um instanceOf, assert instanceOf, o que é que é esperado, aqui eu vou esperar um DTO de saída, do retorno, agora já tem uma assertão real, só que aqui eu vou ter um DTO de saída, um output, perfeito, vamos definir esse nosso DTO de saída, um output, beleza, e vamos criar então o nosso DTO de saída, pega um cache toda vez, o DTO de saída, comente vídeo,

**[06:58]** nós temos aqui os imagens, não ctrl shift s, talvez queira como de list, output, vídeo, UseCase, perfeito, aí para ele aqui, é só copiar de um outro, de saída aqui, já defini exatamente como tem que ser a saída, e agora no nosso UseCase, aqui no metaseq, eu já tenho que falar que o retorno tem que ser um list, output, saída, vamos ver se eu mudei o nome da classe, pronto, o nosso DTO de saída já está certinho, com tudo que eu quero retornar, na listagem, perfeito, e está ok, se eu rodar aqui, ele falha, porque a gente está, embora eu determinei a assinatura do método, eu não estou retornando uma instância disso, mas para retornar uma instância dele, eu precisaria passar todos os valores, como ID, nome, ID, título, descrição, etc, mas enfim, está encaminhando.

---

← [Criando o caso de uso de listagem de vídeo com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a07-criando-o-caso-de-uso-de-listagem-de-video-com-tdd.md) · [Finalizando o caso de uso de listagem do vídeo com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a09-finalizando-o-caso-de-uso-de-listagem-do-video.md) →
