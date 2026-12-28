---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 10
titulo: "Implementar usecase listagem de categoria"
duracao: "05:57"
status: transcrita
conteudo_id: 7523
video_id: "1c773ceb-0982-426e-ba0d-87bffb467b6f"
temas: []
---

# Implementar usecase listagem de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Criar testes usecase listagem de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a09-criar-testes-usecase-listagem-de-categoria.md) · [Testes de unidade usecase listagem de categoria spies](../m04-camada-de-aplicacao-categorias/f338-m04-a11-testes-de-unidade-usecase-listagem-de-categoria.md) →

## Transcrição

**[00:00]** agora a gente vai efetivamente fazer a nossa implementação passar por esse teste. Eu podia fazer uma implementação bem simples só para passar pelos testes mas a gente vai fazer uma implementação... então vamos lá vamos criar a nossa ListCategoryUserCase onde ela vai ficar... eu poderia começar fazendo de SourceCoreUserCase eu vou jogar aqui dentro mesmo vou copiar aqui só o esqueleto desse outro... até aqui... a injeção do dependente só para adiantar um pouco esse vai ser o ListCategory no singular então a gente já está no nosso repositório e aqui vou ter o nosso execute ele vai receber um DTO de entrada... qual que é o DTO? A gente já fez aqui a nossa pré-implementação que é justamente este daqui... o CategoryInputDto vamos criar este DTO... a gente está deixando os nossos DTOs bem aqui o predeto é separar DTO de entrada, de input e DTO de saída mas se você ver que está ficando muito desorganizado... é válido fazer isso vou testificar só para adiantar... e o nosso CategoryInputDto... ele vai ter um parâmetro adicional que é justamente o ID

**[01:45]** por enquanto apenas isso lembrando também um dos princípios do SOLID... se você for, por exemplo, aproveitar de DTOs aqui... um dos princípios do SOLID alívio S... é que se ele precisar mudar se tiver mais de um motivo para mudar... está errado... então sempre pensa que às vezes é mais fácil você criar várias DTOs do que ter que ficar mudando um para adaptar... para atender um DTOs e Cases outro para atender outro... então sempre pensa nisso... tem que estar trabalhando o melhor possível... então esse vai ser o de entrada... ele vai receber o ID eu vou enredar ele aqui... importo e nós traímos um de saída... coloque a saída... CategoryOutputDto importo o CTS... e salva ele com o nome de CategoryOutputDto e a saída deste cara daqui vai ser bem semelhante a este...

**[02:52]** vou recolher aqui eu vou retornar o ID, o NAME, a DESCRIPTION e o EXECUTIVE... perfeito aqui... vou especificar que ele vai retornar o item do tipo CategoryOutputDto então agora o que a gente faz aqui com a implementação... eu pego o nosso repositório vou chamar o método findById... o ID a gente pega aqui do nosso input de entrada o sinal de DTO de entrada... tem um parâmetro... o atributo ID ele vai me retornar já uma categoria e agora eu retorno...

**[03:59]** o meu... CategoryOutputDto... e nele eu passo justamente os lados que eu recebi do repositório... reposito... então o que a gente tem aqui... eu tenho o ID eu tenho o NAME eu tenho a DESCRIPTION eu tenho o EXECUTIVE feito o nosso CategoryOutputDto... EXECUTIVE o EXECUTIVE recebe o EXECUTIVE perfeito então nossa implementação está pronta... nosso UseKeys é basicamente isso... ele é bem simples UseKeys tem que ser símbolo... eu recuperei a categoria e retorno aqui o nosso DTO com a categoria agora o nosso testinho tem que importar essas flags aqui que a gente já pôde criar o nosso CategoryInputDto... CTRL espaço e importo... CTRL espaço e importo... CTRL espaço e importo tem gente que tá chato mas... teoricamente está certo... CTRL J... o nosso terminal aqui... roda os testes... e passou!

**[05:48]** incrível que pareça... a implementação e os testes passaram de primeiro... bem raro de acontecer

---

← [Criar testes usecase listagem de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a09-criar-testes-usecase-listagem-de-categoria.md) · [Testes de unidade usecase listagem de categoria spies](../m04-camada-de-aplicacao-categorias/f338-m04-a11-testes-de-unidade-usecase-listagem-de-categoria.md) →
