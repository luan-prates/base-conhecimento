---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Criando Agentes com Agno"
aula: 8
titulo: "Memória"
duracao: "10:37"
status: transcrita
conteudo_id: 65699
video_id: "d97a67ac-994e-4e31-825f-097c935cd0dd"
temas: []
---

# Memória

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Criando Agentes com Agno](as24-m02-criando-agentes-com-agno.md)

← [Storage](../m02-criando-agentes-com-agno/as24-m02-a07-storage.md) · [Adicionando conhecimento externo ao agente com RAG](../m02-criando-agentes-com-agno/as24-m02-a09-adicionando-conhecimento-externo-ao-agente-com-rag.md) →

Material: <https://drive.google.com/file/d/18eX-ADCvaBhrZh_xRkYTK7jnFxTXP_6-/view?usp=sharing>

## Transcrição

**[00:00]** E aí pra falar sobre memória e pra que vocês entendam o conceito da memória, provavelmente vocês, usuários do chat EPT, em algum momento já perguntaram alguma coisa do tipo, baseado no nosso histórico de conversas, como você me define, como você acha que eu sou em determinada área. De alguma forma, perguntando pro chat, vocês esperam que ele traga uma resposta, dizendo como vocês são ou o que ele acha sobre vocês. E aí nos nossos agentes do Agno, é exatamente essa mesma ideia que a memória representa. A memória está relacionada a usuários e ela vai salvar informações pertinentes a preferências, gostos ou alguma informação que ela ache relevante sobre usuários.

**[00:54]** E pra gente acompanhar isso na prática, vamos seguir o nosso exemplo de antes. Eu só criei um arquivo novo aqui, chamado 1-5-analista. E agora que ele já consegue recuperar esse histórico de mensagens, vamos atribuir pra ele essa memória. E aí vamos relacionar a memória a usuários diferentes. Lembrem que nós já tínhamos definido usuários aqui, certo? E como é que a gente faz pra que o agente entenda que as informações precisam ser salvas na memória? Olhando na documentação, vemos que existe aqui um segmento chamado memória. E na própria definição do Agno, ele diz que a memória dá ao agente a habilidade de recuperar informações sobre o usuário.

**[01:40]** E aí como é que a gente faz pra habilitar essa memória? Veja que aqui ele já dá que a base de dados obrigatoriamente precisa estar setada. E aí ele passa esse argumento aqui, enableUserMemories. Vamos copiar, vamos colocar logo abaixo aqui do histórico de mensagens. E aí agora vamos mudar um pouco também as instruções, porque ele tá simplesmente falando pra ele retornar em tabela e não retornar a outro texto. Vamos atribuir aqui um prompt diferente pra fazer mais sentido. Você é um analista e tem diferentes clientes, lembre-se de cada cliente e suas informações preferentes. Perfeito, ele já entendeu o que nós estamos fazendo. E aí agora que nós adicionamos o enableUserMemories="true", vocês têm que entender que mesmo que esse comando esteja habilitado, a única coisa que ele vai fazer é salvar a memória, mas ele não vai trazer a memória no contexto das mensagens.

**[02:39]** E aí por que eu tô dizendo isso? Porque eu poderia, eu até criei aqui dois prompts, antes de perguntar a cotação, eu criei dois prompts fazendo a seguinte afirmação. Que o analista, o UserID, analista da Petrobras, ele prefere respostas em formato de tabela e gosta de poucas informações. Já o analista da Vale, ele prefere respostas em formato de texto e bastante detalhes. São duas personalidades diferentes e a memória deve armazenar essas informações. Porém, ela não vai adicionar ao contexto da resposta se nós não habilitarmos que a memória precisa ser adicionada ao contexto. Se nós não fizermos isso, é como se a memória só estivesse sendo salva, mas ele nunca reconhece as preferências do usuário.

**[03:26]** Então nós precisamos passar aqui que queremos que a memória seja adicionada ao contexto. Vamos ver se tá certo isso. Adicionar memória ao contexto. Está aqui, tá certo. Então, eu apaguei o banco de dados, não tem mais a pasta temp, eu vou rodar aqui o nosso agente. E para que ele não roube, roube eu digo no seguinte, seja trapaceiro, porque se nós habilitamos os históricos de conversa, ele pode simplesmente lembrar pela história de conversa. Então vamos criar aqui uma Session 1 e depois a próxima pergunta nós fazemos em outras Sessions obrigando ele a lembrar pela memória e não pela Session. Então eu vou rodar aqui, vou abrir o terminal. Então agora o usuário, o analista Petrobras, está dizendo as preferências dele.

**[04:20]** Vamos já abrir aqui a base de dados, vamos no visualizador de base de dados. Nenhuma tabela foi criada até o momento, então a primeira tabela foi criada. Nesse nosso primeiro prompt, ele criou algumas memórias e os tópicos aqui, o formato e a preferência e o nível aqui de consciência, se eu entendi bem. Aqui foi o input que nós fizemos. Olá, eu prefiro as respostas em formato de tabelas e pouca informação. E ele criou aqui embaixo as Sessões, então tivemos duas Sessões, a Sessão 1 da Petra e a Sessão 1 da Vale. O mesmo agente foi utilizado, o mesmo agente foi utilizado, mas o usuário foi diferente e temos as informações aqui do usuário.

**[05:07]** Agora vamos fazer o seguinte teste, vamos criar novas Sessões. Aqui vai ser a Sessão 2, ele não vai ter acesso ao histórico de conversas, vai ser o mesmo analista. Então, só para pegar aqui o que ele nos disse na resposta, falou ótimo, vou responder em tabelas com poucos dados. E aqui veja que o da Vale já respondeu com bastante texto. Vamos limpar, rodando novamente, vamos ver se as memórias estão sendo agregadas aqui, que constantemente ele pode ir agregando novas memórias. Está na tela, pouco texto, formato de tabela, assim como nós solicitamos. E aqui já tem a Sessão 2 da Petrobras que nós diferenciamos.

**[05:54]** E veja que para a Vale, ele acabou de responder que a cotação atual da Vale é 10,75. Não colocou em formato de tabela e incluiu bastante textos aqui. Então, ele está utilizando a memória e as preferências do usuário para diferentes Sessões. Ou seja, cada vez que eu abrir uma nova conversa, eu não vou precisar falar as minhas preferências, porque através das memórias, as minhas preferências ficaram salvas. Existem outras formas de fazer com que a memória seja gerenciada, porque as minhas preferências podem mudar. E aí, o que eu digo com preferência pode mudar. Eu agora, como analista da Petrobras, eu também prefiro ver a cotação não em tabela, mas sim em texto. E como ele vai fazer isso, essas alterações dinâmicas?

**[06:42]** Existe na documentação, se a gente rolar aqui, inclusive ele está no modo avançado, que é a gente criar, chamar essa classe aqui de gerenciador de memória, que ele vai utilizar um modelo específico só para gerenciar as memórias. E qual é a diferença? A diferença é que quando você ativa esse método, além de criar novas memórias, ele pode simplesmente fazer a atualização de determinadas memórias. Então, ele vai ler as memórias do usuário, ele vai identificar, pô, agora o usuário, o analista Petrobras, ele não gosta mais de tabela, ele gosta de texto. Então, ele vai na base de dados e de forma autônoma, ele faz essa mudança.

**[07:29]** E aí, existe uma forma da gente fazer isso, colocando o argumento no próprio agente, que é, vocês vão ver aqui, habilitar a memória agêntica. Vamos ver se nós encontramos... Aqui, tá? Ao habilitar a nossa memória agêntica, ele vai ter o mesmo comportamento, porém, ele vai utilizar o nosso modelo setado aqui para o agente. Quando que é interessante utilizar a outra ferramenta de gerenciador de memória? Quando o nosso modelo do agente, por exemplo, eu estou utilizando um modelo grande para fazer isso, ou seja, eu estaria utilizando o GPT-5 aqui. E eu não preciso que o GPT-5 gaste poder computacional, eu não preciso de um modelo tão grande para gerenciar a memória.

**[08:16]** Aí, você cria o seu gerenciador de memória com um modelo menor. Então, eu poderia deixar o meu agente aqui com o GPT-5 e o meu gerenciador de memória com o GPT-5 Nano, ou outro que eu ache necessário. Eu poderia deixar o meu agente com um modelo maior aqui, que é o GPT-5, e o meu gerenciador de memória, um modelo menor, que vai ter um custo menor para ficar gerenciando a minha memória. Mas como a gente já está utilizando aqui o nosso Nano, nós podemos habilitar, é um agente pequeno, então, nós podemos habilitar no próprio agente e ele vai fazer esse gerenciamento. E aí, óbvio, na classe aqui, ela tem alguns diferenciais, porque você pode incluir instruções que ele está falando, por exemplo, não armazene o nome real do usuário.

**[09:07]** Então, existem essas vantagens ao se criar esse gerenciador de memória, mas você tem que entender se faz sentido para a sua aplicação ou não. Então, trazendo mais alguns benefícios aqui, se você for utilizar o gerenciador de memórias, é que você pode adicionar algumas instruções para o gerenciador de memória. Aí, você não precisa adicionar essa instrução e poluir a instrução do teu agente, essa instrução vai ficar só para o teu gerenciador de memória. Ele vai trabalhar muito melhor, obviamente, ele seria como um agente específico só para gerenciar a tua memória, mas você precisa entender se faz sentido ter isso na tua aplicação ou não. Então, para fechar a nossa aula, vamos fazer uma breve recapitulação das coisas que a gente falou, tá?

**[09:52]** Nós entendemos que a memória é importante para criarmos diferenciações de preferências. Entra diferentes usuários, essa informação vai ser armazenada na nossa base de dados em uma tabela diferente das seções. Ele acabou criando aqui uma tabela chamada AgnoMemories e as informações que são adicionadas a essa tabela, elas podem ser gerenciadas pelo próprio agente ou nós podemos criar um gerenciador de memórias, onde nós atribuímos instruções específicas e modelos específicos só para lidar com o gerenciamento de memória. Na próxima aula, nós vamos falar sobre base de conhecimento. Então, até a próxima aula!

---

← [Storage](../m02-criando-agentes-com-agno/as24-m02-a07-storage.md) · [Adicionando conhecimento externo ao agente com RAG](../m02-criando-agentes-com-agno/as24-m02-a09-adicionando-conhecimento-externo-ao-agente-com-rag.md) →
