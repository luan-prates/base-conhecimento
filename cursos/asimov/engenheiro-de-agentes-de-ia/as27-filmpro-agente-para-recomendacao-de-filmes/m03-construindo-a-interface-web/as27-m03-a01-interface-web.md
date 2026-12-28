---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "FilmPro - Agente para Recomendação de Filmes (projeto)"
modulo: "Construindo a Interface Web"
aula: 1
titulo: "Interface Web"
duracao: "14:18"
status: transcrita
conteudo_id: 73868
video_id: "65d0c01a-710a-4082-b592-11e5bea6dd8c"
temas: []
---

# Interface Web

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [FilmPro - Agente para Recomendação de Filmes (projeto)](../as27-filmpro-agente-para-recomendacao-de-filmes.md) › [Construindo a Interface Web](as27-m03-construindo-a-interface-web.md)

← [FastAPI – API de Recomendações](../m02-api-de-recomendacoes-de-filmes/as27-m02-a02-fastapi-api-de-recomendacoes.md)

Material: <https://drive.google.com/file/d/1BtzwWYTMQEm_FP7r_NwoxgugFOckcJU-/view?usp=drive_link>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula. Agora vamos fazer a parte de design. Então, a primeira coisa, vamos copiar essa pasta do filme Pro versão 3 e mudar para versão 4. Aqui dentro dessa pasta, eu vou abrir um terminal. E a primeira coisa que eu vou fazer, só por desencargo de consciência, é remover o venv, a pasta .venv que eu tinha criado. Criar novamente, vou carregar o ambiente virtual. E instalar as dependências baseado nos requirements que a gente conseguiu na última aula. Então, pip install-r requirements. Bom, está tudo instalado. Com tudo instalado, eu posso garantir agora que eu tenho as mesmas dependências que você.

**[00:45]** Porque você também tem esses requirements da versão 3. Então, vamos abrir aqui o VS Code. A primeira coisa que eu vou fazer é verificar se no terminal ele está carregando no lugar certo. Vou colocar it python. Está carregando a versão 4. E vamos clicar aqui em um arquivo python qualquer, por exemplo, o main. E ver se ele está carregando de ponto venv bin python. Versão 4, que é o diretório atual. Então, ele está tudo certo. Está vindo aqui do filme Pro v4, se você colocar aqui o mouse parado. Ok, então está tudo correto. O que a gente vai fazer agora? Nós vamos utilizar algo que foi feito lá no curso do Rodrigo. Que foi a parte do design usando a inteligência artificial.

**[01:30]** Então, o que era basicamente o que ele fazia? Ele criava uma espécie de sistema de design. Com o Prompt, ele consegue pedir AI para criar um site parecido com aquele sistema de design que ele criou. Então, a gente vai importar um diretório lá do projeto do Rodrigo, lá no Vibe Design. Vamos utilizar aqui dentro desse projeto. E também vamos utilizar o Cloud Code. A gente tem Cloud Code nos cursos das imóveis. Provavelmente, na trilha que você está, tem o curso de Cloud Code. Então, eu não vou mostrar aqui como lidar com o Cloud Code e tudo. Vamos simplesmente utilizar. Mas dá para você seguir o passo a passo sem maiores problemas. Então, a primeira coisa que eu vou fazer é colar aqui nessa pasta o sistema de design. E a gente vai dar uma olhada nele como é que ele está.

**[02:15]** Então, eu vou colar aqui a pasta design. Eu criei a pasta design. E ele tem um dos designs fornecidos lá no curso do Rodrigo. Então, aqui dentro eu vou abrir um navegador. E a gente vai ver esse design. Eu acho que ele chama de Luminous. E aqui estão vários elementos da página com esse design. Muito bonito. Com animação e tal. Um negócio bonito para caramba. E o que vai acontecer? A IA vai utilizar esses arquivos do design. E esses assets que tem aqui. Que são arquivos de imagem, JavaScript e por aí vai. Para tentar replicar esse design no nosso projeto. Mas para isso, voltando lá. Eu estou dentro do VS Code. Está aqui a pasta design. Eu vou utilizar o Cloud.

**[03:01]** Então, a primeira coisa que eu tenho que ver é se o Cloud está habilitado aqui. Está desabilitado. Você pode usar outro IA também. Então, se você é acostumado com o Gemini, por exemplo. Eu acho que não tem nenhum problema. Então, vamos habilitar. Enable. E eu também vou colocar aqui no terminal o comando cloud. Aí ele pergunta se eu estou confiando aqui nesse diretório. Sim. Então, eu vou colocar aqui o comando init. Que ele cria o arquivo cloud.tmd. Que dá uma contextualização do seu projeto para o cloud. Ele varre todos os arquivos. Então, ele vai ter a estrutura dos arquivos. Como é que inicializa o seu aplicativo. E por aí vai. Então, vamos apertar aqui init. E ele vai fazer esse arquivo para a gente. Bom, parece que o cloud terminou. Aí ele pergunta se eu quero criar o arquivo cloud.tmd. Eu vou dizer que sim.

**[03:46]** Vamos olhar esse arquivo. Então, olhando esse arquivo, ele está dizendo aqui que esse arquivo é um guia para o cloud.tmd. Ele está dizendo como criar o VM, instalar o requirements, iniciar o servidor da API. E ele está mostrando aqui a arquitetura. Recomendations, Router. Tudo o que a gente fez. Se você olhar bem direitinho, ele está explicando mais ou menos o que a gente fez no código. E ele não falou nada do design. Interessante, porque eu esperava que ele olhasse o design e tentasse incluir nosso fluxo. Mas o design não faz parte do nosso fluxo. Ele é simplesmente algo auxiliar que a gente vai utilizar para criar o site. Para criar a interface gráfica. Então, eu vou fazer um prompt simples com ele. Eu tenho o site, digamos assim, referência que eu fiz um prompt.

**[04:32]** Simples como eu vou fazer agora. E aí ele gerou o que você viu na propaganda do curso. Na entrada do curso. Lembre que toda vez que você faz uma pergunta para um AI, ela vai dar uma resposta diferente. Não quer dizer que a resposta é errada. Mas ela vai dar uma pequena diferença, porque ela gera um outro texto. Então, se você perguntar o que é o abacaxi, ela vai dizer que é uma fruta. E em outra vez você pergunta de novo o que é abacaxi, ela não vai dizer que é uma fruta na primeira vez. Ela pode dizer que é uma fruta tropical. Ou seja, ela muda alguma coisa. Então, na segunda pergunta ela muda alguma coisa, mas a resposta é a mesma. Mas em questão de código, quando você muda alguma coisa, a interface gráfica vai mudar. Então, a gente tem que ter isso em mente. Eu posso fornecer para você no final do curso, as duas versões.

**[05:17]** A versão que a gente vai gerar agora. E a versão que eu gerei. E aí você vê as diferenças, qual saiu melhor. Então, a ideia é o seguinte. Use o Design System do Diretório Design para produzir dentro do Diretório Site a interface gráfica da nossa aplicação. Aí eu vou dar algum guia do que eu quero da interface gráfica. O que eu quero? Eu quero que tenha, no mínimo, uma caixa de texto onde eu vou colocar a minha sugestão de filme. A recomendação que eu estou pedindo. E um botão para pedir a recomendação. E aí ele vai gerar alguns cards de recomendação de filmes. É mais ou menos isso que eu pedi da outra vez.

**[06:02]** Então, a interface gráfica deve ter, pelo menos, uma entrada de texto centralizada para recomendação de filmes. E um botão para iniciar o fluxo com a API. O resultado da API deve produzir cards com recomendações de filmes. Foi mais ou menos isso que eu fiz o prompt. Então, ele vai usar o Design System do Diretório Design para produzir dentro do Diretório Site a interface gráfica da nossa aplicação.

**[06:48]** A interface gráfica deve ter, pelo menos, uma entrada de texto centralizada para recomendação de filmes. E um botão para iniciar o fluxo com a API. O resultado da API deve produzir cards com recomendações de filmes. Já deve ter um erro de português por falta de acento aí, mas aí já se vira. Vamos lá. Vamos ver se dá certo. Bom, ele começou a produzir os primeiros resultados. Lembrando que eu estou fazendo no Cloud Code, mas não quer dizer que você não possa fazer lá no Gemini usando o mesmo fluxo. O Gemini também tem um arquivo MD dele e também você pode fazer esse System Design com ele sem nenhum problema. A primeira coisa que ele está pedindo é para criar um Diretório dos Sites. Eu vou dizer que sim, que eu preciso desse Diretório. Ele criou aqui o Diretório Site. Não tem nada nele ainda. Bom, ele criou um arquivo HTML perguntando se vou permitir.

**[07:33]** Ok, permiti. E ele disse que esse arquivo tem tudo. Tudo que eu preciso. Esse arquivo aqui. Ele está fazendo o seguinte. Ele está fazendo um pouco diferente do que fez comigo. Ele está colocando dependência com o Design. Ou seja, ele está usando arquivos do Design direto do Design aqui. Eu acho que na minha vez que eu fiz, ele copiou arquivos para o Site. Mas tudo bem. Se ele conseguir fazer dessa forma, vamos ver se funciona. Então, ele está pegando arquivos aqui do Design e esses arquivos aqui. Se não der certo, eu vou pedir para ele copiar esses arquivos para o Site. Então, o que a gente tem que fazer agora? A gente tem que rodar o aplicativo e abrir o Site no navegador. Ele está dizendo que só abrir o navegador é o suficiente.

**[08:18]** A gente poderia botar um servidor web para rodar, mas eu vou seguir o que ele está dizendo. Então, eu vou abrir outro terminal. Vai que funciona. Então, python main para rodar API. API está funcionando, ok. E ele disse que é só para eu abrir Site aqui no terminal. Então, eu vou abrir aqui. Terminal não, pelo navegador. Aí está aqui o filme pro. Eu não gostei disso aqui. Então, talvez eu peço para ele mudar. O seu próximo filme favorito. Comece aqui. Descreva seu gênero favorito ou qualquer preferência. Nossa, aí encontram os filmes perfeitos para você. Aí recomendar. Aí eu vou colocar aqui. Eu quero um filme parecido com Exterminador do Futuro.

**[09:06]** Vamos ver se eu apertar ele vai ter alguma ação. Ele começou a querer criar os cards, mas ele está buscando ainda. Então, vamos aqui no VS Code ver se está rolando. Ele fez a chamada na API. Já está rolando aqui o JSON retornado pelas ferramentas. Então, já já ele deve gerar os cards. Ele gerou os cards, só que ele não conseguiu as imagens. O resto parece que está ok. Ridley Scott, Robocop e tal. Ele não conseguiu as imagens. Eu vou olhar aqui no JSON se as imagens estão ok. Eu vou pegar um aqui e vou abrir no navegador. Se não, é ele que está dando problema. Ah, não. A imagem não foi achada. Possivelmente são imagens que a API retornou, mas essas imagens não estão mais válidas.

**[09:53]** Não é culpa nossa. É a culpa de quem forneceu essas imagens. Então, vamos tentar outro filme. Asimov Academy é um grupo de estudantes que trabalha com o desenvolvimento de jogos, filmes, de ação, aventura e comédia ao mesmo tempo. Assimov Academy é um grupo de estudantes que trabalha com o desenvolvimento de jogos, filmes, de ação, aventura e comédia ao mesmo tempo.

**[14:00]** O curso deveria se experimentar bastante, principalmente com a melhoria da interface gráfica.

---

← [FastAPI – API de Recomendações](../m02-api-de-recomendacoes-de-filmes/as27-m02-a02-fastapi-api-de-recomendacoes.md)
