---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Engenharia de Prompt Mais a Fundo"
aula: 3
titulo: "One-Shot e Few-Shot Prompting"
duracao: "14:50"
status: transcrita
conteudo_id: 1288
video_id: "ee635e87-6db6-4c37-b7a4-edd3e96422d7"
temas: []
---

# One-Shot e Few-Shot Prompting

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Engenharia de Prompt Mais a Fundo](dp20-m03-engenharia-de-prompt-mais-a-fundo.md)

← [Zero-Shot Prompt](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a02-zero-shot-prompt.md) · [Chain-of-Thought Prompting](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a04-chain-of-thought-prompting.md) →

## Material complementar

### Resumo da aula

<https://devfullcycle.notion.site/ebd/24a1423c03888066a354f55fbdb26511>

###### Zero-Shot (sem exemplos)

```markdown
Classifique o seguinte tweet como "positivo", "negativo" ou "neutro":

"O novo sistema está tão lento que mal consigo terminar meu trabalho. #frustrado"
```

###### One-Shot (um exemplo)

```markdown
Classifique o tweet como "positivo", "negativo" ou "neutro":

Tweet: "Adorei a atualização do aplicativo! Muito mais rápido agora."
Classificação: positivo

Tweet: "O novo sistema está tão lento que mal consigo terminar meu trabalho. #frustrado"
Classificação:
```

###### Few-Shot (vários exemplos)

```markdown
Classifique o tweet como "positivo", "negativo" ou "neutro":

Tweet: "Adorei a atualização do aplicativo! Muito mais rápido agora."
Classificação: positivo

Tweet: "O filme não foi bom nem ruim, apenas mediano."
Classificação: neutro

Tweet: "O atendimento ao cliente foi horrível, esperei 2 horas na linha."
Classificação: negativo

Tweet: "O novo sistema está tão lento que mal consigo terminar meu trabalho. #frustrado"
Classificação:
```

###### Exemplos de Few-Shot Prompting - Resposta bem estruturada e padronizada

```
Responda as seguintes perguntas sobre DevOps seguindo o formato estruturado:

Pergunta: O que é Integração Contínua?
Resposta:
Definição: Integração Contínua (CI) é uma prática de desenvolvimento de software onde os membros da equipe integram seu trabalho frequentemente, geralmente várias vezes ao dia.
Benefícios: Detecção precoce de erros, redução de conflitos de merge, feedback mais rápido.
Ferramentas populares: Jenkins, GitLab CI, GitHub Actions, CircleCI.

Pergunta: O que é Infraestrutura como Código?
Resposta:
Definição: Infraestrutura como Código (IaC) é o gerenciamento e provisionamento de infraestrutura através de código em vez de processos manuais.
Benefícios: Consistencia, repetibilidade, versionamento, automação de processos.
Ferramentas populares: Terraform, AWS CloudFormation, Ansible, Puppet.

Pergunta: O que são Containers?
Resposta:
```

## Transcrição

**[00:00]** Vamos falar agora sobre a próxima ou as próximas técnicas depois do zero shot, que é o one shot prompt e o field shot prompt. Eu falei que o zero shot não retornava, ou melhor, não fornecia nenhum exemplo para execução da tarefa ou para retornar a informação, para ter o meu output. O one shot e o few shot já são diferentes, eles fornecem exemplos de retorno ou de execução. O one shot é quando eu tenho só um exemplo. Tem lá um exemplo, coloquei um exemplo simples, passei e agora ele entra como one shot. O field shot é quando eu coloco vários exemplos. Então, quando eu trabalho com uma especificidade maior da minha tarefa, ou quando eu preciso ter uma especificidade maior das informações que o LLM vai trabalhar, quando eu preciso ter essa precisão maior para evitar alucinações, eu vou utilizar o one shot e o field shot pronto.

**[01:02]** Eu sempre recomendo utilizar primeiro o zero shot, analisar o resultado. O resultado não foi exatamente o esperado. E aí você começa a colocar um exemplo, no caso, o one shot. Depois, caso não fique legal, você pode colocar aqui mais exemplos. Então, além de ajudar a direcionar também a sua resposta, você vai dar mais personalidade ao conteúdo. Você vai dar um exemplo, inclusive, da linguagem que você quer que seja utilizado. Já viu alguns casos em que você vê um texto, e eu vou contar aqui para você, segredo, eu utilizo bastante para montar alguns textos, algumas descrições, principalmente dos vídeos do canal, mas você já percebeu que muitas vezes você vê esse texto e, não parece que é IA, parece que realmente é a pessoa que está escrevendo. Por quê? Porque está utilizando o Fieldshot e o InShot Prompt, porque tem ali um exemplo da pegada, da linguagem que a pessoa quer que seja trabalhada. Então, ele é muito útil quando você quer dar direcionamento maior na tarefa, quando você quer mais especificidade no retorno de uma informação, ou para dar uma certa personalidade. Então vamos dar uma olhada aqui em alguns exemplos. De novo, eu tenho aqui o nosso Playground aqui da OpenAI e alguns exemplos aqui de prompts que a gente vai utilizar. Vou copiar e colar aqui e a gente vai analisar a estrutura desses prompts. Então vamos lá. Vamos pegar aqui primeiro um exemplo onde eu tenho um zero shot, onde eu não tenho aqui um exemplo de retorno.

**[02:51]** Vamos lá, deixa eu pegar aqui o Notepad. E aí, olha só, classifique o seguinte tweet como positivo, negativo ou neutro. E aí eu vou pegar aqui e vou colocar lá no terminal, ou melhor, no meu laboratório de prompt. Mas só analisando aqui, só por essa hashtag frustrada, a gente sabe que vai ser algo negativo. Mas você percebe que aqui está muito parecido com o que eu fiz no zero shot. Na verdade, eu uso aqui o zero shot. Eu pedi para ele me retornar como positivo, negativo ou neutro. Dei aqui o contexto, que é o conteúdo, mas eu não falei nada que eu quero aqui, como eu quero que seja retornado. Então agora, eu vou pegar aqui.

**[03:39]** Vou colocar aqui o meu prompt, executar, e olha lá, ele vai falar, o tweet é classificado como negativo. Agora vamos trabalhar aqui a estrutura do one shot. Eu vou pegar aqui novamente o notepad e vamos lá. Olha como é que mudou. Eu peguei aqui a mesma ideia e coloquei, classifique o tweet como positivo, negativo ou neutro. E aí eu coloco aqui um tweet, ó, adorei a atualização do aplicativo, muito mais rápido agora. Ele me dá aqui já a classificação como positivo. Então aqui eu dei um exemplo de como eu quero que ele retorne essa informação. twitch e classificação e aí aqui ó eu tenho a mesma coisa o novo sistema está tão lento que mal consigo terminar meu trabalho hashtag frustrado e a classificação eu deixo em branco porque o que eu quero que classifique esse cara aqui então aqui eu vou colocar aqui no meu terminal e ela diz classificação negativo e aí você vê que aqui ó ele botou classificação negativo que ele completa aqui a minha saída mas aqui eu não dou ainda muitos insumos Porque eu estou dando aqui só um exemplo, no caso o positivo. Eu posso colocar aqui exemplos de positivo, negativo e também de neutro. Fazendo o que? Colocando mais exemplos. Então vamos lá de novo.

**[05:12]** Eu vou colocar esse cara aqui. Vamos lá. Mesma coisa. Classifique Twitch como positivo, negativo ou neutro. E aí ele mostra. Adorei a aplicação. Parará. Positivo. O filme não foi bom nem ruim. Apenas mediano. E aí ele bota aqui ó. neutro e aí o atendimento ao cliente foi horrível esperei duas horas na linha negativo e aí eu coloco aqui o mesmo exemplo e ele vai me dar aqui a classificação de novo o que eu quero que ele retorne eu deixo em branco para ele preencher ali com a informação e aí beleza classificação negativo Aqui é até um exemplo muito simples, porque eu estou falando para ele interpretar o sentimento de um texto. Agora, vamos aqui para um caso mais complexo. Deixa eu apagar aqui e eu vou pegar aqui um outro prompt.

**[06:05]** E aí, esse cara aqui, ele já é diferente porque eu quero que ele responda perguntas para mim, mas de uma forma estruturada, não é simplesmente responder uma pergunta. Então aqui eu tenho uma sequência de perguntas e aqui a resposta com definição, benefícios e ferramentas populares. Então percebe que, olha só, Eu quero aqui que ele responda as perguntas sobre DevOps e seguindo o formato estruturado. Então, eu quero que ele responda uma pergunta com uma estrutura definida, onde eu tenho pergunta e a resposta com definição, benefícios e ferramentas populares. Então aqui, como exemplo, eu botei o que é integração contínua e aí ele diz.

**[06:55]** Eu botei aqui a definição, integração contínua, CI é uma prática de desenvolvimento de software, onde os membros da equipe integram o seu trabalho frequentemente, geralmente várias vezes ao dia. Eu boto aqui benefício, detecção precoce de erros, redução de conflitos, mede feedback mais rápido. ferramentas populares, Jenkins, GitLab, GitHub Actions e CircleCI. Então eu estruturei aqui a pergunta, a resposta e o formato que eu quero que ele retorne para mim a resposta. Certa resposta com definição, benefícios e ferramentas. Eu não coloquei em nenhum lugar aqui como eu quero que seja retornado, mas eu dei um exemplo. E aí o LLM vai entender essa estrutura que eu quero que seja retornado e vai entregar para mim. E aí eu coloquei aqui um outro exemplo, trabalhando com o Field Shot Prompt.

**[07:52]** E aí aqui, pergunta, o que é infraestrutura como código? A resposta, eu boto definição, infraestrutura como código, ou IAC, é o gerenciamento e provisionamento de infraestrutura através de código, em vez de processos manuais. E aí? Coloquei aqui a resposta, benefícios, consistência, repetibilidade, versionamento e automação de processo. Ferramentas populares, coloquei aqui também. E aí, esse foi mais um exemplo, trabalhando com o Fieldshot. E aí, agora eu quero que ele responda o que são containers. E vamos ver o que ele vai responder aqui para mim. E aí, vamos lá. ele vai responder com a mesma estrutura que eu coloquei nos exemplos. Precisei definir o output? Não, mas quando eu coloco exemplos, ele entende como eu quero que seja retornado. Contêineres são ambientes isolados que empacotam uma aplicação junto com todas as suas dependências, bibliotecas e configurações necessárias para rodar de forma consistente em qualquer ambiente. Cara, uma excelente definição. E aí ele bota aqui, benefícios, portabilidade, leveza e consistência entre ambientes, facilidade de escalabilidade e implantação rápida. Verdade, ele me deu aqui bons benefícios.

**[09:14]** ferramentas populares, Docker, Kubernetes, OpenShift e o Podman. Então aqui ó, ele me retornou aqueles exemplos mais utilizados. Você vê que ele retornou Podman, OpenShift, que também fazem parte de exemplos. Então percebe que quando eu trabalho com o FieldShot ou o OneShot Prompt, eu não necessariamente preciso colocar aqui o formato que eu quero do output. Se eu simplesmente colocar aqui o exemplo, ele já vai retornar para mim. Então, quando que você vai trabalhar aqui com o FieldShot ou o OneShot Prompt? principalmente quando você tem tarefas que exigem um formato específico, muito específico, como, por exemplo, um JSON. Você tem ali um retorno no formato JSON. E JSON pode ter vários formatos diferentes. Então, você colocar ali o exemplo que você quer, os exemplos que você quer de saída, vão dar muito mais precisão, vão fazer com que o LLM não alucine e mande um formato diferente do que você realmente espera. Também é importante você utilizar em domínios especializados, quando você quer ter uma profundidade maior no conteúdo, quando você está trabalhando com uma especificidade de conteúdo ou de tarefa, quando você precisa trabalhar com padrões ou ter uma resposta consistente. Então, claro, você vai utilizar aqui também o OneShot ou o FewShot.

**[10:46]** ou quando você quer ter uma personalização ou uma estrutura muito clara de um conteúdo. Você pode utilizar para criação de conteúdo para redes sociais, criação de documentação. Você pegar um documento, um design doc, e especificar como exemplo como ele deve montar, seguindo o padrão da empresa, é muito mais eficiente do que você simplesmente falar Você vai falar, olha, cria um documento para mim. Você dando a ele esse exemplo, você cria a padronização da empresa e você faz com que ele siga esse padrão. Então, você vai utilizar nesses casos. Mas, não é simplesmente colocar ali um exemplo, colocar ali uma informação e ele se vira.

**[11:34]** Não, é importante também você seguir boas práticas para colocar os exemplos. Então, primeira coisa, uma boa prática, você colocar exemplos que realmente são representativos com o que você quer. um exemplo que está no contexto que você precisa. Além disso, colocar variações desse exemplo. Lembra que eu mostrei ali? Caso neutro, positivo, negativo. Eu dei ali todas as variações do que ele pode retornar. Então, não coloca só exemplos iguais. Coloca exemplos também das variações. A ordem que você coloca também é muito importante. Como você vai ordenar isso no prompt, né? tarefa e o exemplo que você está passando ali para ter o retorno do resultado. A ordem, ela pode parecer que não, mas ela influencia ali no seu prompt. Fabrício, qual a ordem que eu coloco? Tem que testar. Aí, isso aqui não tem uma regra geral. Normalmente, o exemplo, ele é colocado depois do contexto de tudo, contexto das informações.

**[12:45]** mas o ideal é que você realmente teste, por isso você tem aqui o Playground, onde você vai tirar, aqui você vai limpar e você vai testar. Primeiro coloca o exemplo em cima, depois o exemplo embaixo ou no meio, e aí você vai analisar o melhor resultado que você tem. E um outro ponto também importante é você trabalhar com exemplos que não sejam ambíguos, que não sejam iguais demais, não sejam muito parecidos. Coloca ali exemplos que realmente têm as suas variações. Porque aí você está utilizando um exemplo e não está fazendo o bom uso dele. Até porque você tem que pensar o seguinte, E isso é uma das limitações aqui do one-shot ou do few-shot. É que o few-shot e o one-shot, por ele trabalhar com exemplos, ele tem um consumo maior do token de input.

**[13:46]** Está colocando exemplos, você, por padrão, de uma forma natural, você acaba tendo um input maior, porque você está colocando esse volume grande de exemplos. Então, colocar ali vários exemplos iguais só vai fazer você gastar mais dinheiro. Coloca ali as variações para que o LLM entenda exatamente o que você está querendo. E aí um outro ponto importante também é que é o seguinte, assim como no zero shot, quando a gente trabalha com o one shot ou com o field shot, eu não tenho ali uma tarefa que eu preciso de um raciocínio profundo. Eu não tenho uma análise profunda das informações. O objetivo desses prompts não é esse. O objetivo é que você basicamente execute a tarefa ou que você tenha o resultado de saída. Quando eu preciso ter um raciocínio ali no meio, eles não são eficientes. É aí que entram as próximas técnicas que a gente vai ver de Chain of Thoughts, Tree of Thoughts e muito mais. Então, bora lá.

---

← [Zero-Shot Prompt](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a02-zero-shot-prompt.md) · [Chain-of-Thought Prompting](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a04-chain-of-thought-prompting.md) →
