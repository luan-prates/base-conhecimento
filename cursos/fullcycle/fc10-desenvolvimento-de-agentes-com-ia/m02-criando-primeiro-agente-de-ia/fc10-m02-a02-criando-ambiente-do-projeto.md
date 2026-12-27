---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Criando primeiro agente de IA"
aula: 2
titulo: "Criando Ambiente do Projeto"
duracao: "09:11"
status: transcrita
conteudo_id: 18093
video_id: "742de0ac-48c9-4cc1-95db-f2517082207c"
temas: []
---

# Criando Ambiente do Projeto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Criando primeiro agente de IA](fc10-m02-criando-primeiro-agente-de-ia.md)

← [O Que É Um Agente de IA](../m02-criando-primeiro-agente-de-ia/fc10-m02-a01-o-que-e-um-agente-de-ia.md) · [Configuração da Conta no Google API Studio](../m02-criando-primeiro-agente-de-ia/fc10-m02-a03-configuracao-da-conta-no-google-api-studio.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos preparar o ambiente do projeto para que nós possamos criar os nossos exemplos práticos. Já estou com o VS Code em aberto, não tenho nada no projeto, nós vamos criar tudo do zero. Eu vou começar pelas extensões. Digite Python e instale essas extensões que estão ativas, porque tem algumas que não estão ativas. A principal é essa, todas na verdade são mantidas pela Microsoft. Então essa é a Python. Faz com que a IDE consiga entender o Python. Mas com todas essas extensões instaladas, dá para fazer debugger com Python, alinhamento de código, que é esse AutoPep8, PyLint e PyLance vai nos ajudar a identificar erros no momento que nós estamos digitando, porque o Python é uma linguagem igual ao Java, que você não pode...

**[00:55]** cometer erros ou tentar acessar alguma propriedade que não existe. Com Python você só vai descobrir isso no momento que você fizer a execução do código. Então, com tudo isso aqui, nós já temos um bom suporte e principalmente não é só para desenvolver com Python, mas para o nosso aprendizado, que nós estamos focados aqui em aprender a desenvolver esses agentes. Nós vamos utilizar o gerenciador de pacotes chamado uvicorn. A comunidade Python é um pouquinho diferente das outras comunidades, porque enquanto em outras linguagens você tem um gerenciador de pacotes, dois ou três no máximo, com Python você tem mais de dez, só aqui nós temos vários. Mas esse uvicorn tem o diferencial de ser construído em Rust e muito focado em performance, então é muito legal para que nós possamos utilizar.

**[01:45]** Faça a instalação dele aqui com o comando de curl. Como você vai estar no Windows com o WSL, na verdade, esse comando aqui vai ser igual para todo mundo. Então, vamos voltar aqui para a IDE. Eu vou rodar o uvicorn init. Eu poderia passar o nome de uma pasta, mas como eu já tenho um projeto, só coloco o ponto. Então, ele já vai criar tudo o que é necessário para que a gente já possa trabalhar com Python. Esse Python version, que é o enfoque de qual é a versão... do Python que nós vamos utilizar. Na verdade, ele até colocou errado isso aqui que eu estou utilizando a 3.12, então vou colocar exatamente essa versão. Crie um main.py com um hello world muito simples e o pyproject.toml que equivale a qualquer arquivo de gerenciador de pacotes que você tem no seu projeto.

**[02:44]** O toml é meio que um irmãozinho do YAML, é uma forma de estruturar dados como JSON, como YAML, enfim. Então, é só isso que nós temos no nosso projeto. Então, nós podemos fazer aqui um uvicorn run apontando por main.py. Então, ele vai mostrar o Hello World. Veja que ele está pegando o Python, que eu tenho o instalado, o 3.12. Nós não queremos apontar para esse Python global, por isso que... Nós queremos o virtualenv. Então, quando você faz essa primeira execução, ele já cria esse virtualenv aqui.

**[03:31]** Então, eu tenho o binário do Python que aponta para o meu global, mas ele faz o gerenciamento local de todas as minhas bibliotecas. Tudo que eu instalo vai aqui para essa pasta lib ou essa lib64. Então, não fica no meu Python global. Então, quando eu tenho esse virtualenv, se eu continuar rodando... Com o venv, ele vai acabar apontando para o meu Python local. Mas se eu fizer dessa forma aqui, python main.py, ele não pega esse Python local. Então, quando você rodar as coisas com o venv, você já tem a praticidade de usar o virtualenv. Mas, quando você quer rodar vários comandos, utilizar o Python, nós temos que rodar o comando source, apontando para o venv, E aqui dentro, veja que nós temos vários scripts activate para ativar esse ambiente como principal no terminal que você está.

**[04:37]** Então, colocando o bin, como o meu terminal é o Fish, não é um bash padrão ou um zsh, eu tenho que colocar ele para ser compatível. Então, agora eu tenho esse ambiente sendo demonstrado aqui. Se eu fizer qualquer coisa agora com o Python, eu não vou ter nenhuma diferença, mas o Python utilizado é exatamente esse. Então, lembre-se desse detalhe. Precisamos fazer também uma configuração do VS Code para que ele entenda melhor o Python, porque se a gente não apontar que estamos utilizando o virtualenv, ele vai acabar apontando para o Python global e não vai entender as bibliotecas que estão instaladas localmente.

**[05:23]** Então... Esse arquivo aqui pode definir qualquer coisa local do seu projeto. A primeira configuração é onde está o Python. Justamente apontando para o workspace, que é o diretório raiz, para o venv/bin/python. Então, qualquer coisa que vá acontecendo, ele sabe que está... Uma vez que a gente aponta para cá, já está tudo amarrado. Então, ele consegue entender a pasta lib, lib... 64, enfim, ele vai conseguir dar suporte a tudo que a gente precisa. O Python terminal activate environment igual a true serve para que a gente já tenha o virtualenv ativo por padrão. Então, toda vez que eu abro o terminal, esperando um pouquinho, ele vai rodar o comando source, aí ele coloca o caminho completo, aí ele já identificou que eu estou utilizando o Fish.

**[06:21]** Então, isso já serve de praticidade, porque agora, quando eu rodar Python, eu não preciso ficar rodando mais o source. Isso aqui faz com que a gente tenha um efeito colateral, por exemplo, no Cloud Code, se você estiver utilizando ele ou qualquer outro CLI, quando eu abrir o Cloud Code, ele vai executar o source, mas aí você pode fazer um Ctrl+C, no caso, para o CLI de compilação também e outros. É só fazer essa limpeza, mas sempre que ele ver um terminal integrado, que é a configuração descrita, ele vai tentar jogar e habilitar isso. Essa configuração do Terminal Integrated em VS Code, ela pode ser habilitada para qualquer outro sistema operacional, dependendo do que você estiver utilizando, mas ela é relevante porque às vezes nós podemos fazer um CD numa pasta, e aí eu faço um Python alguma coisa, por exemplo, xptl .py.

**[07:20]** E aí nesse arquivo nós temos lá um monte de importes, relativos para outros lugares do projeto, e aí ele pode se confundir, porque ele considera a pasta atual como se fosse a pasta raiz do projeto. Então, estou falando para ele que sempre que abrir um terminal, passe o Python path como diretório do projeto. Então, não interessando a pasta que eu estou aqui em aberto, ele sempre vai carregar as coisas olhando a pasta raiz. Aí daqui para baixo são configurações para que ele melhore o autocomplete. Essa aqui de análises extra paths para que ele considere todo o projeto, para que ele analise e indexe tudo.

**[08:07]** Queremos habilitar o autocompletions e o type checking porque senão nós vamos digitando coisas e ele não faz nenhuma verificação de tipos porque o Python... Se você tiver uma variável inteira e você acessa alguma coisa de string, você só vai descobrir quando você rodar as coisas. Então, ativando pelo menos o básico, nós já vamos ter alguns avisos, mas tem modos mais fortes. Nós podemos trabalhar aqui no modo mais forte, que é o strict. Então, dessa forma aqui, agora eu já consigo... E quando aparecer essas linhas é o call palette que eu estou habilitado no meu terminal.

**[08:54]** Mas eu já consigo então pegar uma string qualquer, ter o autocomplete de tudo, tudo indexado. Então agora nós podemos instalar quaisquer bibliotecas e ir criando o nosso projeto.

---

← [O Que É Um Agente de IA](../m02-criando-primeiro-agente-de-ia/fc10-m02-a01-o-que-e-um-agente-de-ia.md) · [Configuração da Conta no Google API Studio](../m02-criando-primeiro-agente-de-ia/fc10-m02-a03-configuracao-da-conta-no-google-api-studio.md) →
