---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Gestão e versionamento de prompt"
aula: 3
titulo: "Gestão e controle de versão"
duracao: "07:04"
status: transcrita
conteudo_id: 16716
video_id: "ef4e9b23-c401-47dc-b144-c3032afef25f"
temas: []
---

# Gestão e controle de versão

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Gestão e versionamento de prompt](fc06-m06-gestao-e-versionamento-de-prompt.md)

← [Prompts para produtividade em equipe](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a02-prompts-para-produtividade-em-equipe.md) · [Documentação e categorização](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a04-documentacao-e-categorizacao.md) →

## Resumo da plataforma

### Repositório central de prompts
Um repositório de prompts para uso geral concentra, em um único lugar, os prompts compartilhados pela equipe ou mantidos para reaproveitamento pessoal. Essa organização evita que o mesmo prompt fique duplicado em vários projetos e reduz a perda de contexto sobre qual versão está melhor ou mais atual. Retomando a ideia de versionamento já estabelecida, o avanço aqui é tratar o armazenamento local como uma decisão de arquitetura de trabalho, não apenas como conveniência.

### Problema de copiar o repositório inteiro para dentro do projeto
Clonar toda a coleção de prompts para dentro de cada projeto cria ruído operacional e aumenta o risco de ambiguidade. Ferramentas com IA podem ler essas pastas e encontrar guidelines, comandos e contextos conflitantes, misturando instruções de TypeScript, Go, Python ou de outros cenários que não pertencem ao projeto atual. O efeito prático é expor o ambiente de trabalho a instruções irrelevantes que podem interferir no comportamento esperado da IA.

### Links simbólicos na pasta `.prompts`
Link simbólico é um atalho do sistema de arquivos que aponta para um arquivo ou diretório real em outro local. Em vez de copiar prompts para dentro do projeto, a estratégia é criar uma pasta `.prompts` e expor nela apenas os prompts necessários por meio desses links. Isso mantém o projeto enxuto, preserva a fonte única no repositório central e permite selecionar exatamente quais prompts ficam visíveis no contexto de trabalho.

### Isolamento físico entre projeto e repositório geral
Separar fisicamente o projeto do repositório geral de prompts reduz acoplamento e evita contaminação de contexto. O projeto continua contendo apenas o que pertence à sua execução e manutenção, enquanto o repositório geral funciona como biblioteca reutilizável. Essa distinção é importante porque nem todo prompt acessível na máquina deve estar presente no espaço que a IA usa como referência durante o desenvolvimento.

### Uso de `.gitignore` para links locais
A pasta `.prompts` criada para consumo local não deve entrar automaticamente no controle de versão do projeto quando ela apenas referencia prompts genéricos externos. Adicionar essa pasta ao `.gitignore` impede que links simbólicos locais sejam commitados por engano e evita dependências implícitas de caminhos específicos da máquina de cada desenvolvedor. O resultado é um repositório de código mais limpo e menos sujeito a inconsistências entre ambientes.

### `Agents.md` e arquivos equivalentes como forma de prompt
Prompt, nesse contexto, não é apenas um bloco de texto colado manualmente em uma interface. Arquivos como `Agents.md`, `Claude.md` e equivalentes funcionam como instruções persistentes consumidas por ferramentas e agentes, podendo definir comportamento, contexto técnico e comandos executáveis. Por isso, eles devem entrar na mesma disciplina de organização aplicada aos demais prompts, inclusive quando forem reutilizáveis entre projetos.

### Prompts genéricos versus prompts específicos de projeto
Prompts de uso geral são coringas reutilizáveis: ajudam no dia a dia, mas não pertencem semanticamente a um projeto específico. Já prompts específicos do projeto — como um `Agents.md` próprio, comandos dedicados ou workflows particulares — fazem parte do funcionamento daquele repositório e devem ser salvos dentro dele. A regra prática é simples: se o prompt descreve convenções, contexto ou automações exclusivas do projeto, ele deixa de ser biblioteca compartilhada e passa a ser artefato do próprio projeto.

### Fluxo prático de organização
O fluxo operacional fica assim: mantenha um repositório central com prompts genéricos versionados, clone esse repositório localmente e, em cada projeto, crie uma pasta `.prompts` com links simbólicos apenas para os itens relevantes. Se o projeto exigir instruções próprias, salve esses arquivos diretamente no repositório do projeto, sem depender do acervo genérico. Essa combinação conecta governança e praticidade: reaproveitamento para o que é comum, versionamento local para o que é específico.

## Transcrição

**[00:00]** Bom pessoal, como eu falei no vídeo anterior, Prompt é como software, você vai mantendo o histórico aí. Independente se esse seu Prompt é pra sua equipe ou pra você, Recomendo da mesma forma o que você vai fazer, ou seja, você vai manter o controle de versão. Obviamente que quando for você que desenvolver o prompt para você em um repositório seu, que é somente você, você não vai manter, como se diz, você não vai fazer PR e Code Review em cima do seu próprio prompt, obviamente. Quando você está em equipe, é importante a gente ter essa mentalidade. Agora, como que eu organizo e coloco isso dentro do meu computador? Aqui que eu acho que é a grande questão. Eu recomendo que você tenha um repositório de prompts para uso geral. O que isso significa? Todos os prompts da sua equipe vão ficar guardados nesse repositório.

**[01:04]** Como que isso vai funcionar na prática no seu dia a dia? Por quê? Porque quando a gente está falando que todos os prompts vão ficar na sua máquina, a gente tem que entender que a gente tem uma pancada de tipos de prompt. Então, você vai ter que estruturar muito bem essas pastas e essa organização para que fique fácil de encontrar. Mas, mesmo assim, uma vez que você tem acesso a todos esses prompts, a gente também entende que você não precisa, e você não vai precisar, usar todos eles. Imagina que eu tenho prompts para trabalhar com TypeScript, prompts para trabalhar com Go, prompts para trabalhar com Python, prompts para fazer testes em linguagens diferentes... Então, você acaba tendo uma infinidade de prompts. E a grande questão aqui é, quando eu baixo um repositório, Eu não quero, tá? Isso tome muito cuidado, tá? Eu não quero que você coloque essa pasta inteira desse prompt colado dentro do seu projeto que você vai trabalhar.

**[02:06]** Por que eu estou dizendo isso? Porque, invariavelmente, a inteligência artificial, o que ela vai fazer em algum momento? Ela vai ler essa pasta clonada de prompts. E aí, imagina uma IA sair lendo um monte de pastas com guidelines completamente diferentes, com contextos totalmente diferentes. Isso pode gerar um grande nível de ambiguidade. Então, o que eu recomendo que você faça aqui nesse ponto é o seguinte, você clone a pasta, e também, para facilitar a sua vida e você não ficar com uma pasta gigante dentro do seu projeto para você trabalhar, o que eu recomendo que você faça? Faça um link simbólico somente nos prompts que vão te interessar.

**[02:52]** Então, você vai estar dentro do seu projeto, você pode ter uma pasta lá, .prompts, dentro dessa pasta você cria links simbólicos apontando para pastas desse projeto, assim você não precisa ter acesso a todas as pastas ali que você for trabalhar. Coloca um .git ignore também para garantir que isso não vai cair no seu controle de versão de forma alguma, tá? Então, eu acho que isso aqui já é uma forma bem clara para que você consiga utilizar prompts no seu dia a dia para te ajudar. E existem pontos importantes que eu queria trazer aqui para você também. Por quê? Quando eu estou falando em prompts, esses prompts não necessariamente são apenas os textos e as instruções e tudo mais. Esses prompts podem ser, por exemplo, o Agents.md, que está virando cada vez mais padrão, ou seja, tanto o Codecs da OpenAI, o Gemini, o Cloud, ele busca também por Agents.md, provavelmente acredito que isso vai virar uma tendência, mas mesmo assim pode ser um cloud.md. Esse cloud.md pode ter instruções bem específicas sobre a tecnologia que você está utilizando e tudo mais. Então, o ponto importante é que esses prompts não são apenas qualquer tipo de prompt. Você pode simplesmente ter prompts que são comandos do cloud, por exemplo, Pode ser prompt, que eles vão ser realmente o que vai ser executado. Então, vai depender muito de como que você quer organizar. Mas eu acredito que a lógica principal é, mantenha o seu projeto que você está desenvolvendo isolado do repositório que você clonou.

**[04:40]** A forma que eu mais gosto de trabalhar é com link simbólico, porque daí eu acabo não tendo problema em ficar com um monte de tranqueira que eu não queria e eu acabo organizando as minhas pastas do meu projeto de uma forma muito bacana e que fica legal ali para mim, porque eu trago somente os comandos, somente os arquivos que fazem sentido ali naquele momento. Então, você faz trabalho nesse flow aqui. Ah, Wesley, não gostei desse jeito, eu prefiro ficar copiando e colando a coisa no meu cursor, no meu VSCode..." Cara, faz o que você achar melhor que te deixe mais produtivo. Mas eu acho que o mais importante de tudo é que esses prompts não fiquem voando em tudo quanto é projeto do seu computador. Eu já passei por isso e eu acabei... Onde que eu guardei esse prompt? Esse cloud.md estava melhor do que esse outro, daí eu acabei me perdendo completamente, tá? Então, foque sempre num único repositório e aí você vai criando links simbólicos e você consegue aproveitar em outros projetos. Minha recomendação, tá? Agora...

**[05:47]** Isso aqui que eu acabei de te falar é para prompts mais genéricos, uso geral. E o que isso significa, prompt de uso geral? São prompts coringa que você vai ter para te ajudar no dia a dia, mas eles não são prompts específicos para aquele projeto em si. E a gente sabe que, conforme o projeto que a gente está trabalhando, ele vai ganhando forma, ou se ele já existe uma forma, vamos dizer, ali, de trabalhar, você vai precisar de prompts específicos para esse projeto. Ele vai ter, por exemplo, um agents.md, um cloud.md, um codec, não interessa o nome, próprio para aquele projeto. Ele pode ter comandos próprios para aquele projeto. Ele pode ter workflows próprios para aquele projeto. Aí, nesse caso, tá?

**[06:35]** você, sim, vai salvar esses prompts dentro do projeto, porque esse prompt faz parte desse projeto. Então, são coisas bem diferentes. Prompts para repositórios de uso geral e o prompt que você está fazendo especificamente para aquele projeto. E aí, tem algumas coisas que eu considero importantes que você leve em consideração. Vou falar isso agora no nosso próximo vídeo.

---

← [Prompts para produtividade em equipe](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a02-prompts-para-produtividade-em-equipe.md) · [Documentação e categorização](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a04-documentacao-e-categorizacao.md) →
