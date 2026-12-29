---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Ambiente de Execução do Workflow"
aula: 3
titulo: "Variáveis de Ambiente"
duracao: "13:37"
status: transcrita
conteudo_id: 902
video_id: "bf6a381f-b109-4a69-a509-4faf82a629db"
temas: []
---

# Variáveis de Ambiente

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Ambiente de Execução do Workflow](dp07-m06-ambiente-de-execucao-do-workflow.md)

← [Runners](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a02-runners.md) · [Contextos](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a04-contextos.md) →

## Conteúdo

Documentação das variáveis existentes:
 https://docs.github.com/en/actions/learn-github-actions/variables#default-environment-variables

## Transcrição

**[00:00]** Então, agora, vamos entender um pouquinho mais sobre reaproveitamento do nosso workflow. Tudo que a gente fez aqui até agora, nós fizemos inserindo valores fixos. Beleza, a gente colocou ali uma secret, a gente pegou ali o git run number, mas tudo que a gente parametrizou aqui, a gente trabalhou de forma fixa. A gente colocou os dados ali direto no nosso código e a gente sabe que a melhor forma de trabalhar com o reaproveitamento do nosso workflow, para a gente trabalhar ali gerenciando o nosso workflow e parametrizando ele, é utilizando variáveis e a gente tem diversas formas de fazer isso no GitHub Actions. Então agora vamos entender um pouquinho mais sobre variáveis, onde a gente consegue definir aqui o uso do workflow. Para trabalhar com variáveis nos nossos workflows, eu posso declarar ele de três níveis diferentes. Eu posso declarar uma variável de ambiente em três escopos diferentes aqui do meu workflow.

**[01:07]** Eu posso definir a nível de workflow, onde aquela variável vai funcionar em todo o meu workflow. Eu posso definir também a nível de job, onde eu consigo visualizar essa variável em todo o meu job, ou a nível de action. Então, vamos fazer isso aqui agora eu vou criar aqui um novo repositório e aí eu vou chamar ele aqui de variáveis botar aqui aula é variáveis certo vou botar aqui como público já vou adicionar aqui o readme e vou criar aqui o nosso repositório para a gente ver como trabalhar com esse cara é eu vou criar aqui a minha action certo aqui do zero e mesma estrutura vou botar aqui o name definindo aqui como usar variáveis de ambiente certo vou botar aqui o on como push eu vou botar aqui até o workflow dispatch tá botar aqui o workflow dispatch é mais fácil a gente executa manualmente e aqui eu vou declarar os E aí eu posso fazer aqui a execução do comando.

**[02:26]** Deixa eu botar aqui o meu nome do job. Faz certo que dá certo. Vou botar aqui o nome de env. Vou botar aqui o runs on como Ubuntu latest. Certo? Vou botar aqui o env beleza e agora que que eu vou fazer aqui primeiro eu vou fazer aqui o seguinte eu vou declarar os meus steps ou melhor o meu eu vou botar aqui o run deixa eu botar aqui run, beleza e aí eu vou botar aqui um echo se eu quiser botar aqui a execução de algo eu posso botar aqui valor xpto certo?

**[03:21]** dessa forma aqui beleza? mas eu não quero trabalhar assim com um valor fixo, onde eu executo aqui simplesmente ele imprime, dessa forma aqui se eu vir aqui, dar um commit e executar esse cara, ele simplesmente vai executar aqui e vai imprimir um valor só que essa forma, eu estou trabalhando de forma fixa. Eu estou pegando ali o valor e ele vai colocar exatamente o que eu botei em hardcode lá no echo. Se eu botar aqui, ele vai executar. E aí, beleza. Executou, run, aqui, valor XPTO, e aí ele apareceu. Bom, eu quero parametrizar esse cara.

**[04:08]** É aí que entra a variável de ambiente, o environment variable, onde eu vou vir aqui, editar esse cara, vou editar aqui o meu código, vou editar aqui a minha pipeline, o meu workflow, e eu vou criar os três níveis de escopo da minha variável de ambiente, para você ver aqui as três formas que eu posso trabalhar. Eu vou colocar aqui, por exemplo, um env, certo? A nível de workflow. a nível de workflow. Aqui eu estou declarando a minha variável de ambiente onde todos os meus jobs, todas as minhas actions vão enxergar aqui essa variável.

**[04:55]** E aí eu vou botar aqui env workflow. Certo? E aí eu boto aqui. Valor workflow. Opa! e aí eu boto aqui ó é valor workflow opa valor workflow beleza coloco aqui dessa forma eu tô declarando aqui no escopo de workflow eu posso ver aqui também eu botei aqui env né vou botar aqui é teste env no meu job para ficar melhor porque senão vai ficar dois envs aqui fica esquisito eu posso declarar aqui também ó o meu env como env job e aí ele vai estar no escopo do meu job b E aí eu boto aqui valor job, vou até botar aqui o nome do job, tá? Consigo colocar aqui ó, valor job teste env, certo? E aí aqui eu também posso ter um env a nível de action.

**[06:06]** Onde eu coloco aqui env job. Certo? E aí eu coloco aqui no caso action. E aqui no caso eu vou botar action. Beleza? E aí eu vou botar até o nome aqui action também e aí agora para eu trabalhar aqui pegando esses valores da minha variável de ambiente eu vou ter aqui na minha execução o echo pegando aqui, utilizando o dólar igualzinho eu faço num terminal linux da mesma forma como se eu tivesse declarando a variável de ambiente no meu ambiente linux tradicional e aí eu vou até fazer o seguinte eu vou mostrar aqui pra gente ver aqui a nível do escopo, eu vou criar aqui uma segunda action vou criar aqui uma segunda action botar aqui execução 2, vou tirar essa env aqui, ou melhor vou até fazer o seguinte, vou botar aqui execução, vou botar aqui segunda execução beleza, e eu vou fazer até o seguinte aqui aqui vamos aumentar aqui mais a complexidade eu vou pegar aqui e vou criar um outro job para gente ver aqui como é que vai mudar também em relação ao job teste env vou botar aqui dois tá gente não façam isso aqui em casa Mas Segundo teste env E aqui

**[07:47]** Eu vou botar um só, tá? Dessa forma aqui Beleza? Eu vou botar aqui Só, eu vou tirar o da action Beleza? Fazer aqui E aí eu vou salvar E vamos ver o que vai acontecer Salvo aqui, venho aqui em action, executo. E aí a gente vai ver como é que ele trabalha com os escopos da minha variável de ambiente. Cadê aqui? Action, beleza. Como usar. Aí aqui, ó, ele vai executar paralelamente, não tem problema. Aqui eu não preciso botar o needs, beleza? E aqui, na execução, a gente consegue ver. Execução. Ele vai executar aqui e vai exibir.

**[08:33]** Valor do workflow, valor do job, teste env, e o valor da execução aqui, execução. Se eu vir aqui no segundo, ele vai executar da mesma forma o workflow. O valor do job também, mas o da action ali foi diferente. Por quê? Porque eu mudei ali o escopo. Ou melhor, ele estava trabalhando aqui no escopo da minha action. Eu mudei ali o valor no escopo da action. E se eu vir aqui na execução aqui do meu segundo job, ele também vai ser diferente. Por quê? Porque eu estou trabalhando aqui com o meu segundo teste. Ah, Fabrício, mas eu simplesmente sobrescrevi, porque você colocou ali o mesmo valor. Se eu pegar aqui e mudar aqui no meu código, deixa eu botar aqui no editor agora.

**[09:29]** meu código eu vou botar aqui no editor agora se eu mudar aqui no meu código né aqui o meu projeto deixa eu pegar aqui ó se eu pegar aqui e alterar o meu elemento chave aqui no meu segundo o env job eu vou colocar aqui dois tá eu vou colocar aqui dois e aí eu vou fazer o seguinte eu vou executar tanto o envjob o dois tá o um e o dois e aqui eu vou fazer a mesma coisa eu vou mudar aqui vou botar action é dois tá e a gente vai executar aqui a mesma coisa vou botar aqui a action 2, vou botar aqui a action 1 e a action 2 você vai ver que ele vai fazer aqui o print sem pegar os dois valores vou botar aqui variáveis variáveis e eu vou fazer aqui um commit e aí agora eu vou abrir aqui o repositório e a gente vai ver essa alteração se eu executar ele aqui cadê aqui se eu executar ele aqui eu consigo ver que os valores vão estar diferentes em cada um.

**[10:45]** Por quê? Por conta do escopo de armazenamento dessas minhas variáveis. Vem aqui, ó. Envy. Tá aqui, ó. Beleza. Pegou aqui de boa. No 2, você vê aqui, ó, que já foi diferente. Olha lá, ó. Ele não pegou aqui o valor da Action. Aqui, olha. A Envy Action, ele não mostrou. Cadê? Aqui, olha. Ele não mostra. Por quê? Porque ele não tem esse valor. Eu não tenho o da Action aqui. Eu só tenho o do Job. Eu não tenho aqui o da Action 2. Ele não vai mostrar aqui para mim. Aqui. Ele não mostra aqui para mim. Aqui. Ele não mostra aqui para mim. Só mostra aqui os que ele tem. E aí mesma coisa aqui no job.

**[11:32]** No segundo job. Então é importante na hora de você especificar as suas variáveis de ambiente. Na hora de você colocar os seus elementos chave valor que você vai utilizar aqui na declaração de env, qual o escopo que você quer. Se você quer aproveitar o valor em todo o seu workflow, você vai colocar aqui, no escopo do workflow. Se você quer aproveitar só no job, você vai botar no job. Se você quer usar só numa action, você vai usar uma action e por aí vai você pode estar até pensando assim por favor isso aqui eu não vou utilizar muito e tal calma a gente vai ver como combinar variável de ambiente com input com informações que vão ser passadas ali por que for e isso vai ajudar bastante fora o seguinte na documentação do do GitHub, que vai estar aí embaixo também, eu tenho diversas variáveis de ambiente que eu já tenho por padrão no próprio GitHub.

**[12:34]** Eu tenho aqui uma lista e aí é importante você verificar essa lista para você ver o que você tem disponível para você, certo? ver o que você tem disponível para você, certo? O que tem aqui que você precisa e utilizar para sem ter que recriar a roda e ir criando uma nova variável que você já tem aqui disponível, beleza? Então, consulta a documentação, o link vai estar aí embaixo também na plataforma para você verificar e olhar com carinho, beleza? E também é importante o seguinte, quando você for criar suas variáveis de ambiente, não colocar aqui o prefixo GitHub, porque ele já é utilizado pelo próprio GitHub. Eu gosto de seguir o padrão aqui de nomenclatura de variável de ambiente, sempre em caixa alta e utilizando aqui o underscore para separar aqui o nome, quando tem ali uma composição de várias palavras. Eu gosto de fazer dessa forma. Então eu recomendo que você siga essa prática também.

---

← [Runners](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a02-runners.md) · [Contextos](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a04-contextos.md) →
