---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 5
titulo: "O que são DTO"
duracao: "02:06"
status: transcrita
conteudo_id: 7520
video_id: "93f2fe08-bf49-4a32-a790-374b2c66837c"
temas: []
---

# O que são DTO

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Implementar o usecase de criação de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a04-implementar-o-usecase-de-criacao-de-categorias.md) · [Implementar DTO entrada e saída de cadastro](../m04-camada-de-aplicacao-categorias/f338-m04-a06-implementar-dto-entrada-e-saida-de-cadastro.md) →

## Transcrição

**[00:00]** Aqui na nossa camada de application, a gente agora vai trabalhar com a transferência de dados no nosso use case e para isso a gente utiliza um partner bem conhecido, bem famoso que é justamente os DTOs, que é basicamente um Data Transfer Object e o objetivo é justamente isso, a gente vai receber um DTO de entrada no nosso use case e vamos retornar um DTO de saída. Então a gente vai trabalhar justamente com esse conceito, que ele é bem importante, esse partner, para a gente ter justamente essa aplicação funcionando de forma correta, respeitando ao máximo os limites arquiteturais, respeitando ao máximo a arquitetura limpa. E resumidamente, o que um DTO tem? Ele é basicamente uma classe anêmica, quando eu digo uma classe anêmica é porque ele tem apenas propriedades públicas, atributos públicos e é exatamente isso que a gente vai utilizar.

**[00:47]** Por exemplo, vou transferir dados de uma categoria, então o que a minha categoria tem? Tem um ID, tem um Name, tem uma Description, tem um Executive, então o meu DTO tem justamente as propriedades e atributos que uma categoria precisa ter. Eu consigo através do DTO transferir esses dados de forma correta, utilizando justamente este partner, porque pensa por exemplo, a gente teria por exemplo uma listagem de categorias de qualquer coisa, nessa listagem ao invés de simplesmente eu retornar um array com categorias etc, a gente pode ter um DTO e nesse DTO ter o tipo de dados exatamente que eu preciso retornar. Então perceba, a gente tem aqui um padrão para transferir esses dados, então eu vou ter um padrão de entrada, por exemplo, quando eu tenho um método ali, ao invés de ter simplesmente o parâmetro Name, Description etc, então eu crio um DTO, que é uma classe anêmica, com atributos públicos e a partir desse DTO de entrada, eu recebo esses dados, ou seja, eu tenho os dados chegando através de um DTO, que é justamente essa classe.

**[01:49]** Eu vou ter também a saída, quando eu precisar, sempre vou precisar de uma saída, o meu disk vai retornar algo, e eu utilizo um DTO de saída para isso. Então veja que nós estamos pensando em um crude de categoria, a gente teve vários DTOs, de entrada e saída, e é exatamente o que a gente vai fazer a partir de agora.

---

← [Implementar o usecase de criação de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a04-implementar-o-usecase-de-criacao-de-categorias.md) · [Implementar DTO entrada e saída de cadastro](../m04-camada-de-aplicacao-categorias/f338-m04-a06-implementar-dto-entrada-e-saida-de-cadastro.md) →
