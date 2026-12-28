---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 5
titulo: "Sobre o registro de servicos no Nest.js"
duracao: "08:48"
status: transcrita
conteudo_id: 11616
video_id: "e5c364a0-f42d-44bf-8daf-20b40f72568c"
temas: []
---

# Sobre o registro de servicos no Nest.js

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Verificando erros de tipagem com tsc noEmit](../m10-integracao-com-nest-js/f344-m10-a04-verificando-erros-de-tipagem-com-tsc-noemit.md) · [Criando módulo Nest para Categoria](../m10-integracao-com-nest-js/f344-m10-a06-criando-modulo-nest-para-categoria.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuamos aqui no nosso CodeFlix, ou seja, vindo do catálogo. Agora vamos pensar em como que a gente vai fazer a integração mesmo do Core, da lógica das nossas regras de negócio do Core com o Nest, porque o Nest vai servir basicamente como a montagem da nossa API. Mas, dentro do Core, nós temos os repositórios, os casos de uso. Sempre nós temos ali algumas classes que vão receber algumas dependências. E, no Core, nós não temos nenhum lugar que a gente monta, que faz todo o lego para a coisa acontecer. A gente acaba fazendo meio que isso nos testes. Mas, indo para valer, como que a gente vai fazer isso? Nós podemos usar o próprio NestJS para poder organizar os nossos serviços e as dependências, porque o Nest tem um container de serviços.

**[00:53]** Ele gerencia isso muito bem. É um dos melhores frameworks para a gente poder trabalhar com isso. Então, vamos aqui para o VastCode para a gente poder entender como que a gente poderia fazer essa integração. Num momento, num projeto não purista, eu poderia chegar aqui na infraestrutura, que é onde nós temos as nossas dependências e também ali na camada de aplicação. Vamos pegar o caso... aqui do nosso repositório de SQLite. A gente recebe como dependência, inclusive agora o Nest vai começar a chiar sempre com as aspas aqui, não são erros, é por causa da configuração dele do priori. Ele quer substituir tudo que tem aspas por apóstrofe.

**[01:42]** A gente recebe aqui o category model. Então, como que eu conseguiria fazer com que o Nest gerenciasse isso para mim como serviço? A gente poderia usar o decorator injectable. E aí eu registro ele dentro de um módulo, do módulo, e eu conseguiria passar a referência aqui do meu category model. A mesma coisa aconteceria para os casos de uso. Posso chegar no meu caso de uso aqui. Deixa eu fazer a mesma coisa também. Injectable aqui. Mas a gente está querendo deixar o core o mais livre possível de bibliotecas.

**[02:34]** E aí que a gente tem que entender qual é o nosso objetivo ao trabalhar com CleanArchitect, com Domain-Driven-Design. Às vezes, você não está querendo necessariamente uma abordagem purista. E isso aqui é totalmente aplicável. Então, como que a gente faria? Eu quero fazer uma simulação aqui. A gente não vai fazer dessa forma, mas só para deixar como opção aqui. A gente vai criar um módulo de categoria aqui do Nest, mas eu não vou fazer isso no momento. Vamos pegar aqui o módulo principal. Então, eu quero registrar aqui a questão do SQLite. A gente vai ter aqui uma lib que a gente vai fazer um SQLite módulo, for root.

**[03:22]** A gente não instalou isso ainda. Aí que vem as configs de banco de dados, de database. A gente vai passar todos os módulos também. Aí temos que chamar o SQLite módulo de novo. For feature. Para dizer quais são os módulos que eu quero utilizar ali. Isso aqui é aplicado dentro dos módulos filhos aqui do app. Então, dessa forma, a gente passaria aqui o category SQLite repositório. Repositório.

**[04:11]** Desse modelo que está aqui, ele não conseguiria passar esse category módulo para cá. A gente não teria a instância dele. Então, a gente teria que registrar esse cara, mesmo eles estando aqui com injectable. Na verdade, da forma que a gente vai fazer nem precisa, a gente falaria assim, eu quero prover. A gente poderia até usar o nome da interface, para que a gente não dependa necessariamente dele. E aqui, eu usaria uma factory. Recebendo aqui. Na verdade, eu não precisaria receber nada, porque aqui já estaria reconfigurado o modem. A gente faria exatamente o que o compile está fazendo aqui. E nesse caso, a gente precisa criar a instância passando o módulo em si.

**[05:05]** Aqui, registrando com esse nome, porque eu não consigo registrar esse provide, é o que ele vai prover. Se eu passar uma referência de uma classe, então, no construtor aonde eu vou usar, tendo o injectable, é só passar ali o nome da classe, com o Reflect Metadata, o Nesh consegue injetar aqui. Mas, quando eu quero trabalhar dessa forma aqui, porque eu estou usando uma interface aqui, para não depender exatamente de uma implementação, então, eu não consigo passar uma interface, porque não é um valor que vai ficar aqui. A interface é descartada na compilação para o JavaScript. Então, eu tenho que passar uma string, o caso de uso, eu posso registrar.

**[05:55]** Então, eu colocaria aqui o createCategoryUseCase, que está com o injectable lá bonitinho. Aí, o Nesh, nesse caso de interface, ele não vai saber injetar a instância aqui automaticamente. Então, a gente usa o inject. É bom que fique claro o porquê que o inject existe, porque tem muitos momentos que os serviços são registrados como string ou para simbolizar uma interface, então, ele é aplicável aqui. Pronto. Então, isso aqui seria uma forma não purista. Os nossos casos de uso, os repositórios, iriam ter código ali para poder se adequar ao container de serviços do Nesh.

**[06:41]** Mas a gente não quer isso, então, a gente não vai trabalhar com esse injectable aqui. E a gente não vai trabalhar com esse inject e nem com o injectable ali em cima. Eu vou deixar isso aqui para depois... A gente vai mudando os arquivos aos pouquinhos. Então, a gente vai ter que registrar esses serviços todos. Eles vão ser registros manuais específicos, porque normalmente o registro no Nesh a gente só passa ali a classe. A gente vai ter que sempre passar, como não tem injectable, essa é a questão, essa é a lição da aula. Quando não tem injectable, a gente vai ter que ensinar para o Nesh o que ele vai ter que prover e como ele vai prover aquilo.

**[07:32]** E a gente sempre vai usar o UseFactory, porque a gente vai ter que determinar quais são as dependências e iniciar aquele serviço ali passando os valores correspondentes. Então, isso aqui também... Deixa eu tirar tudo daqui para não ter nenhuma surpresa depois no commit. Dessa forma, a gente vai ter essa pureza dentro do Core. E aí que fica a questão, porque às vezes você não precisa dessa pureza, você está criando ali o Core usando o DDD para ter uma modelagem mais rica e você pode usar o injectable. No nosso caso aqui, a gente quer que esse Core fique o mais puro possível, permitindo que a gente troque o framework.

**[08:18]** Não é porque a gente vai trocar ou porque vai acontecer essa troca. É justamente para a gente estimular aqui o exercício de que a gente pode ter esse Core, mesmo usando o Nest, ele pode ser completamente livre do Nest. É o Nest que vai depender dele e não o contrário. Mas aí a forma que você vai fazer, é você que vai escolher no seu projeto. Maravilha, pessoal? Então, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Verificando erros de tipagem com tsc noEmit](../m10-integracao-com-nest-js/f344-m10-a04-verificando-erros-de-tipagem-com-tsc-noemit.md) · [Criando módulo Nest para Categoria](../m10-integracao-com-nest-js/f344-m10-a06-criando-modulo-nest-para-categoria.md) →
