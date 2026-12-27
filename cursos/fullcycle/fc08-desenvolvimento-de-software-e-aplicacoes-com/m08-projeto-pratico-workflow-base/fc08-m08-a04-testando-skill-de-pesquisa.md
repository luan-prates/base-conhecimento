---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 4
titulo: "Testando skill de pesquisa"
duracao: "11:37"
status: transcrita
conteudo_id: 17700
video_id: "35659ac8-6f69-425a-8067-2f2b71fd3756"
temas: []
---

# Testando skill de pesquisa

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Criando skill de research](../m08-projeto-pratico-workflow-base/fc08-m08-a03-criando-skill-de-research.md) · [Visão geral da skill de planejamento da implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a05-visao-geral-da-skill-de-planejamento-da.md) →

## Resumo da plataforma

### Execução da skill de research em modo Plan
A skill de research é usada aqui para transformar uma fase do projeto em um conjunto estruturado de decisões técnicas antes da implementação. Retomando o workflow RPI já definido, o ganho novo está em observar como a skill pesquisa documentação, web e fontes técnicas em paralelo para levantar alternativas concretas. O modo Plan amplia essa exploração porque força um raciocínio mais deliberado, com comparação entre opções, registro de prós e contras e geração de um documento reutilizável no planejamento da fase. Sem bypass permissions, cada ação relevante depende de aprovação humana, o que mantém controle sobre o processo.

### Escopo da pesquisa para autenticação
A fase de autenticação exige pesquisa sobre vários pontos acoplados entre si: JWT, guards, bibliotecas do Nest, hashing de senha, refresh token, confirmação de e-mail e envio via SMTP. Em vez de responder só com uma sugestão isolada, a skill organiza o problema como um pacote de decisões que precisam ser compatíveis entre si. Isso importa porque autenticação não é uma escolha única; é um fluxo completo de cadastro, login e gerenciamento de conta, e cada decisão afeta segurança, complexidade e persistência de estado.

### Documento de decisões técnicas
O resultado útil da pesquisa não é apenas a lista de links consultados, mas um documento com contexto, opções, trade-offs e recomendação para cada decisão. Esse documento serve como ponte entre research e planning: primeiro a IA levanta alternativas, depois o desenvolvedor escolhe explicitamente o que será adotado. A recomendação automática acelera o processo, mas não substitui julgamento técnico, especialmente quando o projeto tem restrições que a pesquisa não conhece completamente.

### Escolha do algoritmo de hashing
O armazenamento de senha exige selecionar um algoritmo de hash apropriado, e a comparação principal aqui ficou entre bcrypt e Argon2id. A recomendação favorece Argon2id por oferecer um perfil de segurança mais forte, mesmo com custo potencialmente maior de CPU e maior complexidade operacional. Essa troca é aceitável quando o projeto prioriza proteção de credenciais acima de simplicidade de setup. A decisão final continua humana, porque custo de infraestrutura, suporte da stack e familiaridade da equipe também pesam.

### Biblioteca de autenticação no NestJS
A pesquisa comparou o uso de Passport com `@nestjs/jwt` contra uma abordagem mais enxuta com guards customizados e JWT sem Passport. A recomendação automática apontou uma opção mais completa, mas a escolha manual favoreceu a alternativa mais simples, já que Passport seria subutilizado nesse cenário. Esse tipo de ajuste mostra um ponto central do workflow: a IA é boa em mapear opções, mas experiência prévia com a stack ajuda a evitar abstrações desnecessárias. Em projetos com escopo restrito de autenticação, menos camadas podem significar manutenção mais simples.

### Rotação de refresh token com persistência em banco
A estratégia escolhida para refresh token usa rotação: cada renovação emite um novo par de access token e refresh token, invalidando o anterior. Se um token antigo reaparecer, todos os tokens daquele usuário podem ser revogados, o que melhora a resposta a roubo ou reutilização indevida. Isso exige persistir tokens no banco, por exemplo em uma tabela `refresh_tokens` no Postgres, e consultar esse estado durante a validação. Retomando a discussão anterior sobre stateful versus stateless, a escolha aqui assume estado explícito em troca de mais segurança.

### Token opaco para confirmação e reset por e-mail
Confirmação de e-mail e fluxos de reset não precisam reutilizar JWT só porque o sistema já usa JWT no login. A escolha por token opaco separa esses fluxos do mecanismo principal de autenticação e permite controlar validade e revogação diretamente no banco de dados. Isso reduz exposição de informações autocontidas e simplifica o tratamento de casos específicos, como confirmação única ou expiração controlada. Para esse tipo de operação, o token funciona mais como identificador temporário do que como credencial portadora de claims.

### Integração de envio de e-mail no fluxo de conta
O envio de e-mail entra como parte estrutural do fluxo de criação de conta, porque o usuário precisa confirmar o endereço antes de concluir o uso normal do sistema. A decisão aqui não é apenas “qual pacote usar”, mas como encaixar o envio dentro do processo de autenticação sem quebrar a experiência e sem deixar lacunas de segurança. Usar a integração já disponível no ecossistema do Nest reduz atrito de implementação e mantém o fluxo coeso com o restante da aplicação.

### Intervenção humana sobre recomendações da IA
A skill pode recomendar opções e até estruturar o arquivo final, mas o fechamento das decisões depende de intervenção humana. Isso aparece quando o desenvolvedor aceita algumas recomendações, rejeita outras e adiciona descrições mais precisas para registrar a escolha final. O valor da automação está em acelerar pesquisa e comparação, não em eliminar responsabilidade técnica. Depois que todas as decisões são fechadas, o planejamento da fase passa a ter base concreta para implementação.

## Transcrição

**[00:00]** Nesta aula, nós vamos testar a skill de research para que nós possamos ver o resultado e entender o que ela vai pesquisar para a fase de autenticação. Nós vamos ver o que ela vai chamar, o que ela vai acessar, o que ela vai propor para implementar JWT e como ela vai lidar com os tokens, enfim. Então, eu vou colocar aqui o Opus. E é importante que você tenha um modelo que tenha um bom reasoning e coloque também o modo planning, porque isso amplifica mais o resultado final. E aí lembrando que nós temos aqui o planejamento do projeto. Ele já está dividido em fases.

**[00:48]** A fase 01 poderíamos até colocar que ela já está definida. Ela é definida em parte porque nós não temos ainda o front-end, mas nós já fizemos a fundação da IA. Não temos ainda serviço de e-mail e outras coisas, mas aqui a fase 2 nós já havíamos testado antes. Então eu vou colocar um barra research da fase 02 de ALF. Isso aqui já é relevante, ele vai fazer toda a busca. E agora vamos esperar que ele... ou faça as recomendações e já tome essas decisões, ou quando ele tiver dúvida do que precisa ser implementado, ele vai acabar mostrando aquele formulário ou vai pedir para que a gente interaja fazendo a nossa escolha do que precisa ser feito.

**[01:39]** Eu não rodei com o modo bypass permissions, então ele faz com que ele não consiga fazer nada sem a minha aprovação. Então, logo de cara... Ele vai fazer as pesquisas usando o Contact7. Ele vai pesquisar autenticação, JWT, Passport, Guards, Login, Registration, tudo que é relativo à autenticação. O envio de e-mails via SMTP, porque tem questões de e-mail também. E vai fazer uma pesquisa na web das melhores práticas de autenticação com o NestJS. E ainda colocando o Bcrypt com o Argon. Aí vai fazer bcrypt versus argon versus scrypt, password node, hashing node, 25, 26, enfim, até questões aqui de refresh token.

**[02:36]** Então ele está fazendo a exploração dele. Aqui ele vai me pedir mais alguns enters, então ele vai fazer todas essas pesquisas em modo paralelo. E agora... Essa aqui é a anterior, porque eu vou ter que dar vários yes, não tem problema, eu quero que ele faça passo a passo para que você veja. Pronto, ele terminou a pesquisa. Vamos dar uma olhada em todo o material que ele fez. Vejamos só. São muitas decisões, prós e contras. Ele fez todas as pesquisas, identificou essas decisões técnicas. Qual é o algoritmo de hashing da senha que nós vamos utilizar? Qual é a biblioteca de autenticação, no caso do Nest, se vai ser o Passport, mais o @nestjs.js.

**[03:27]** Isso aqui é uma decisão importante, Porque, dependendo da forma de trabalhar, até vai ser mais complicado. A estratégia de rotação do refresh token, como nós já vimos comentado. Nós podemos ter uma rotação para ter mais segurança. A confirmação reset de e-mail, se vai ser com token opaco, ou seja, não vai ser o JWT, que tem informações autocontidas, nós vamos trabalhar com o banco de dados para isso, e a estrutura de envio de e-mail, que faz parte ali, porque na hora que eu estou criando a conta do usuário, ele recebe o e-mail de confirmação, ele precisa confirmar para que ele possa começar a fazer o seu login. Então, tem as questões chaves que foram pesquisadas, os endereços, aí ele vai montar o documento. Então essa fase 2 que envolve cadastro, login e gerenciamento de conta, introduz um fluxo de autenticação completo que envolve todos os pontos.

**[04:28]** E aí ele coloca ali, eu não tenho o RM ainda, na verdade, tenho o Postgres, enfim. Aí ele vai colocar qual é a primeira decisão, o contexto dela, quando o usuário... for registrado, ele precisa armazenar a senha. Então, precisamos escolher qual é esse hash. Então, ele vai colocar a primeira opção como bcrypt, o contexto dela, que existe desde 1999, o pró e o contra. O argon2, que é chamado de forma mais formal de argon2id, ganhador do prêmio de hash em password de 2015, nós podemos usar.

**[05:15]** E aí veja que, de contra, tem as questões, que um é mais compilado, vai usar mais CPU ou não. Então, ele está recomendando o Argon2 porque ele é mais seguro, a recomendação que ele está fazendo aqui. Mas sou eu que vou tomar essa decisão. Então, ele está esperando que eu coloque o que eu quero aqui. Então, nós vamos ter que fazer a nossa interseção. Para o caso da biblioteca de autenticação, então, tem a combinação das duas, Custom Guardians com o JWT, sem o Passport, foi só as duas opções, então, ele recomenda a opção A. Aqui, eu já recomendaria a opção B, que é muito mais simples. O Passport seria para ampliar outras possibilidades, ela seria subutilizada. Eu sei muito bem, porque eu tenho experiência com o Nest, então... Veja, ela tomou a decisão, mas ok, às vezes eu nem posso saber que existem essas outras opções, mas ótimo, aí poderíamos aqui fazer a nossa revisão, as perguntas. Tem a estratégia de Refresh Token, então, eu posso fazer uma rotação no banco, fazer um token que são armazenados ali na...

**[06:45]** blacklist, temos uma lista de tokens que já estão revogados, toda vez que nós vamos usar esse token para fazer alguma operação, no caso do Refresh Token. Access Token também, iríamos olhar para ver se ele não está nessa lista. Então tem os prós e contras, tem o versionamento também de token por count, e aí ele está escolhendo a opção A, enfim. Então nós temos todas essas decisões e o sumário embaixo. Aí ele está pedindo para poder fazer essa criação do arquivo, vou dar um Enter. Então por isso que é importante rodar no modo Plane, porque ele amplifica ainda mais o ambiente da skill. Você pode rodar no modo convencional, mas o Plane vai ter o prompt que a Anthropic colocou, que vai colocar mais capacidade para que sejam exploradas outras opções.

**[07:47]** Então é bem melhor. Sempre quando você está pedindo para pensar alguma coisa, coloque o modo Plan. Às vezes até a própria IA coloca de forma automática. Não sei se você já teve essa experiência. Então agora ele escreveu o arquivo, ótimo, e deu a tarefa aqui como concluída. Então vamos pegar aqui a decisão e vai ser essa decisão que nós vamos usar no planejamento da fase. Então o que nós precisamos fazer agora é escolher todos os pontos. que nós queremos aqui. Então, aproveitando para a gente poder tomar as nossas decisões, entre a criptografia, ele escolheu a decisão do Argon, eu vou escolher aqui a opção B, com o Argon ID, acho que é bom colocar não só o B, mas como a opção, uma pequena descrição, acho que isso está relevante.

**[08:50]** Já aqui da biblioteca, eu quero usar a opção B, Olha ele tentando o que é o co-pilot. Eu quero o B. Para o caso do refresh token, ele está recomendando a opção A de rotação, que cada refresh token gerado vai gerar um novo par de access e refresh token. Os antigos vão ser invalidados. Se o antigo está detectado, todos os tokens que foram gerados por aquele usuário são revogados. Então eles são armazenados em Fresh Tokens Table no Postgres.

**[09:41]** Então isso aqui é interessante porque ele sempre vai armazenar todos no banco de dados. Ok, essa estratégia acaba indo de encontro com o modo Stateful, que nós queremos guardar estado, porque nós queremos mais segurança. Para esse projeto, ótimo, a decisão A, que outras aqui envolveriam. mas implementações acho que não é necessário. O melhor é que as outras que ele colocou não são mais complexas, não. Na verdade, essa é a mais complexa, mas vai ser a mais segura. Para a confirmação do e-mail do fluxo, requer que seja enviado o e-mail para confirmação, então a escolha entre um token JWT ou token opaco.

**[10:31]** Aqui é token opaco, não precisa nem pensar, não precisa JWT nesse caso. A estrutura de envio de e-mail pode usar, obviamente, O pacote aqui do Nest, que já está integrado, E provavelmente ele deve ter escolhido ela, a opção. A opção A, então eu vou colocar ela aqui também. Então, tem o sumário, que aqui o Copilot vai me ajudar, com O Next Edit, ótimo. Estava esperando que ele fizesse isso. Então, nós temos o nosso documento. Com essas decisões técnicas. Claro que eu fiz aqui decisões que eu já tinha ideia do que ia ser gerado, Mas isso aqui convém fazer mais perguntas, mais interações.

**[11:27]** Então aqui nós já estamos finalizados com Todas As decisões tomadas, agora nós podemos planejar a nossa fase.

---

← [Criando skill de research](../m08-projeto-pratico-workflow-base/fc08-m08-a03-criando-skill-de-research.md) · [Visão geral da skill de planejamento da implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a05-visao-geral-da-skill-de-planejamento-da.md) →
