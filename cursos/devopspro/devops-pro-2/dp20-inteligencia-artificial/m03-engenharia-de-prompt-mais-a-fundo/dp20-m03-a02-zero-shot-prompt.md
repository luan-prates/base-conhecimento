---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Engenharia de Prompt Mais a Fundo"
aula: 2
titulo: "Zero-Shot Prompt"
duracao: "14:37"
status: transcrita
conteudo_id: 1287
video_id: "0645432e-912a-431f-a4af-df6e9740a50a"
temas: []
---

# Zero-Shot Prompt

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Engenharia de Prompt Mais a Fundo](dp20-m03-engenharia-de-prompt-mais-a-fundo.md)

← [Introdução](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a01-introducao.md) · [One-Shot e Few-Shot Prompting](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a03-one-shot-e-few-shot-prompting.md) →

## Material complementar

### Resumo da aula

<https://devfullcycle.notion.site/ebd/24a1423c038880b5add2fd94de515468>

###### Classificação de texto

```markdown
Classifique este email como spam ou não spam:
"Caro usuário, detectamos atividade suspeita em sua conta bancária. 
Clique no link abaixo para verificar seus dados e evitar o bloqueio de sua conta..."
```

###### Sumarização

```
Resuma o seguinte texto em três pontos principais introdução, desenvolvimento do conteúdo e encerramento:

A adoção de práticas de DevSecOps integra segurança ao ciclo de desenvolvimento de software desde o início. Esta abordagem proativa identifica vulnerabilidades antes da implementação, reduzindo custos de correção e minimizando riscos pós-lançamento. Equipes de desenvolvimento, operações e segurança trabalham colaborativamente, compartilhando responsabilidades. Ferramentas automatizadas realizam verificações de segurança contínuas, permitindo entregas mais rápidas sem comprometer a proteção. Em organizações que implementaram DevSecOps, estudos mostram redução de 60% no tempo de resolução de vulnerabilidades e diminuição de 27% nos custos de remediação.
```

###### Geração de conteúdo

```markdown
### Função
Você é um redator especializado em tecnologia da informação e inovação empresarial.

### Objetivo
Demonstrar como a computação em nuvem pode beneficiar empresas de pequeno porte, destacando suas vantagens práticas e acessíveis.

### Tarefa
Escreva um parágrafo explicando os principais benefícios da computação em nuvem para pequenas empresas, com foco em economia de custos, escalabilidade, flexibilidade e facilidade de acesso a recursos tecnológicos.
```

###### Especificação de output

```markdown
Analise as vulnerabilidades deste código Python e retorne sua resposta em formato de tabela com três colunas: Vulnerabilidade, Impacto (Alto/Médio/Baixo), Solução Recomendada.
```python
def authenticate(username, password):
    if username == "admin" and password == "password123":
        return True
    return False

def execute_query(query):
    # Connect to database
    db = connect_to_database()
    # Execute query directly
    result = db.execute(query)
    return result
```    
```

## Transcrição

**[00:00]** Vamos começar aqui com o Zero-Shot Prompt. O Zero-Shot Prompt é o prompt mais simples, é a forma mais simples de você interagir com a inteligência artificial ou com o LLM. Significa que ele não é poderoso, que você não vai ter o resultado que você quer? Muito pelo contrário, você pode utilizar o Zero-Shot Prompt em prompts poderosos, tendo aí a execução da sua tarefa de forma eficiente, tendo aí o retorno do resultado da maneira que você quer, e você está utilizando essa técnica que é relativamente simples. Mas qual é a base do zero-shot prompt? O que significa esse zero-shot? Zero-shot significa que você não está mandando nenhum exemplo no seu prompt. Então, toda vez que você envia uma tarefa para a inteligência artificial, quando você solicita o retorno de uma informação, mas você não dá nenhum exemplo de como você quer esse retorno, de como você quer que essa tarefa seja executada, você está utilizando o zero-shot.

**[01:01]** Então, zero short nada mais é do que um prompt que não tem ali um exemplo estruturado do retorno ou da execução da tarefa. Como eu disse, ele é simples, mas não significa que ele não é poderoso. E ele é utilizado principalmente quando você quer executar tarefas simples ou lidar com informações que têm um grande volume dentro do seu modelo. Então, você tem uma tarefa simples para executar, que é muito comum de ser executada, Ou você está trabalhando com informações, com uma base de informações, você tem certeza que o seu LLM é alimentado? Cara, o zero shot é uma excelente estratégia, uma excelente técnica para você utilizar. Como eu já disse aqui, se você tá começando, se você tá dando seus primeiros passos ou se você tá iniciando a estruturação de um prompt, ele é um excelente ponto de partida. Ele é um excelente start. E aí tem um ponto também muito importante que a galera se confunde bastante.

**[02:02]** Você tem que entender que exemplo não significa informações que você esteja passando para a sua inteligência artificial. Então, vamos lá. Digamos que você está trabalhando com o resumo de um texto. Você pegou um texto, você montou o seu prompt, enviou para o LLM, para a inteligência artificial e pediu para ele resumir. Ele é um zero-shot prompt. Mas Fabrício, eu estou enviando o texto. O texto não é um exemplo. Você não está mandando a forma que você quer que ele estruture, um exemplo de estruturação desse resumo. Você está mandando informação, instrução de retorno. Quando você diz como você quer que seja retornado. Quero que retorne em formato de tabela, em formato de markdown, em formato de JSON. e você não manda um exemplo desse formato, você também está trabalhando com o Zero-Shot. Então, informações resumidas, base de dados, instruções de output não são exemplos e eles entram aqui no Zero-Shot. Vai ficar mais claro agora que a gente vai rodar aqui alguns exemplos.

**[03:06]** Então eu peguei aqui alguns exemplos que eu quero mostrar aqui pra você. A gente vai utilizar aqui o Playground da OpenAI. Você pode utilizar o CloudAI, você pode utilizar da Antropica, pode utilizar o Gemini do Google, não tem problema. Aqui a gente vai utilizar da OpenAI, que, cara, é o mais popular, que normalmente a galera utiliza mais. O link de todos eles vai estar aí embaixo, tá? Para vocês acessarem. Mas, basicamente, a estrutura é igual. A gente já navegou aqui. A gente vai escolher aqui o modelo. Eu só vou mudar aqui o modelo. Eu vou trabalhar aqui com um modelo chamado Mini, certo? Porque eu não quero gastar aqui muito com o 4.1. e eu quero trabalhar com um modelo que tenha menos reasoning, tenha menos raciocínio, para a gente ver aqui exatamente a diferença de um prompt para o outro. Então, beleza. Vamos fazer aqui um exemplo. Eu vou pegar aqui um exemplo para classificação de texto, para a gente classificar aqui um texto. Eu vou fechar esse cara e a gente vai utilizar esse carinha aqui. Vamos lá. Opa, fechei aqui errado.

**[04:21]** Aqui ó, vamos botar ele aqui. Então o que eu tô fazendo aqui nesse prompt inicial? Novamente, eu vou colocar o prompt, vou botar todos os links aí de Playgrounds aí embaixo. Então o que eu tô fazendo aqui ó? Eu tô dando uma instrução pra ele classificar um e-mail como spam ou não spam. E aí tá dizendo aqui ó, claro usuário, detectamos atividade suspeita em sua conta bancária. Clique no link abaixo para verificar seus dados e evitar o bloqueio da sua conta. Não me parece um spam, parece até um aviso né, um e-mail urgente. Mas vamos ver o que que ele vai me dizer aqui. ele vai raciocinar. Esse e-mail ele deve ser classificado como um spam. Motivo a mensagem de alerta, urgente para gerar medo e ação rápida. Solicitação para criar um link, verificar os dados, práticas comuns em golpes de Phising, sei lá, não sei, meu inglês é péssimo. Linguagem genérica, claro, usuário sem personalização, indicação de possível fraude. Putz, então olha só que interessante. Eu olhei aqui, pô, parece uma mensagem de alerta. Então, na minha visão, cara, putz, não é um spam. Mas, por conta do padrão aqui da mensagem, ele identificou que é um spam assim. Vamos mudar? Eu vou pegar aqui esse mesmo texto. Deixa eu pegar ele aqui e vou limpar. Só que ao invés de colocar caro usuário, eu vou botar aqui caro Fabrício Veronese. Detectamos atividade suspeita em sua conta bancária. No banco. Vamos botar aqui. Vamos botar XPTO. Vamos colocar aqui o nome de um banco específico. Vamos dar mais especificidade e ver o que ele vai falar.

**[06:12]** Olha lá, ele mesmo assim identificou como um spam. Vamos mudar aqui agora um pouquinho. Deixa eu ver aqui. Eu estou brincando aqui com vocês, mas é só para vocês verem que o resultado é dinâmico. Então, vamos mudar aqui. Clique no link abaixo para verificar seus dados. Vou fazer o seguinte. Entre em contato com a sua agência. E aí eu vou colocar aqui e ele ainda está classificando como spam. Então, cara, eu não vou tentar mudar aqui de novo, mas ele classificou aqui como spam. Bom, independente dele estar mostrando se é spam ou não, é importante entender aqui a estrutura desse prompt. Se você reparar, eu não coloquei aqui nenhum exemplo de como eu quero que ele retorne.

**[07:05]** Eu coloquei aqui a tarefa que eu quero e que ele analisa ali o texto. Eu dei o contexto e dei a tarefa. Então isso aqui é um exemplo de zero short prompt. Vou pegar aqui um outro. Vou pegar aqui agora um exemplo para ele resumir um texto. Sabe aquele e-mail, aquela reunião que poderia ter sido um e-mail? Você pode pegar a transcrição dessa reunião que você teve, e aí tem diversas ferramentas de IA para isso, e você pode colocar aqui um prompt para resumir esse conteúdo, da mesma forma que eu estou fazendo aqui. Eu criei aqui um prompt falando, resumo o seguinte texto em três pontos principais, introdução, desenvolvimento do conteúdo e encerramento.

**[07:52]** Então, olha só que legal. Deixa eu pegar aqui e colocar num notepad esse prompt, que vai ficar melhor da gente analisar. Então aqui, olha só que interessante. Eu peguei aqui e coloquei no meu prompt para ele resumir um texto em três pontos. A introdução, o desenvolvimento do conteúdo, certo e aqui o encerramento eu passei aqui o texto percebe que aqui eu já coloquei aqui a tarefa eu passei o contexto que é o conteúdo do texto que eu quero que ele estrutura e que ele separe os pontos eu dei pra ele também aqui o retorno como eu quero que ele me retorne aqui o output formato mas aqui novamente Eu não dei nenhum exemplo. Eu não falei aqui para ele como eu quero que ele retorne. Ou melhor, eu não dei aqui um exemplo de como eu quero que ele retorne. Eu falei como eu quero que ele retorne apenas. Então, eu vou colocar aqui de novo e vou executar. E aí, ele vai me dar a introdução, o desenvolvimento e vai me dar aqui também um encerramento. Ele fala adoção de DevOps, integra a segurança ao ciclo de desenvolvimento, e depois ele dá aqui o desenvolvimento, as equipes de desenvolvimento, operações, parará, e depois o encerramento. Então percebe que eu consigo executar diversas tarefas, eu consigo executar aqui a construção das minhas ideias aqui, do meu conteúdo,

**[09:33]** mesmo utilizando só o zero-shot. Então, eu consigo estruturar um retorno, tudo isso colocando no meu prompt de forma estruturada, mas sem colocar exemplo nenhum. Então, deixa eu pegar aqui um último exemplo que a gente vai trabalhar, onde eu vou definir aqui para ele analisar as vulnerabilidades de um código. Então, olha só que legal. Eu tenho aqui a tarefa, analise as vulnerabilidades desse código Python e retorne a sua resposta em formato de tabela com três colunas. Então, de novo, eu dei aqui a tarefa, eu estou dando aqui para ele o contexto, que é aqui o meu código Python, e eu estou falando aqui o retorno. Cara, me entrega uma tabela com três colunas. Vulnerabilidade, impacto e solução recomendada. Então, cara, eu tô executando aqui uma tarefa e ele vai me retornar sem eu dar exemplo nenhum. Então, vou limpar aqui de novo e aí eu vou colar aqui a informação. E aí ele vai, ó lá, gerar pra mim aqui todo o meu conteúdo percebe aqui ó ele gerou aqui para mim ó aqui está a análise de vulnerabilidade encontrada no código fornecido no formato solicitado vulnerabilidade uso de senha fixa e fraca no código a gente nem viu o código mas aqui ó eu tenho uso de usuário e senha aqui no código. Então, ele já sinaliza isso aqui para mim. Utilizar um sistema seguro de armazenamento de senha e tal, falta de verificação em hashing de senha, autenticação muito simplista, sem controle de acesso. Ele vai me dando aqui tudo o que tem de errado no meu código, com formato de tabela exatamente como eu solicitei. Então,

**[11:28]** De novo, você percebe que o uso do zero-shot, por mais que ele seja simples, a gente criou aqui prompt extremamente simples, ele é poderoso. Se você reparar, a gente fez aqui a análise de informação, análise aqui de um código, nós fizemos aqui a estruturação de um texto e também fizemos ali a verificação de um tipo de conteúdo, no caso aqui, um e-mail. Então tem diversas formas de você utilizar o ZeroShot. Você vai utilizar mais em tarefas comuns e bem estabelecidas, como a gente fez aqui. Tradução, resumo, classificação. Pode fazer aqui uma pequena análise de código, como a gente fez aqui. Consultas, que você vai trabalhar com conhecimentos em geral, com aquela base de conhecimento que você tem certeza que o LLM já tem.

**[12:26]** bastante informação com situações claras e você vai utilizar ele também para você começar a refinar aqui os seus prontos agora o zero shot ele é simples você consegue ter bons resultados mas é claro que ele tem limitações Quando a gente fala em tarefas complexas, ele vai ter pouco desempenho. Por quê? Porque eu estou estruturando o meu prompt com tarefas simples, estou dando contexto, mas casos complexos ele vai ter dificuldade em resolver. Ele também vai ter dificuldade quando a gente trabalha com um domínio específico de conteúdo. Se eu estou trabalhando com uma área específica de conteúdo, ele vai ter dificuldade.

**[13:12]** Também vai ter dificuldades em trabalhar, você vai ter problemas na hora de trabalhar com zero-shot quando a gente trabalha com ambiguidades de interpretação. O que é isso? Vamos supor aqui que a gente está trabalhando, falando de DevOps e tudo mais, e quando a gente coloca a palavra Windows, o Windows pode ser plural de janelas e também pode ser o Windows, o sistema operacional. Então, quando a gente trabalha com termos que têm essa ambigüidade, pode acontecer do zero shot ele se perder, ele alucinar por conta dessa estrutura simples que ele tem. Então, quando você trabalha com atividades complexas, quando você trabalha com informações que exigem uma profundidade de informação, é muito fácil ele alucinar.

**[14:02]** Então, tarefas mais complexas, tarefas que exigem mais profundidade ou até uma pessoalidade no retorno, eu não recomendo que você utilize o ZeroShot. Ele é mais para tarefas genéricas, para tarefas que têm ali uma gama grande de informação já no modelo e para você dar ali o seu primeiro espaço. Para você ter uma personalização melhor, para você ter uma estrutura melhor para casos complexos, você vai utilizar outras técnicas que a gente vai ver agora em seguida.

---

← [Introdução](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a01-introducao.md) · [One-Shot e Few-Shot Prompting](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a03-one-shot-e-few-shot-prompting.md) →
