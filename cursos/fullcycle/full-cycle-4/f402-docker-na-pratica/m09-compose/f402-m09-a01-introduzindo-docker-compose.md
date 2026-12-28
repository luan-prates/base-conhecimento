---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Compose"
aula: 1
titulo: "Introduzindo Docker Compose"
duracao: "01:56"
status: transcrita
conteudo_id: 14644
video_id: "3435c233-c694-404f-a6bd-34fac3a93ae1"
temas: []
---

# Introduzindo Docker Compose

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Compose](f402-m09-compose.md)

← [Resumo do capítulo](../m08-network/f402-m08-a07-resumo-do-capitulo.md) · [Criando os primeiros serviços](../m09-compose/f402-m09-a02-criando-os-primeiros-servicos.md) →

## Transcrição revisada pela plataforma

Agora chegamos a um momento bem importante deste curso, que é quando vamos começar a falar, finalmente, sobre o Docker Compose. Tudo que aprendemos até agora serve para você entender como o Docker funciona, mas, convenhamos, sair digitando todos aqueles comandos o tempo inteiro é desgastante. Além disso, há uma grande chance de erros, dificuldade para documentar e compartilhar todo esse ambiente com outras pessoas.

No dia a dia, como desenvolvedores, buscamos praticidade. E é exatamente aí que entra o Docker Compose. Com ele, através de um arquivo — um manifesto explícito e declarativo — você consegue definir tudo o que deseja dentro do seu container. Em outras palavras, você pode especificar quais containers criar e todos os parâmetros necessários para a sua configuração.

A grande sacada do Docker Compose é que ele trabalha de forma multi-container. Cada container criado é entendido pelo Compose como um “service” ou serviço que está sendo executado. Dessa forma, ao utilizá-lo, a maioria das tarefas que antes precisávamos realizar manualmente com comandos do Docker passa a ser automatizada.

A partir de agora, vamos explorar o que é o Docker Compose e como ele funciona. Iremos criar diversos exemplos, mostrando como transportar as configurações e comandos que já executamos manualmente para o Docker Compose. E, com um simples comando, você terá todos os seus sistemas no ar. Então, vamos nessa para falar sobre Docker Compose!

## Transcrição

**[00:00]** bom pessoal, agora chegamos numa hora assim bem importante desse curso que é quando a gente vai começar a falar sobre finalmente o Docker Compose tudo que a gente aprendeu até agora é pra você sacar como que o Docker funciona mas é claro que sair digitando o tempo inteiro todos aqueles comandos é algo que é desgastante você tem uma chance bem grande pra erro, você não consegue documentar, você não consegue compartilhar com outras pessoas todo esse ambiente, né? Então, assim, tem uma série de coisas. E no dia a dia a gente quer facilidade pra gente como desenvolvedor. Então, nesse caso aqui, o que a gente vai fazer? A gente vai falar sobre uma ferramenta chamada de Docker Compose. O Docker Compose ele é um cara que através de um arquivo, tá?

**[00:51]** De um manifesto, né? Explícito, declarativo, você consegue definir tudo que você quer dentro do seu container, né? Ou seja, quais containers você quer criar e todos os parâmetros para a criação desse container ou desses containers. A grande sacada do Docker Compose é que ele trabalha com você de uma forma multi-container. E o mais legal de tudo isso é que cada container que ele cria, para ele isso é chamado de services ou serviços que ele está rodando. Beleza? Então, a partir de agora, a gente vai começar a falar sobre o que é o Docker Compose, como é que ele funciona, a gente vai criar diversos exemplos, e a maioria das coisas que a gente aprendeu a fazer na mão, digitando Docker alguma coisa, a gente vai transportar tudo isso utilizando o Docker Compose.

**[01:44]** E daí você vai ver como a coisa fica mais fácil e com um simples comando você tem todos os seus sistemas no ar. Fechou? Então, vamos nessa aí falar sobre docker compose.

---

← [Resumo do capítulo](../m08-network/f402-m08-a07-resumo-do-capitulo.md) · [Criando os primeiros serviços](../m09-compose/f402-m09-a02-criando-os-primeiros-servicos.md) →
