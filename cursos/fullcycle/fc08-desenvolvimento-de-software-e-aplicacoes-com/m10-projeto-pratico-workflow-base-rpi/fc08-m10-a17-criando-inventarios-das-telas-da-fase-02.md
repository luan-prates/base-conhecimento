---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 17
titulo: "Criando inventários das telas da fase 02"
duracao: "15:06"
status: transcrita
conteudo_id: 17955
video_id: "9581d325-49ad-4dc2-9fb7-353e376de67a"
temas: []
---

# Criando inventários das telas da fase 02

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Criando arquivo de decisões técnicas da fase 02 de frontend](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a16-criando-arquivo-de-decisoes-tecnicas-da-fase-02.md) · [Planejamento o contexto da fase 02 de front-end](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a18-planejamento-o-contexto-da-fase-02-de-front-end.md) →

## Resumo da plataforma

### Dependência entre decisões técnicas, capacidades e inventário de telas
O inventário de telas não começa pelo layout; ele começa pelo escopo funcional já definido. As capacidades da fase e o documento de decisões técnicas delimitam quais fluxos realmente pertencem à implementação atual, como cadastro, login e recuperação de senha. Esse rastreamento evita que o frontend invente telas fora do plano ou deixe de mapear telas necessárias para uma capacidade já aprovada.

### Referência do Figma no `CLAUDE.md`
Retomando a fundação de IA do frontend, o `CLAUDE.md` pode carregar um índice com o `File Key` do Figma e um mapa de frames relevantes. Isso elimina instruções repetitivas a cada execução e dá à skill um ponto de entrada estável para localizar páginas, biblioteca de componentes, tipografia, cores, radius e ícones. Sem essa referência explícita, ter acesso ao servidor MCP não basta: o agente precisa saber qual arquivo consultar e onde cada grupo de artefatos está organizado.

### Qualidade do modelo afeta a leitura do design
A execução do Screen Inventory depende de interpretação de design, não apenas de extração mecânica. Um modelo com melhor reasoning consegue detectar inconsistências como placeholder incorreto em campo de senha, textos suspeitos e lacunas de fluxo antes da implementação. Isso reduz retrabalho porque a divergência pode ser levada para validação e resolução, em vez de virar código errado que precisará ser corrigido depois.

### Identificação de telas candidatas e explicitação do que não existe
Mapear telas candidatas inclui tanto as telas encontradas quanto as ausentes. Quando o fluxo pergunta por telas intermediárias, estados de sucesso ou erro e variantes de confirmação, responder explicitamente que essas telas não existem impede que o agente as fabrique por inferência excessiva. Em workflows guiados por IA, ausência não declarada costuma virar ambiguidade, e ambiguidade frequentemente vira implementação indevida.

### Seleção do subconjunto de telas da fase
Nem toda tela detectada entra no escopo da fase. Aqui, o recorte operacional seleciona apenas cadastro da conta, login e reset de senha, deixando o restante fora da implementação atual. Essa filtragem consome mais instrução e possivelmente mais tokens, mas produz um inventário mais preciso porque cada tela aprovada ou descartada passa a ter uma decisão explícita.

### Token drift e consistência com o design system
Depois da identificação inicial, a verificação de token drift compara o que foi lido do Figma com padrões já conhecidos do design system. Nem toda diferença textual representa drift real; alguns nomes são apenas padrões de mapeamento aceitos. Essa etapa serve para separar divergência estrutural de variação nominal, evitando falso positivo antes da geração do inventário.

### Geração do inventário por tela com subagentes
Lembra dos subagentes já definidos no workflow: aqui eles são despachados por tela. Cada subagente recebe capacidades da fase, caminhos existentes do design system e o node correspondente do Figma para produzir um inventário local; depois o processo consolida resultados, faz validação cross-screen e registra questões abertas. Esse particionamento reduz carga de contexto e melhora a rastreabilidade do que foi decidido em cada tela.

### Questões abertas como insumo de validação
O inventário não é apenas uma lista de componentes; ele também registra problemas que precisam subir para `Plan Validate`. Exemplos típicos são tela de confirmação de conta incompleta, ausência de tela de nova senha, links apontando para rotas fora do escopo e falta de estados de loading e erro. Essas observações transformam o inventário em artefato de controle de qualidade, não só em catálogo visual.

### Classificação dos componentes por comportamento
Cada componente inventariado recebe um papel arquitetural associado ao seu comportamento. Um `signup form` pode ser `server connected` porque depende de submissão e integração com backend; um `card` pode ser apenas `presentational`; um `back arrow` tende a ser `local interactive` por envolver navegação e JavaScript. Essa classificação orienta implementação, testes e reaproveitamento, além de indicar se o componente já existe no design system do projeto.

### Relação entre tela, capacidade e rota
O inventário final conecta três dimensões que precisam permanecer alinhadas: a tela do Figma, a rota do frontend e a capacidade do `Project Plan`. Quando a tela de cadastro cobre a capacidade de cadastrar usuário com e-mail e senha, o documento deixa claro quais componentes participam da entrega e qual parte do plano está sendo atendida. Esse vínculo prepara o próximo `plan context`, que passa a combinar decisões técnicas com evidência concreta de interface.

## Transcrição

**[00:00]** Nesta aula, nós vamos chamar a skill de inventário das telas, a skill de inventário, para que nós já tenhamos todo o documento dos componentes a serem implementados, as telas que precisam ser implementadas. Como eu falei na última aula também, nós temos que ter um documento de decisões técnicas, porque logo aqui em cima nós vamos ter a parte do login. Vamos ter as capacidades cobertas. Então, ele rastreia exatamente essas capacidades para identificar quais telas ele precisa trabalhar. Nós já temos ali o cadastro de usuário e senha, login, tela de cadastro, confirmação, recuperação de senha.

**[00:50]** Então, o Screen Inventory, que é essa skill que está aqui, ela vai fazer essas perguntas inicialmente. No Cloud MD do Next.js, eu adicionei um índice para que a gente não tenha que ficar colando esse link ali na hora de chamar a skill. Então, eu coloquei esse Figma File Structure and Keys com o File Key do arquivo de design do Figma e um Frame Map para falar que a parte aqui dos componentes reusáveis está na Components Library. As páginas estão na versão componentes. Aí tem a parte de typography, color main, radius, porque ele consegue inferir isso. Então aqui nessa parte que eu chamei de componentes, nós vamos ter o typography, radius, o color main, que inclusive poderia ser atualizado, porque agora nós temos uma faixa de cores de azul, então temos aqui em ícones o Material Icon, então eu coloquei esses nomes aqui dos frames, porque ele consegue identificar facilmente. Vamos para o Cloud Code, então vou chamar o Screen Inventory da fase 2 de FrontEnd.

**[02:09]** Isso aqui vai ser relevante por conta do slug, porque ele vai cair justamente nesse arquivo e já vai buscar algumas coisas. Então, aqui é uma recomendação de você usar o modelo melhor que você tenha à disposição. Quanto mais thinking, tokens ou um modelo com reasoning melhor, vai dar um resultado melhor. Porque ele vai fazer essa comunicação com o Figma, vai entender problemas que podem estar lá no design enquanto ele está fazendo a execução. Aqui tem um problema de nome do label. Nós temos aqui na verdade do placeholder do input.

**[02:56]** No password eu tenho um Enter your email. Então, ele poderia, não vou colocar nem deveria, ele poderia já identificar essa situação e não implementar isso aqui de forma errada, para que a gente tenha que fazer uma correção depois. Deixa eu ver se tem mais alguma outra coisa. Eu acho que tinha algum outro detalhe de texto também, mas a ideia é que ele identifique essas coisas através desse... Screen Inventory, e que lá na frente, Depois que eu faço a validação e vou para a etapa de resolução, que ele fale, olha, identifiquei isso aqui, você quer implementar da forma que está ou quer fazer a correção?

**[03:50]** Então, ele vai fazer a inferência. As telas candidatas. Temos aqui a tela de cadastro, que vai para a rota de sign up, a tela de login, de confirmação. De Forgot Password e de Reset dá 100. Então, ele está pedindo que eu coloque essas URLs. Então, eu vou falar para ele que, como ele já tem acesso... Na verdade, ele não tem acesso. Eu fiz até... foi bom ter feito dessa forma, porque eu vou restaurar aqui a conversa. Eu vou falar assim, use a referência do Figma do...

**[04:42]** Next FrontEnd CloudMD. A gente viu ali o primeiro resultado porque ele não conseguiu bater no Figma. Ele não sabe qual é o arquivo que ele tem que bater. Ele tem o servidor MCP, mas ele tem que saber para onde. Então, quando ele usar esse arquivo aqui, inclusive ele vai carregar algumas... ser forçado a carregar as definições ali do Next e vai entender o que ele tem que pegar. Então, ele vai mostrar aquele mesmo resultado. Porque eu preciso validar quais as telas que eu vou implementar, e também tem duas telas que não estão construídas, que é a tela de confirmação da senha, ou melhor, a confirmação da conta, depois eu faço a criação, e quando eu faço o reset password, deveria ter a tela para poder redefinir a senha também, não temos essas duas.

**[05:35]** Então, vamos ver como ele vai demonstrar. Isso aqui na resposta. Pronto. Temos aqui agora uma resposta bem diferente. Essas surpresas acontecem na aula. Ele não conseguiu fazer aqui a autenticação, então vou ter que fazer um barra MCP e me autenticar novamente. Aconteceu alguma atualização que quebrou aqui o alfa do Figma. Então, pronto. Então agora aqui é rodar novamente. Vou fazer um... restore e rodar de novo. Agora nós temos aqui o resultado inicial. Então, temos aqui a tela de cadastro, a tela de login, a de confirmação de senha, a de recuperação da senha e de redefinição da senha.

**[06:36]** Todas essas foram encontradas. Existe uma tela intermediária? Verifique seu e-mail após a confirmação de recuperação da senha? Não. Não existe. Existe uma tela intermediária após o cadastro, verificação de e-mail? Não, não existe também. A tela de confirmação da conta exibe estado separado, sucesso ou erro como variantes do mesmo Node Figma ou são telas distintas? Aqui nós não temos essas telas. Não temos essas telas. Vai chegar o momento que nós vamos ter que definir quais telas que vão ser implementadas.

**[07:27]** Aqui logo de cara nós já informamos o que não existe. E são esses detalhes que fazem a diferença, porque depois de uma implementação, se você não informa, ele pode tentar criar essas telas. Bom, ele já foi para a parte de coletar as URLs. Eu vou falar aqui para ele. Nós só vamos implementar as telas de...

**[08:16]** Cadastro da conta, tela de login e reset da senha. Pegue as telas no Figma. O restante não iremos implementar agora. Posso passar essa opção, obviamente aqui eu gasto mais tokens, mas se torna também mais confortável. Eu poderia passar cada informação de cada tela e falar, essa aqui eu não vou implementar. Isso aqui vai fazer a diferença. Agora ele está aqui na etapa, ele passou a primeira etapa de identificar as telas, ele chegou na etapa de token drift, ele identificou que batem, não temos diferença, apesar de que ele colocou aqui esse texto fonte N, que são padrões de mapeamento conhecidos, então não é drift.

**[09:15]** Então agora nós vamos ter aqui a pasta de inventário com o arquivo que tem no topo. Aqui uma descrição, a data está pendente, quais são as telas, são três que nós vamos manipular, e a parte do progresso. Então cada tela tem o seu node ID, está pendente, temos os logs aqui do que foi decidido, e aí ele faz o dispatch de um subagente por tela, como nós tínhamos visto. Então vão ser três, eu posso agora com essa nova... essa nova interface aqui, eu posso ver o que o ciberagente está processando.

**[10:11]** Ele vai fazer o inventário da tela de cadastro. Então, aqui é o que está sendo passado para ele. Ele tem as capacidades da fase, os design system paths existentes, uma já até terminou, eu acho. Ficou somente a do forgot password. Aí depois, ele vai processar os retornos, nós vamos... ter possíveis decisões a serem tomadas, e ainda tem uma validação cross -screen, o sumário e as questões abertas. Pronto, temos aqui o inventário gerado. No final, ele colocou algumas questões para o Plano Validate olhar.

**[10:58]** Tela de confirmação de conta ficou incompleto, tela de logout não temos nessa fase, isso é importante, porque nós... Temos o sair, mas como que isso vai ser feito? Porque isso vai ser numa tela posterior quando o usuário está dentro do sistema, ali no menu na parte da direita. Tela de nova senha não está presente. Os links de termos e privacy apontam para rotas fora do escopo. Ele identificou esses detalhes. Onde que temos isso aqui, né? Da tela de cadastro.

**[11:49]** Falta de estados de loading e erro nas telas. O outputter do forgot password com o texto signup. Suspeito. Deveria ser signin. Então, esse tipo de coisa poderia ser signin aqui. Tá errado, né? Nove componentes novos detectados. Então, ele já coloca alguns. Enfim, e a partir disso aqui também... nós podemos gerar um novo research, caso eu identifique alguma coisa, e atualizar o inventário também.

**[12:37]** Então, isso aqui ajuda muito o processo a ser mais meticuloso. Como que o arquivo vai ficar? Dá para a gente poder ter o preview disso, que vai ser melhor. Então, eu tenho os componentes identificados, por exemplo, o signup form é um server connected. O card é apenas presentational. Não tem nada. O back arrow já é um local interactive. Ele vai acabar tendo a navegação. Então tem JavaScript envolvido. Então ele coloca se nós já temos esse componente. O que nós já temos aqui que eu não lembro de cabeça? Nós já temos um off-footer aqui, na verdade. O card já existe?

**[13:33]** O app já existe. Então, o card é um componente que já está no design system do nosso projeto. Ele coloca aqui quando está e quando não está. Ele cria todo o inventário. Aí vem o único verbo. Nós temos que cadastrar o usuário com o e-mail 100. Vai envolver o componente de formulário mais o submit do botão. E a capacidade coberta no Project Plan é o cadastro de usuário com o e-mail 100. Então tem as observações em relação a isso. E aí vem a... Essa aqui foi a tela de cadastro, foi a primeira tela, aí vem a segunda, a mesma coisa, os componentes, aí vem a terceira tela, aí nós temos a capacidade do planejamento do projeto, o que está sendo coberto e qual tela envolvida.

**[14:40]** Então tem um sign-up aqui quando eu estou com o cadastro do usuário. O login vai ser pelo barra login, coberto aqui por esses componentes. E aí vem as questões em aberto. Então esse documento aqui vai ser como vai ser a base. E agora nós podemos gerar o plain context. Ele vai considerar as decisões técnicas e esse inventário também e nós vamos ter um resultado diferente.

---

← [Criando arquivo de decisões técnicas da fase 02 de frontend](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a16-criando-arquivo-de-decisoes-tecnicas-da-fase-02.md) · [Planejamento o contexto da fase 02 de front-end](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a18-planejamento-o-contexto-da-fase-02-de-front-end.md) →
