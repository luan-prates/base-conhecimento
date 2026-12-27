---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Criando primeiro agente de IA"
aula: 5
titulo: "Criando Primeiro Agente"
duracao: "11:37"
status: transcrita
conteudo_id: 18096
video_id: "e3f9c26b-0fe6-43e0-837f-c40588a9174c"
temas: []
---

# Criando Primeiro Agente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Criando primeiro agente de IA](fc10-m02-criando-primeiro-agente-de-ia.md)

← [Introdução e Instalação do Google Adk](../m02-criando-primeiro-agente-de-ia/fc10-m02-a04-introducao-e-instalacao-do-google-adk.md) · [Definição de Instruções e Modelos](../m02-criando-primeiro-agente-de-ia/fc10-m02-a06-definicao-de-instrucoes-e-modelos.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos criar o primeiro agente com o Google ADK. Então, eu vou pegar esse main.py, apagando todo o conteúdo dele, de google.adk, que é onde está a biblioteca, eu vou importar o agent, e aí defino uma variável qualquer, e faço um new nela. No Python não é necessário colocar uma instrução com um new. E a única informação obrigatória é o name. O name não é para colocar o nome formal. Coloque o nome como se você estivesse definindo uma variável do Python. Nós temos algumas regras. Eu não posso definir a variável começando com um número, enfim. Então aqui está o meu agente.

**[00:51]** Eu não preciso definir qual é o modelo, porque ele vai usar o modelo GPT-4 por padrão. E nem colocar um system prompt. Então vai ser uma comunicação genérica que nós vamos fazer. Agora, como que nós executamos esse agente? E aqui que está o ponto crucial para que você já consiga começar com o uso dos agentes. O agente por si só, ele não define como você vai interagir com ele. Vai ser através de um HTTP, vai ser através de um CLI. Nós poderíamos, de forma manual, conectar esse agente com uma API ou com um CLI qualquer.

**[01:39]** Então, uma aplicação agêntica, ela pode ser uma aplicação web, pode ser um CLI, pode ser uma aplicação desktop, e lá dentro tem um agente rodando. Para que a gente não tenha que fazer isso ainda de forma manual, nós podemos usar o executável do ADK. Como eu já estou com o Virtual Env ativo, então eu consigo fazer o ADK run. E é aqui que eu tenho várias opções. Se eu rodar apenas python main.py, não vai acontecer nada com o arquivo. Passamos mensagem, o agente não é executado. Então, o ADK run serve para que a gente possa invocar esse agente.

**[02:24]** Vai acontecer uma série de questões por trás. Ele vai deixar o agente pronto para que aqui no CLI nós já consigamos fazer a interação. Ele não carrega o arquivo. Ele sempre olha para a pasta para tentar carregar o arquivo e tentar encontrar o agente que está definido. Então, como eu defini esse main.py, eu vou colocar apenas ponto para ele carregar dessa forma. E aí ele mostra o nome de InvergeAgentNameDevAgentsAI. É estranho esse nome, falando que o nome do agente precisa ser o identificador válido do Python. Ter letras, dígitos e underscore only.

**[03:10]** O que ele está querendo dizer aqui é que a pasta do meu projeto não tem um nome que seja válido para o módulo Python. O módulo Python é justamente uma pasta, podemos definir assim o XPTO, e aí dentro dela nós podemos ter N arquivos Python. Então, dessa forma, eu posso chegar no outro arquivo e falar de... xpto.etc, eu vou importar qualquer coisa que esteja lá dentro. Então, esse xpto é o módulo Python, uma vez que eu tenho esse arquivo, mas tem uma convenção de colocar um __init__.py.

**[03:59]** Isso aqui, na verdade, com as versões que foram evoluindo, isso aqui não é mais obrigatório, mas acaba sendo uma formalidade, uma convenção. Esse módulo Python, que pode ser importado em qualquer lugar, tem uma regra que nomes não podem começar com um número. Eu não posso colocar um traço, não é válido isso aqui. Se eu tenho palavras, elas têm que ser ligadas via underscore. Então, nesse caso, até poderia ter o agente na raiz, mas não vale a pena. O que normalmente nós fazemos é criar uma pasta para esse agente. Então, vou colocar aqui meu agente. Vou tirar essa parte aqui do main.

**[04:46]** Na verdade, até o main pode cair fora daqui. Então, vamos definir um main.py. Vou deixar esse init.py. Então, novamente, google.adk, import agent, meu agente, meu agente novamente. Pronto. Então, será que se eu passar agora meu agente, ele vai apontar para a pasta, ele vai conseguir carregar o agente? Também não.

**[05:36]** Ele mostra que quando ele tem uma pasta, ele precisa ou de ter um agent.py, ele coloca um or, ou o root_agent.yml, que é uma outra forma de fazer a definição desse agente. Então esse arquivo tem que ser agent.py. Então quando nós olhamos para essa estrutura aqui, é a estrutura básica do ADK. Eu crio uma pasta, coloco o init.py por convenção e crio o agent.py. Tem outras formas também de criar agentes, nós vamos ver depois, agentes mais complexos, mas a base é essa.

**[06:24]** Então, com isso aqui agora, vamos rodar novamente, mas mesmo assim, ele ainda não consegue encontrar o meu agente. Por quê? Quando ele vai carregar esse arquivo, ele vai tentar ver se tem duas variáveis que ele pode... Imagina que o ADK run, na verdade, vai tentar importar esse... É como se ele estivesse fazendo assim, ó. From meu agente import alguma coisa. Então, esse alguma coisa, ele vai tentar encontrar se eu tenho uma variável chamada de root_agent ou se...

**[07:12]** eu também fiz a definição desse agente através de um app. Então, se eu mudar somente isso aqui para root_agent, ele vai fazer o import, veja só. Então, agora eu tenho um CLI já carregado para fazer a interação. Vamos só fazer um olá, e ele vai mostrar uma resposta, que é o meu agente que respondeu. Essas informações que estão aqui em cima, são alguns avisos, não teve nenhum problema. Então eu tenho o log desse agente que está na pasta temporária, posso acessar exatamente com esse comando, e ele dá um aviso que como nós estamos utilizando o CLI, a forma como ele está usando as credenciais em memória, e outro aviso também sobre a questão de credenciais, não tem nenhum problema. Nós podemos até rodar...

**[08:19]** aqui com uma variável de ambiente, tirando esses warnings. Na verdade, eu até não me incomodo com eles. Então, aqui eu posso continuar fazendo qualquer coisa que eu queira. Me fale sobre a linguagem Python. Para que a gente veja que ele consegue responder quaisquer coisas. Não temos nenhuma persona em volta dele. Então, olha só. Aqui está o resumo da linguagem Python, sintaxe simples. Então eu posso fazer um CTRL-C duas vezes para sair desse agente. Então isso aqui é uma boa prática da definição de agente. Isso aqui costuma gerar um pouco de confusão a princípio.

**[09:14]** Então o que o ADK faz é criar convenções. para que você possa carregar o agente através das próprias ferramentas do ADK. Isso aqui de fato não é obrigatório, não é uma lei que você tem que seguir. Você pode fazer uma definição totalmente distinta disso e carregar o seu agente de forma manual ali na sua aplicação web ou num CLI. Mas o ponto é que o próprio ADK... tem o ADK run e depois o web que nós vamos ver, para que você possa testar, fazer os debugs. Então, trabalhar nas convenções faz com que você esteja integrado com o CLI, até mesmo na hora de fazer o deploy, enfim. Então, a recomendação é que você sempre siga essas recomendações.

**[10:03]** Em relação ao nome do agente... Não é obrigatório, mas é uma recomendação, isso vai ajudar na hora que você fizer aqui as execuções com o ADK, fizer debugs e etc., que este nome seja igual ao nome da pasta. Então, se aqui está meu agente, é recomendado que o nome da pasta também seja meu agente, porque ambos os nomes têm que trabalhar na forma de identificação do Python, ou seja, utilizando a underscore ou começando com o número. Então, assim, você trabalha nas convenções. Isso é interessante porque toda vez que você pegar um projeto ADK, você sabe que ele vai já estar nesses padrões. Você vai ter a pasta, vai ter o agent.py, aí poderíamos até, se a gente quisesse pegar esse root agent e já colocar aqui, porque quando ele vai fazer o carregamento...

**[11:05]** Se ele ver que tem o init.py com alguma coisa, ele já tenta pegar o que está sendo exportado. É como se a gente tivesse aqui um index.ts ou um JavaScript. Você pode já habilitar o que você quer que seja exportado diretamente. Eu coloquei este documento consolidando todas essas informações que nós vimos aqui nessa aula para sempre lembrar sobre essas boas práticas.

---

← [Introdução e Instalação do Google Adk](../m02-criando-primeiro-agente-de-ia/fc10-m02-a04-introducao-e-instalacao-do-google-adk.md) · [Definição de Instruções e Modelos](../m02-criando-primeiro-agente-de-ia/fc10-m02-a06-definicao-de-instrucoes-e-modelos.md) →
