---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker e NodeJS"
aula: 1
titulo: "A vantagem de criar seu ambiente dev em containers"
duracao: "08:06"
status: transcrita
conteudo_id: 694
video_id: "c0b6a17c-d1d8-4456-82b4-94f8d1cfc4eb"
temas: []
---

# A vantagem de criar seu ambiente dev em containers

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker e NodeJS](dp05-m32-docker-e-nodejs.md)

← [Quiz 13](../m31-quiz-13/dp05-m31-a01-quiz-13.md) · [Um pouco sobre NodeJS](../m32-docker-e-nodejs/dp05-m32-a02-um-pouco-sobre-nodejs.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Bom, nesse capítulo aqui nós vamos falar sobre criação do ambiente de desenvolvimento 100% em containers Docker. E eu já vou te adiantar aqui, se você já viu a criação de qualquer ambiente 100% em Docker aqui no curso, você pode pular esse vídeo e ir direto para o próximo tópico, porque essa introdução vai estar em todas as linguagens que eu vou mostrar para você, porque eu quero te falar aqui sobre os benefícios de criar esse tipo de abordagem 100% em containers, as tecnologias que a gente vai utilizar. Então, aqui é a introdução. Se você já assistiu essa introdução, pode pular para o próximo vídeo, ok? Bom, se você não assistiu ainda, o que a gente fez até agora aqui no nosso curso?

**[00:46]** Nós montamos diversas soluções utilizando o Docker. Pegamos ali, criamos um banco de dados para trabalhar localmente, criamos a imagem de uma aplicação, vimos como trabalhar de forma segura com o Docker, fazendo scan de imagem, trabalhando com repositório. Cara, variáveis de ambiente, você já tem aí um conhecimento muito avançado em Docker. Mas sempre tem aquela última ponta que a gente precisa fazer o setup na nossa máquina, que normalmente é o ferramental para se desenvolver. O ferramental para trabalhar com Node, para trabalhar com .NET, com Java, com Go, não importa. Tem que ir lá e instalar o ferramental da linguagem. Mas agora a gente vai ver como fazer para desenvolver sem utilizar isso.

**[01:35]** Rodando tudo 100% em containers doc. E por que você deve trabalhar dessa forma? Por que é importante montar o seu ambiente 100% em containers? Não instalar nem a linguagem de programação, o ferramental da sua linguagem na sua máquina? Porque cada projeto ele tem uma stack diferente. Ah Fabrício, mas todos os meus projetos utilizam sei lá, Python. Você trabalha com Python, todos os meus projetos são em Python, sim, com certeza mas qual a versão do Python que você utiliza em cada projeto? é sempre a mesma versão? muitas vezes não, você vai mudar a versão do Python, você vai trabalhar com bibliotecas diferentes do Python e aqui você vai ter a vantagem de estar sempre utilizando a linguagem os pacotes referentes daquele projeto. Então, se você está trabalhando em um projeto agora com Python, sei lá, vai 3.17, enfim, não sei nem se tem essa versão, mas você está trabalhando com essa versão. Agora eu vou trabalhar com a versão, sei lá, 3.10.

**[02:43]** Cara, não tem problema, está tudo montado lá no repositório do projeto. É só você criar lá a imagem do projeto para desenvolver ali utilizando os containers que a gente vai ver aqui como fazer e você já vai ter o ambiente 100% funcionando, fiel a como foi iniciado o desenvolvimento. Então, além de você lidar com várias versões diferentes da sua stack e várias stacks de desenvolvimento diferentes, você tem muito mais facilidade no setup, porque se você tiver o dock, se você tiver o VS Code instalado na sua máquina, acabou. Você não precisa de mais nada, você não precisa se preocupar com setup inicial nenhum. Isso ajuda muito também quando chega alguém na sua equipe.

**[03:30]** Chegou uma pessoa nova lá na sua equipe e você precisa fazer a passagem de conhecimento. Essa pessoa vai ter que preparar a máquina para começar a desenvolver, para começar a trabalhar, ser produtivo, ser produtiva. E você passa a não precisar mais disso, porque é simplesmente baixar o repositório, abrir lá o VS Code, ligar o recurso DevContainer que a gente vai utilizar aqui e vai funcionar tudo numa boa. Então você vai ganhar muito mais produtividade, você vai montar aí o ambiente fiel a todos os membros da sua equipe, você vai ter um ambiente mais similar possível com o de produção, que você vai estar trabalhando com containers e isso vai te dar muito mais facilidade, produtividade e vai fazer você se diferenciar no mercado em relação a isso, certo? Então vamos lá, vamos entender mais como fazer isso, quais são as ferramentas que você vai precisar e como é que isso tudo aqui funciona, beleza? Bom, primeira coisa que você vai precisar e como é que isso tudo aqui funciona beleza bom primeira coisa que você vai precisar deixa eu compartilhar aqui a minha tela você vai precisar aqui ó do vs code que é a ferramenta que eu utilizei aqui por todo o curso para editar o meu código em doc meu docfile os códigos que eu precisei aqui, o docker compose, acredito que você esteja utilizando também.

**[04:48]** Então, a gente vai utilizar aqui o VS Code e a gente vai utilizar uma tecnologia aqui do VS Code, que é o Dev Containers, que possibilita você desenvolver aqui as suas soluções dentro de containers. E como é que essa parada funciona? O VS Code, ele na verdade, por mais que a gente veja lá a tela dele, o editor, ele na verdade tem dois componentes na arquitetura. Ele tem o VS Code Server e o VS Code Client. O VS Code Server é um processo que ele é executado para processar as informações, para gerenciar as extensões e os nossos workspace e a gente tem a interface que a gente faz a comunicação com esse VS Code Server. E o legal é que o vs code ele tem um recurso que possibilita o vs code o vs code server ele está remotamente em outros lugares então você tem o seu cliente aqui o vs code rodando localmente e o server ele pode estar rodando em outro lugar e você acessar ele remotamente então você pode utilizar ele para desenvolver via SSH ou para codificar, mexer em diretórios via SSH. Você pode utilizar no WSL, que eu utilizei aqui durante o curso. E você pode utilizar ele também dentro de containers. E aí, você consegue codificar direto nesse ambiente.

**[06:23]** Certo? Então, para requisito é ter o VS Code, é claro, você vai ter que ter o Docker instalado também, e você vai ter que ter também a extensão, que é responsável por isso, que é o Remote Development. Na verdade, o Remote Development adiciona alguns pacotes, ele adiciona alguns pacotes, ele adiciona o remote SSH, o remote tunels que também acaba trabalhando com SSH, o dev containers e o WSL se você está trabalhando com ambiente Linux ele não vai utilizar o WSL só para quem tem ambiente Windows e está trabalhando com WSL, se você está direto no Linux esse cara não vai ser instalado, só esses três aqui, certo?

**[07:09]** Então, você vai ter o VS Code, você vai ter aqui o Remote Development e vai ter ali o seu projeto utilizando a linguagem que você escolheu, certo? Então, depois que você tiver aqui tudo isso instalado deixa eu até mostrar aqui para você não deixou abrir aqui o verso code certo eu aqui no caso já tô com um projeto aqui rodando mas no caso a gente vai trabalhar com carinha aqui, remote development, certo? Aqui, esse carinha aqui, você vai instalar, vai ter todos eles aqui e vai poder trabalhar com qualquer solução, beleza?

**[07:57]** Bom, então agora vamos entender um pouquinho mais sobre a linguagem, a tecnologia que a gente vai utilizar nesse capítulo aqui.

---

← [Quiz 13](../m31-quiz-13/dp05-m31-a01-quiz-13.md) · [Um pouco sobre NodeJS](../m32-docker-e-nodejs/dp05-m32-a02-um-pouco-sobre-nodejs.md) →
