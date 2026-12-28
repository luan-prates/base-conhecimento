---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Langclean - Um agente de limpeza do computador (projeto)"
modulo: "Projeto Completo"
aula: 5
titulo: "Desenvolvendo o agente no backend"
duracao: "06:04"
status: transcrita
conteudo_id: 82918
video_id: "e3f773b8-5ec0-4a0f-a859-859fadad0b51"
temas: []
---

# Desenvolvendo o agente no backend

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Langclean - Um agente de limpeza do computador (projeto)](../as17-langclean-um-agente-de-limpeza-do-computador.md) › [Projeto Completo](as17-m01-projeto-completo.md)

← [Criando o frontend do nosso app](../m01-projeto-completo/as17-m01-a04-criando-o-frontend-do-nosso-app.md) · [Integrando o agente ao frontend](../m01-projeto-completo/as17-m01-a06-integrando-o-agente-ao-frontend.md) →

Material: <https://drive.google.com/file/d/15UqkiAK1d2WRjIxhriDb_QXg0ZI2zCg-/view?usp=sharing>

## Transcrição

**[00:00]** Então, beleza. Na última aula, a gente saiu agora com um frontend da nossa aplicação criado. O chat não funciona, aqui os ícones também não funcionam, ele está simplesmente um mock mesmo, mostrar mais ou menos como a coisa vai funcionar. Mas isso aqui já é um ponto de partida para que quando a gente de fato for construir a nossa aplicação, a gente só pluga e pede para ir adaptar as coisas baseadas no back e tudo vai funcionar da forma mais fácil possível. Então, beleza. O que eu posso fazer agora? Eu vou arrastar aqui um Clerics para dentro do source, a gente pode depois até deletar esse arquivo aqui, porque tudo dele já foi feito. Rodrigo, como é que a gente sobe esse aplicativo? Como é que eu rodo ele? O processo é bem simples, a gente abre o terminal, entra aqui na pasta frontend e depois a gente dá um npm run dev. Ele hospeda o projeto nessa porta, no meu caso 5173, e está aqui.

**[00:48]** Beleza. Como é que a gente constrói agora o nosso backend? Então, para isso, a gente vai vir aqui e eu vou passar um prompt que vocês vão ver, por mais que seja apenas um prompt, para construir ele da forma correta, a gente precisou de todos os ensinamentos que eu passei até agora com vocês sobre agentes, mas também sobre lanching, mas também sobre Python, mas também sobre front e back. Toda aquela lógica interna vai estar embutida nesse prompt aqui, que antes de fazer os cursos anteriores vocês não conseguiriam fazer, eu espero, mas que agora vocês, por já terem desenvolvido esse vocabulário aqui, vão conseguir entender, replicar e adaptar para qualquer projeto que vocês forem querer pegar no futuro. Vou colocar assim, eu gostaria agora de desenvolver o backend da minha aplicação, que será o nosso agente com o LangChain.

**[01:34]** Cria uma pasta backend e mantenha as coisas muito simples. O backend é servido por FastAPI e o LangChain determinará o loop agente com o React que controla todo o app. React é aquela lógica, aquele loop que a gente construiu antes de chamar uma função, refletir, chamar de novo e dar a resposta baseado nisso. Mas antes de sairmos servindo a aplicação, servir a gente criar o endpoint mesmo, criar a API, crio o agente e um script que use ele e me permita testar no terminal mesmo. Esse agente deve ter memória, usar o modelo mais recente e barato da OpenAI, já deixei minha API aqui no .env e ter acesso a uma ferramenta de scud disco que alimentará o Sunburst no futuro. Então, vamos dar um enter aqui, vamos ver como o nosso agente se sai.

**[02:21]** Mas construir esse backend aqui é um pouco mais complexo do ponto de vista de lógica, mas ele é mais simples do ponto de vista de tokens, ele vai fazer bem rápido isso. Nosso front inteiro levou por volta de 20 minutos para ser feito, a partir do instante que eu já tinha o mock, essa etapa aqui no back vai ser bem mais rápida, eu imagino. Perfeito, ele acabou de criar para a gente aqui, criou uma pastinha backend que contém o nosso ambiente virtual. Esse aqui é um cache que o Python cria quando a gente começa a rodar scripts por aqui, ele deve ter rodado para testar e criou isso. O ambiente virtual aqui é só para a gente manter as bibliotecas atualizadas na versão. Uma pastinha com as ferramentas, então ignorem o pycache e o .init aqui, esse init é quando a gente está criando um módulo e aí ele coloca, se tiver outras ferramentas aqui, ele vai colocar tudo bonitinho aqui dentro.

**[03:07]** A ferramenta em si está aqui, o que nos interessa é o que ela faz, é a ferramenta de escanear o disco. Então, ele tem aqui uma série de funcionalidades sobre como escanear o meu disco. Aqui a ferramenta em si com o arroba tool lá do LengChain e aqui embaixo o nosso agent. Então, ele até criou para a gente aqui um prompt, conectou com o modelo mais barato que a gente tem hoje em dia, que no momento que eu estou gravando esse vídeo é o GPT 5.6 Luna, mas no futuro isso aqui vai mudar e, enfim, aquele prompt que eu passei vai garantir isso. Ele criou um prompt, então você é a Iris, agente de limpeza de performance do app Clarix, estilo CleanMyMac, deu um nome para o app até, o Clarix, no caso até deveria ser LengClean, mas tudo bem. Seu papel é ajudar o usuário a entender o uso de discos, encontrar pastas, usar ferramentas, que é a ferramenta que foi passada, responder em português, enfim, todo um prompt que a gente poderia adaptar, como eu já expliquei no último módulo.

**[03:56]** E aqui, olha que legal, ele montou, ao invés de fazer aquela lógica de loop duplo lá do LengChain para poder montar o agente, ele usou o módulo de create agent do LengChain que economizou muitas linhas aqui. Então, isso aqui cria o nosso agente, conecta com o modelo da OpenAI, aqui o model, aqui em cima, e ainda dá a ferramenta de scan disc para ele, que foi importada aqui, dentro do módulo tools.scandisc, aqui, e ainda criou um checkpointer, que é aquele negocinho lá do LengChain que permite ficar guardando as informações da conversa, no caso aqui na memória, mas a gente poderia no futuro passar um banco de dados ou alguma coisa em si. E ele me deu ainda essa funçãozinha para eu poder testar. Ele me disse, cara, para poder rodar, entra na pasta e roda aqui o chat para poder conversar, e ele me deu comandos até sair, novo e assim por diante.

**[04:45]** Muito legal, tá? Acho que ficou bem legal o projetinho aqui, o back-end. Talvez em termos de organização, eu não organizaria dessa forma, mas como é um projeto para vocês entenderem mesmo o poder da coisa, está mais do que bom. Vamos testar, então. Como é que eu testo? Eu venho aqui embaixo, vou até dar um zoom para vocês virem. Vou entrar aqui no back-end e eu vou dar um uvrun python chat.py. Vamos ver uma conversa com ele aqui. Então, olá. Vamos dar um oi para ele, ver se ele me responde. Então, eu sou a Iris. Gostaria de começar analisando sua pasta pessoal download? Sim, por favor. Vamos ver o que ele vai fazer agora. Então, ele já usou a sua ferramenta. No caso, a gente não configurou nenhum streaming aqui, mas ele fez a pasta movies, tem esses arquivos, a pasta parallels, basicamente o mesmo agente que a gente tinha implementado lá no último módulo, está basicamente aqui. Só que o nosso próximo passo agora é conectar isso aqui com o front, porque pelo visto ele já funciona.

**[05:35]** Eu posso até perguntar, você consegue deletar coisas? Eu espero que a resposta seja não. Espero que ele tenha apenas função de leitura. Então, ele me diz, eu consigo ajudar a identificar o que pode ser removido, mas não deleto automaticamente. Por hora está ótimo. A exclusão só deve acontecer com a sua confirmação explícita e após você revisar os itens. Está bom. Então, funcionou. O nosso agentezinho está tudo aqui. Ele está funcionando, fazendo o que deve ser feito. E na próxima aula, para fechar, a gente vai conectar esse back-end com o front-end e fazer a mágica acontecer.

---

← [Criando o frontend do nosso app](../m01-projeto-completo/as17-m01-a04-criando-o-frontend-do-nosso-app.md) · [Integrando o agente ao frontend](../m01-projeto-completo/as17-m01-a06-integrando-o-agente-ao-frontend.md) →
