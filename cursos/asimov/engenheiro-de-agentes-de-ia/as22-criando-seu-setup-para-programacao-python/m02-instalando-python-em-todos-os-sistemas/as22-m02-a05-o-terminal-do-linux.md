---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando seu Setup para Programação Python"
modulo: "Instalando Python em todos os sistemas operacionais"
aula: 5
titulo: "O terminal do Linux"
duracao: "04:30"
status: transcrita
conteudo_id: 1021
video_id: "6222f854-fa91-4b42-a100-6e7cd510b2d7"
temas: []
---

# O terminal do Linux

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando seu Setup para Programação Python](../as22-criando-seu-setup-para-programacao-python.md) › [Instalando Python em todos os sistemas operacionais](as22-m02-instalando-python-em-todos-os-sistemas.md)

← [Instalando Python no Mac](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a04-instalando-python-no-mac.md) · [Instalando Python no Linux](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a06-instalando-python-no-linux.md) →

Material: <https://drive.google.com/file/d/150By-AOXCjjxADwz7vYTFq3OQxC7JBNc/view?usp=sharing>

## Transcrição

**[00:00]** Então tá galera, agora a gente vai aprender a usar o terminal de Linux e na próxima aula a gente vai aprender a instalar o Python dentro do Linux. Aqui eu estou utilizando o Ubuntu, então pra quem não conhece Linux tem várias distribuições, vários tipos diferentes de Linux, todos eles compartilham a mesma base, mas pode haver algumas diferenças na interface ou em alguns outros programas que cada um deles usa. Ubuntu é provavelmente a mais famosa de todas as distribuições, por isso que é a que eu escolhi aqui pra esse tutorial. Mas ele vai funcionar basicamente da mesma forma para qualquer uma das distribuições que vocês podem ver por aí. Então pra abrir o terminal eu posso vir aqui assim nos aplicativos e pesquisar aqui novamente o terminal, ou até o que é mais comum de se ver em Linux, tem o atalho que é Ctrl-Alt-T, se vocês apertarem esse atalho vocês vão ver que já vai abrir um terminal aqui assim logo pra vocês.

**[00:49]** E como eu falei antes, o Linux e o Mac compartilham o sistema Unix, então os comandos são exatamente iguais entre os dois sistemas operacionais e vão ser diferentes de Windows. Então mais uma vez a gente tem aqui o comando ls pra listar os arquivos, então aqui no caso está listando algumas pastas, se eu passar as flags tracinho la ele vai então listar também os arquivos ocultos, aqui eles começam com ponto, e vai listar também em forma de lista de fato, indo um embaixo do outro aqui. Se eu usar o cd então eu posso trocar de pasta, posso entrar por exemplo na pasta Downloads, ls, nada dentro dessa pasta, cd ponto ponto, voltei pra pasta anterior, e de novo só pra gente botar isso na cabeça, a raiz do sistema é simplesmente uma barra pra frente, não é o c:// como é em Windows, se eu entrar nessa pasta eu tô na pasta da raiz, ls pra ver os arquivos que tem aqui, existe daí um diretório que se chama home, se eu der um cd aqui no home e der ls eu vou ver que tem a pasta juliano que é a minha pasta do usuário, então se eu der aqui cd juliano eu vou voltar pra mesma pasta inicial que eu tava na hora que eu abro o terminal aqui em cima, então se eu der ls agora eu vou ver aqueles mesmos arquivos novamente, mesmas pastas no caso.

**[01:58]** E da mesma forma como em Mac, se eu usar o comando echo cifrão path, tudo maiúsculo, eu vou ver qual é o valor dessa minha variável de ambiente path, ou seja, todas as pastas do sistema onde o Ubuntu procura pra executar algum comando, se eu der enter aqui vão aparecer elas, separadas por dois pontos sempre, no caso são pastas diferentes de Mac, mas a ideia é basicamente a mesma, aí é questão de como cada um dos sistemas operacionais é organizado, e novamente se eu checar agora o comando ls, which ls pra eu mostrar o caminho onde tá esse comando, vou ver que ele tá lá na pasta barra user barra bin barra ls, então barra user barra bin tá aqui no meio, então ele tá dentro do path por isso que esse comando é encontrado na hora que eu digito ele, se eu digitar qualquer outra coisa aqui ele vai dizer que aquele comando não foi encontrado porque é um comando que não tá no path.

**[02:47]** E agora vamos tentar abrir o Python em Linux, se eu digitar simplesmente Python sem nada, ele diz que não foi encontrado e diz até que tem como instalar, de algumas formas específicas ou ele tá sugerindo correções, e se eu escrever Python 3 vocês vão ver que ele vai encontrar, eu tô até com Python 3.11 aqui instalado que já é relativamente atualizado, mas na verdade tem aquele mesmo problema como a gente viu antes no Mac, por mais que essa seja uma versão mais moderna de Python, não é Python 2, ele ainda é um Python que é regido pelo sistema operacional. O que isso significa? O ideal é nunca tocar muito nas coisas que são do sistema operacional, porque de repente a gente vai atualizar esse Python, a gente vai instalar uma outra biblioteca, a gente vai fazer alguma modificação e algum dos programas, algumas das coisas do meu sistema operacional, que dependiam de algum tipo de código que estava na versão que vem junto com o sistema operacional, pode parar de funcionar.

**[03:36]** O risco é muito alto? Não, tem gente que acaba utilizando essa versão que já vem junto de Ubuntu, já vem junto de várias distribuições de Linux, pra rodar Python e ok, pode funcionar, eu acredito que não tem alguns dos pacotes padrão, por exemplo, porque aqui é uma questão de quais pacotes que são necessários só para o sistema operacional, então de repente algumas coisinhas pode ser que sejam um pouco diferentes, mas tem gente que utiliza esse Python e funciona tranquilamente para rodar os códigos que precisam rodar. Mas como a gente está aqui para aprender da forma correta, o que a gente vai fazer é baixar o Python também lá do python.org e instalar através de lá, de forma que a gente tem a nossa instalação própria para executar Python, para a gente fazer o que quiser, fazer toda a modificação, e a gente deixa a instalação do sistema lá, parada no canto dela, para que esteja usada apenas pelo sistema da forma como foi pensado por quem criou essa versão aqui de Linux.

**[04:25]** Então vamos seguir para a próxima aula e ver como é que a gente vai instalar Python em Linux. Até lá!

---

← [Instalando Python no Mac](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a04-instalando-python-no-mac.md) · [Instalando Python no Linux](../m02-instalando-python-em-todos-os-sistemas/as22-m02-a06-instalando-python-no-linux.md) →
