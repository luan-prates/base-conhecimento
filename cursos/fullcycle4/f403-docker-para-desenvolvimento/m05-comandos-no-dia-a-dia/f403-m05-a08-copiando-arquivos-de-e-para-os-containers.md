---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Comandos no dia a dia"
aula: 8
titulo: "Copiando arquivos de e para os containers"
duracao: "06:15"
status: transcrita
conteudo_id: 14709
video_id: "2891a42a-93d5-4352-a3b5-6c9757aa0cbb"
temas: []
---

# Copiando arquivos de e para os containers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Comandos no dia a dia](f403-m05-comandos-no-dia-a-dia.md)

← [Variáveis de ambientes pre-definidas do Docker Compose](../m05-comandos-no-dia-a-dia/f403-m05-a07-variaveis-de-ambientes-pre-definidas-do-docker.md) · [Introdução ao Dev Container](../m06-vscode-e-devcontainer/f403-m06-a01-introducao-ao-dev-container.md) →

## Transcrição revisada pela plataforma

Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Agora nós vamos aprender a copiar coisas do container e para o container. Eu não estou falando através de volumes.

Muitas vezes o container está rodando, você precisa fazer uma cópia para ele em um diretório específico ou copiar de um diretório específico para fazer qualquer coisa, não importa. Essa atividade é muito comum para desenvolvimento. Então, nós vamos ver isso aqui na prática nessa aula.

A gente pode pegar aqui qualquer container, criar qualquer contexto. Vamos supor que a gente quisesse copiar essa pastinha aqui do próprio Nginx, né, que tem os arquivos de configuração lá. Tem uma forma fácil de fazer essas cópias. Inclusive, deixa eu rodar aqui primeiro o arquivo. Eu não estou usando variável de ambiente, vou voltar a rodar aqui apontando para o arquivo. Então, vamos rodar todo mundo aqui.

E agora eu tenho aqui os meus containers rodando. E vamos pegar aqui o index. Deixa eu voltar um pouquinho o zoom, que eu não estou conseguindo ver quais são os containers aqui. Esse aqui é o web1, que ficou um pouquinho menor. E fica difícil de ver. Agora vai ficar melhor. Ah, não coloquei o profile. Tem que colocar o profile aqui. Menos, menos. Profiles. Nginx. Profile, na verdade.

Então, pronto. Agora vai ter aqui o Nginx. Eu posso chegar aqui. Isso aqui é muito legal, muito útil. Eu consigo ver a estrutura de arquivos do container e, se eu quiser salvar uma pasta inteira como um arquivo, eu posso. Vamos supor que eu cheguei aqui na etc. E tem lá a pastinha. Deixa eu dar mais dois zooms para ficar fácil de vocês verem. Tem aqui o nginx, tem aqueles arquivos de configuração, outras coisas. Eu quero salvar a pasta.

E você vai escolher onde você vai colocar. E tem como você copiar arquivos para cá também, inclusive até editar arquivos diretamente. Vamos supor, você clica duas vezes aqui. Na verdade, é Edit File. Está lá o arquivo. Deixa eu reduzir o zoom. Está aqui o arquivo. Eu posso salvar ele. Claro que não faria nenhuma mudança para o Nginx, porque ele estaria rodando, mas eu consigo fazer essas chamadas aqui.

Mas eu consigo fazer isso com comandos também. É por isso que eu não quero exatamente que o curso seja específico para Docker Compose. E aqui, no caso, o meu Nginx, ele fica caindo. Vamos ver se a gente consegue pelo menos dar uma logada nele aqui. Nginx sh. A gente está conseguindo logar, está tudo bem.

Então, eu consigo fazer aqui via docker cp. Isso aqui é o comando mais antigo que se tem para poder fazer a cópia. E aqui é até algo que eu usei em um evento da Imersão Full Cycle. Isso aqui é copiando, pegando o ID do container, e aí eu estou copiando essa pasta para uma pasta local. Isso aqui é copiando do container para a minha máquina.

Como eu posso fazer também docker container cp. Depois eles acabaram acrescentando esse comandinho aqui, mas, no final das contas, tudo é a mesma coisa. Então, a sintaxe é justamente essa. Se você quiser copiar do container para a sua máquina, você coloca qual é o identificador do container, a pasta e o destino. Pode ser um arquivo também.

Se caso você quiser copiar algo da sua máquina para o container, aí é o contrário. Você só inverte os parâmetros. Você coloca qual é o caminho, o ID do container, dois pontos, o destino.

Então, vamos supor aqui que eu queira copiar. Vou fazer um teste aqui. O docker compose cp. E aqui fica mais fácil, porque eu não preciso colocar o identificador, saber ali o ID dele. Eu posso pegar, por exemplo, o nginx, e eu vou colocar dois pontos, barra etc, barra nginx. E eu quero copiar aqui para barra nginx, por exemplo. Só que eu tenho que colocar o -f. É sempre aquela história. Por isso, colocar as variáveis é melhor.

Pronto. Eu copio a pasta nginx inteira. Vou escolher ela aqui. Como eu posso inverter o comando? Então, eu quero copiar. Agora eu quero copiar, sei lá, o package.json para o Nginx em /tmp. E ele vai copiar.

A gente pode... eu vou usar o próprio desktop aqui. Então, deixa eu sair dessa parte da edição. Tem a pastinha tmp aqui embaixo. Está lá o package.json. Vamos editar o arquivo. Está aí.

Então, isso aqui é muito útil, inclusive naquela situação que eu falei lá, por exemplo, do Docker Compose Watch. Porque imagina um cenário em que você está rodando a aplicação pela primeira vez. Você não quer instalar o PHP ali ou o Java na sua máquina a princípio. Às vezes nem precisa. A sua IDE consegue lidar, só apontando para as bibliotecas. Esse é um cenário possível.

Você pode fazer o seu cp copiando, porque, na hora que rodou o container, vai estar o node_modules lá dentro do container. Você copia ele aqui para o diretório raiz da sua pasta, e a sua IDE já vai conseguir fazer a indexação, ou qualquer coisa assim.

Nós temos vários cenários úteis para esse comando copy, mas não é um comando que você vai ficar fazendo eventualmente. Mas também você precisa saber que ele existe. 

Então, vamos seguir nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, 10, beleza? Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Agora nós vamos aprender a copiar coisas do container e para o container. Eu não estou falando através de volumes. Muitas vezes o container está rodando, você precisa fazer uma cópia para ele num diretório específico ou copiar de um diretório específico para fazer qualquer coisa, não importa. Essa atividade é muito comum para desenvolvimento. Então nós vamos ver isso aqui na prática nessa aula. A gente pode pegar aqui qualquer container, criar qualquer contexto, né? Vamos supor que a gente quisesse copiar essa pastinha aqui do próprio Nginx, né? Que tem os arquivos de configuração lá. Tem uma forma fácil de fazer essas cópias, inclusive deixa eu rodar aqui primeiro o arquivo, eu não estou usando variável de ambiente, vou voltar a rodar aqui com...

**[00:53]** apontando para o arquivo, então vamos rodar todo mundo aqui. E agora eu tenho aqui os meus containers rodando aí vamos pegar aqui o index deixa eu voltar um pouquinho menos de zoom que eu não estou conseguindo ver quais são os containers aqui esse aqui é o web1 que ficou um pouquinho menor aí fica difícil de ver que vai ficar melhor ah, não coloquei o profile, né tem que colocar o profile aqui. Menos, menos. Profiles. Nginx. Profile, na verdade. Então, pronto. Agora vai ter aqui o Nginx, né?

**[01:39]** Então, eu posso chegar aqui. Isso aqui é muito legal, muito útil. Eu consigo ver a estrutura de arquivos do container e se eu quiser salvar uma pasta inteira como um arquivo, eu posso então, vamos supor, eu cheguei aqui na etc, aí tem lá a pastinha deixa eu dar mais dois zooms aí pra ficar fácil de vocês verem tem aqui o Nginx, tem aqueles arquivos de configuração, outras coisas eu quero salvar a pasta. Aí você vai escolher aonde você vai colocar. E tem como você copiar arquivos para cá também. Inclusive até editar arquivos diretamente. Vamos supor, você clica duas vezes aqui. Na verdade é Edit File. Está lá o arquivo. Deixa eu reduzir o zoom. Está aqui o arquivo. Eu posso salvar ele, claro que não faria nenhuma mudança pro Nginx porque ele estaria rodando mas eu consigo fazer essas chamadas aqui, mas eu consigo fazer isso com comandos também é por isso que eu não quero exatamente que o curso seja específico pra Docker Compose, e aqui no caso o meu Nginx, ele fica caindo, né vamos ver se a gente consegue pelo menos dar uma logada nele aqui.

**[02:50]** Nginx sh. A gente está conseguindo logar, está tudo bem. Então eu consigo fazer aqui via docker cp. Isso aqui é o comando mais antigo que se tem para poder fazer a cópia, e aqui é até algo que eu usei em um evento da imersão full cycle, isso aqui é copiando, pegando o ID do container, e aí eu estou copiando essa pasta para uma pasta local, isso aqui é copiando do container para minha máquina, como eu posso fazer também, docker container cp. Depois eles acabaram acrescentando esse comandinho aqui, mas no final das contas tudo é a mesma coisa. Então, a sintaxe é justamente essa.

**[03:39]** Se você quer copiar do container para a sua máquina, você coloca qual é o identificador do container, a pasta e o destino. Pode ser um arquivo também. Se caso você quer copiar algo da sua máquina para o container, aí é o contrário, você só inverte os parâmetros. Você coloca qual é o caminho, o id do container, dois pontos, o destino. Então vamos supor aqui que eu queira copiar, vou fazer um teste aqui, o docker compose cp, aí aqui fica mais fácil porque eu não preciso colocar o identificador, saber ali o id dele, eu posso pegar, por exemplo, o nginx e aí eu vou colocar dois pontos, barra etc, barra nginx, e aí eu quero copiar aqui pra barra nginx e aí eu quero copiar aqui pra barra nginx, por exemplo.

**[04:28]** Só que eu tenho que colocar o menos f, né? É aquela sempre a história. Por isso que colocar as variáveis é melhor. Pronto. Então eu copio a pasta nginx inteira. Vou escolher ela aqui. Como eu posso inverter o comando? Então, eu quero copiar. Agora eu quero copiar, sei lá, o package.json para o Nginx em barra temp. Aí ele vai copiar. A gente pode... Eu vou usar o próprio desktop aqui. Então deixa eu sair dessa parte da edição, tem a pastinha temp aqui embaixo. Tá lá o package.json, né?

**[05:15]** Vamos editar o arquivo. Tá aí. Então isso aqui é muito útil, inclusive naquela situação que eu falei lá, por exemplo, do Docker Compose Watch. Porque imagina num cenário que você está rodando a aplicação pela primeira vez, você não quer instalar o PHP ali ou o Java na sua máquina a princípio, às vezes nem precisa, a sua ideia consegue lidar, aí só apontando para as bibliotecas, esse é um cenário possível. Você pode fazer o seu cp copiando, porque na hora que rodou o container, vai estar a node mods lá dentro do container, você copia ela aqui pro diretório raiz da sua pasta e vendo, ou qualquer coisa assim e a sua ideia já vai conseguir fazer uma indexação, então nós temos vários cenários úteis pra esse comando copy, mas não é um comando que você vai ficar fazendo eventualmente, mas também você precisa saber que ele existe.

**[06:10]** Show de bola, pessoal. Então, vamos seguir nossa saga. É isso aí e até a próxima.

---

← [Variáveis de ambientes pre-definidas do Docker Compose](../m05-comandos-no-dia-a-dia/f403-m05-a07-variaveis-de-ambientes-pre-definidas-do-docker.md) · [Introdução ao Dev Container](../m06-vscode-e-devcontainer/f403-m06-a01-introducao-ao-dev-container.md) →
