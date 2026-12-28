---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 5
titulo: "Racionais para Linguagens, Frameworks e Ferramentas"
duracao: "08:34"
status: transcrita
conteudo_id: 17524
video_id: "5dad688e-acd5-43df-92ef-d95b98e7d737"
temas: []
---

# Racionais para Linguagens, Frameworks e Ferramentas

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Racionais para mapeamento](../m03-skills/fc08-m03-a04-racionais-para-mapeamento.md) · [Skills oficiais da Anthropic](../m03-skills/fc08-m03-a06-skills-oficiais-da-anthropic.md) →

## Resumo da plataforma

### Skills por tipo de projeto
O tipo de software continua sendo um critério inicial para mapear skills, como já estabelecido anteriormente, mas aqui o ponto novo é usá-lo como base para especializações mais concretas. Quando um projeto é back-end, front-end, mobile ou full-stack, cada categoria impõe conhecimentos recorrentes que podem virar skills próprias do contexto da empresa ou do produto. Isso significa que nem toda skill precisa existir previamente no ecossistema: muitas surgem da necessidade real do projeto. A utilidade prática desse mapeamento é reduzir erro da IA ao transformar expectativas implícitas da equipe em instruções especializadas.

### Skills Language Oriented
Skills orientadas à linguagem cobrem problemas profundos demais para caber apenas em guidelines gerais. Boas práticas de Python ou TypeScript podem ficar em uma guideline, mas tópicos como otimização de performance em Python ou advanced types em TypeScript exigem instruções mais específicas, acionadas quando a tarefa realmente pede esse nível de detalhe. Essa separação evita inflar instruções genéricas com conteúdo altamente especializado. O resultado é uma IA mais precisa em tarefas técnicas de linguagem sem carregar contexto desnecessário o tempo todo.

### Skills Framework Oriented
Frameworks adicionam convenções, estruturas e decisões que não são resolvidas apenas por conhecer a linguagem base. Em Django, por exemplo, entram organização de pastas, localização de templates, modelagem, APIs e recursos administrativos; em React com Vercel ou em Spring Boot, surgem padrões próprios de uso e integração. Uma skill orientada a framework encapsula esse conhecimento operacional e reduz a necessidade de a IA improvisar ou buscar documentação externa. Isso melhora consistência arquitetural e acelera tarefas que dependem de convenções específicas do stack.

### Navegação na web como sinal de lacuna de skill
Quando a IA começa a fazer fetching na web para responder a uma solicitação técnica recorrente, isso costuma indicar falta de contexto especializado no projeto. Se a necessidade for relevante e repetitiva, vale verificar se já existe uma skill pronta ou se faz sentido criar uma. A vantagem é substituir buscas externas, páginas longas e contexto disperso por instruções organizadas e diretamente utilizáveis. Esse padrão também reduz custo de tokens e tende a tornar a execução mais estável.

### Skills Tools Oriented
Ferramentas do fluxo de desenvolvimento também podem ser encapsuladas como skills. GitHub Actions é um bom exemplo: embora a IA consiga gerar workflows genericamente, uma skill pode concentrar templates e decisões para cenários como CI, CD, push, Docker ou automação de code review. Isso transforma conhecimento operacional de tooling em um ativo reutilizável do projeto. Em vez de depender de geração ad hoc a cada pedido, a IA passa a operar com padrões mais previsíveis.

### Playwright como skill de ferramenta
Playwright pode ser tratado como uma skill orientada a ferramenta quando o objetivo é apoiar navegação, automação e tarefas ligadas ao front-end durante o desenvolvimento. Ao concentrar instruções específicas de uso em uma skill, a IA depende menos de consultas externas e pode até reduzir o uso de servidores MCP associados à ferramenta. A consequência prática é economia adicional de tokens e menor dispersão de contexto. Retomando a lógica de carregamento sob demanda já vista antes, a skill entra apenas quando a tarefa realmente envolve Playwright.

## Transcrição

**[00:01]** Bom, pessoal, a gente já fez um racional aqui, claro. Meu projeto é back-end, front-end, mobile, full-stack. Ok. Dependendo de como isso funciona, vai ajudar a gente a tomar decisão para qual tipo de skills que a gente vai ter. E você deve estar pensando, Wesley, mas existe uma skill de softwares back-end e front-end juntos, mais fio full-stack ou alguma coisa assim? Não necessariamente, podem ter sim esses tipos de skill, mas uma coisa que é importante é, quando você coloca isso na sua cabeça e consegue fazer esses tipos de definição, até mesmo você vai ter a capacidade de criar uma skill específica para o back-end e para o front-end da sua empresa, do seu projeto, tá? E aí, essas coisas acabam mudando, né? Ou mesmo assim, ah, meu projeto é mobile, cara. Então, normalmente, mobile, quando eu vou desenvolver, existem algumas coisas que todo mundo tem que saber para eu trabalhar com mobile.

**[01:00]** Ah, se eu vou trabalhar com front-end, tem coisas que eu tenho que levar em consideração. Ah, tem que levar em conta a responsividade, a parte full-stack. Ah, eu tenho que conseguir lidar muito bem com a integração de back-end em front-end e tudo mais. Lembre-se, pessoal, nem todas essas categorias que eu estou trabalhando aqui com vocês, não necessariamente são skills que existem para aquele determinado caso, mas podem ser Skills que vão passar a existir no seu projeto hoje, depois de hoje, porque você vai querer sair criando as suas Skills a partir de hoje, tá? E se você não quiser, se motive, tá? Pense bem, porque dá para você fazer com que a IA erre muito menos. O nível de experiência que você vai ter de desenvolvimento com IA vai ser completamente diferente, beleza?

**[01:55]** Então, vamos lá. Próximo ponto depois de Guidelines. A gente tem Skills que são Language Oriented. Então, o que isso significa? Como eu faço algo específico em Python? Então, por exemplo, como eu trabalho em otimizar performance em Python? Você consegue entender que eu posso ter Guidelines para trabalhar com Python? de boas práticas. Sim, mas performance é um assunto que é muito específico para a Python e, muitas vezes, em guidelines, você não pode ir tão a fundo nessa parte de performance. Então, vamos imaginar que você tem uma aplicação e o seu objetivo na sua aplicação agora é somente rodar parte de performance para ver se a coisa está funcionando bem.

**[02:48]** Então, nesse momento, você pode ter uma skill específica para resolver esse tipo de tarefa. Por exemplo, TypeScript. Eu posso ter uma guideline básica de boas práticas com TypeScript, mas... Se eu quiser trabalhar com tipos avançados em Typescript, ou seja, é algo mais orientado à linguagem e com nível de profundidade maior, eu posso, por exemplo, utilizar Typescript Advanced Types. É outra skill que você pode utilizar. Agora, começa a ficar interessante também quando você pensa em Framework Oriented. O que isso significa? Obviamente, posso estar chovendo molhado para vocês, né? Obviamente, todo framework tem uma linguagem de programação por trás, por isso que a gente tem guidelines de linguagem, a gente pode ter recursos específicos para você trabalhar com uma linguagem, language oriented e tudo mais, mas eu tenho o framework oriented, tá? E aí é quando a gente começa a descer o nível, por quê? Porque além de eu ter que saber programar em Python, Se eu for trabalhar com Django, que é um framework em Python, eu vou ter guidelines para utilizar boas práticas com Python, porém, o Django tem todo um padrão, uma convenção que você está acostumado a trabalhar com Django. A organização das pastas, onde você coloca os templates, como é que você cria os models, como é que você faz...

**[04:29]** a parte de API, como é que funciona a parte administrativa, como é que você cria esses componentes. Então, o que acontece nesse caso? São conhecimentos específicos de um framework. Então, eu quero trabalhar com boas práticas de React quando eu estou trabalhando com as coisas da Versal, por exemplo. Então, o que acontece? Eu posso ter um React framework onde eu tenho boas práticas para trabalhar com ele. Eu posso ter, por exemplo, Java Spring Boot, ou seja, eu quero uma skill que faça com que o meu desenvolvimento em Java na parte de Spring Boot seja carregado e vai fazer com que a IA sofra menos, ou que, às vezes, evite com que ela faça consulta externa para pegar algum detalhe do Spring Boot ou qualquer coisa desse tipo. Sabe quando você começa a perceber muito quando está faltando skills no seu projeto? É quando você começa a pedir para ir fazer as coisas, e daí, de repente, você vê ela fazendo fetching para a web, pesquisando algo.

**[05:41]** Entendeu? Então, faça isso aqui, não sei o quê, usando o Spring Boot para fazer isso, isso aqui, isso aqui, e, de repente, você vê ela consultando a web porque eu pedi algo que ela não sabe fazer. Provavelmente, se ela tivesse uma skill e isso fosse relevante, ela não precisaria fazer uma consulta na web, ela não vai gastar, não vai ter que renderizar uma página gigante fazendo um monte de coisa, não. Os dados vão estar muito bem organizados já para ela numa skill. Entende? Então, Outra regra, não vou dizer que é uma regra, mas é algo para te incomodar e a precisou ficar navegando na internet porque você pediu algo, veja se esse algo existe uma skill, tá? Porque se existir, às vezes vale mais a pena do que ficar fazendo ela fazer fetch o tempo inteiro, tá? Então, isso aí é uma dica que eu acho que vale a pena seguir e eu estou fazendo isso bastante e tem me ajudado bastante também, tá?

**[06:36]** E aí, nós temos Skills Tools Oriented, tá? Ou seja, todas as vezes que eu tenho uma ferramenta que eu vou trabalhar, eu posso ter uma Skill para ela, né? Então, por exemplo, eu tenho GitHub Actions Templates. O que significa? Às vezes eu quero criar uma GitHub Actions para eu fazer o meu Pipeline de CI e CD, tá? E, às vezes, eu posso pedir isso para a IA, e a IA faz muito bem porque ela também foi treinada para isso. Mas, existem muitos templates para diversos casos para você criar uma GitHub Actions. No caso onde eu vou fazer só um push, às vezes eu quero rodar um CI, às vezes eu estou querendo trabalhar com o Docker, às vezes eu estou querendo rodar um template de GitHub Actions para configurar um code review automático para o IA ou qualquer coisa desse tipo. Novamente, são skills focadas em fazer com que você consiga tirar o proveito da IA para ela fazer coisas baseadas nas ferramentas no dia-a-dia, tá? Então, isso é importante. Eu vou mostrar hoje na prática aqui para vocês também uma outra skill, que é de oriented ferramentas, que vai te ajudar bastante para você sentir isso, tá? Que é, inclusive, de playwright. Não sei se você utiliza o playwright para fazer navegação, front-end, etc., na hora que você está desenvolvendo, tá? Mas, existe uma skill específica de Playwright que vai ajudar muito você a fazer isso, evitando com que a IA procure ou até mesmo que ela fique usando os servidores MCP de Playwright. Pode fazer com que você gaste menos token ainda. Então, esse é um racional para mapeamento. Agora, para a gente não ficar só falando, eu quero mostrar, navegar e trazer aqui algumas ideias em relação a essa parte das skills. Vamos nessa.

---

← [Racionais para mapeamento](../m03-skills/fc08-m03-a04-racionais-para-mapeamento.md) · [Skills oficiais da Anthropic](../m03-skills/fc08-m03-a06-skills-oficiais-da-anthropic.md) →
