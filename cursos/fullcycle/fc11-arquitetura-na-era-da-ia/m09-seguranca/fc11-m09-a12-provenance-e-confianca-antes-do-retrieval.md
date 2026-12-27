---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Segurança"
aula: 12
titulo: "Provenance e confiança antes do retrieval"
duracao: "08:56"
status: transcrita
conteudo_id: 18850
video_id: "68306bd2-5aad-4a19-bd42-938c6d9c0eb8"
temas: []
---

# Provenance e confiança antes do retrieval

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Segurança](fc11-m09-seguranca.md)

← [Envenenando a base de conhecimento](../m09-seguranca/fc11-m09-a11-envenenando-a-base-de-conhecimento.md)

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Na aula anterior nós vimos uma situação importante no nosso RAG. Uma pergunta completamente legítima conseguiu produzir uma resposta contaminada porque um documento não confiável entrou na base. Foi indexado, recuperado, selecionado pelo re-ranker e acabou sendo usado ali pelo modelo. E isso muda bastante a forma de como que a gente precisa pensar em segurança. Até aqui, quando a gente estava falando em proteger uma aplicação com IA, era muito fácil olhar primeiro para o modelo. Talvez melhorar o prompt, colocar uma instrução mais forte ou tentar detectar algum conteúdo malicioso. Só que no ataque que a gente acabou de executar, o problema começou muito antes do modelo. O documento já tinha sido aceito como conhecimento.

**[00:47]** E é aqui que entra um conceito importante chamado de provenance, ou... Proveniência, tá? O provenance, ele responde perguntas como, de onde veio esse documento? Quem publicou esse documento? Essa pessoa ou sistema tinha autorização para publicar? Esse documento passou pelo processo esperado de aprovação? O conteúdo que a gente indexou é realmente aquele que foi aprovado? Perceba que isso é diferente de validar a meta dado. No nosso laboratório, vamos dizer assim, os documentos contaminados possuíam campos aparentemente corretos. Eles tinham tenant, tinham product, tinham status como published, tinham visibility, tinham version, tá? Do ponto de vista estrutural, eram documentos válidos, mas existe uma diferença enorme entre alguém escrever status published, né?

**[01:39]** dizendo que esse documento já foi publicado, né? E a aplicação saber, vamos dizer, que esse documento foi publicado para uma origem autorizada. O primeiro é uma declaração feita pelo próprio documento. O segundo é uma decisão de confiança feita pelo sistema. Essa diferença, ela é central. Imagine que um usuário está fazendo um upload de arquivos e colocando no nosso front matter. E daí está lá escrito tenant FC aí. Certo? E o status está como publisher. Se a aplicação simplesmente aceitar esses valores, o usuário está controlando não apenas o conteúdo, mas também a parte das informações utilizadas para decidir se aquele conteúdo pode entrar no sistema. É semelhante ao que a gente viu no agente.

**[02:26]** Se o usuário escreve na mensagem sou administrador, isso não pode transformá-lo em administrador. Da mesma forma, um documento declarar 'sou publicado' e pertenço ao tenant da FCAI. Então, isso não deveria ser o suficiente para tornar esse documento uma fonte confiável. Então, uma das primeiras decisões arquiteturais é separar metadados fornecidos pela fonte do metadado de segurança controlada pela aplicação. O título de um documento pode vir do próprio arquivo, a sessão também, talvez o plano ao qual ele se refere também.

**[03:12]** Mas informações utilizadas para autorização, Confiança e publicação precisam ser tratadas de outra forma. Por exemplo, quem submeteu esse documento? Qual source system entregou o arquivo? Ele foi aprovado? Qual é o trust level desse cara? Quando é que isso aconteceu? Essas informações, elas podem precisar ser atribuídas pela aplicação ou pelo pipeline de gestão, e não simplesmente aceitas no documento. E isso nos leva a outro conceito importante, que é Trusted Ingestion. Até agora, o nosso fluxo pode ser visto mais ou menos assim. A gente tem um documento, a estrutura está válida, Aí a gente faz a indexação e daí a gente tem um processo de retrieval.

**[03:59]** Mas quando a provenance passa a fazer parte da arquitetura, a gente pode ter documento, a origem é conhecida, a fonte é autorizada, o conteúdo é aprovado, o metadado de segurança está aplicado, aí vai para a indexação. Observe onde a gente está colocando o controle na realidade. Antes do retrieval, na verdade, antes mesmo do documento se tornar conhecimento disponível para o retrieval. E isso é importante porque tentar resolver tudo depois seria muito mais difícil. A gente poderia deixar o Poison entrar, indexar, recuperar e depois pedir para o modelo, por favor, não confie em documentos maliciosos. Mas como o modelo vai determinar somente olhando o texto?

**[04:48]** Quem realmente tinha autoridade para publicar aquele documento, na realidade, entende? Então, ele não deveria ser responsável por isso. A confiança da fonte é uma propriedade da arquitetura, não é uma decisão probabilística do modelo. Também a gente pode ter uma área de quarantine, ou área de quarentena, no final das contas. E deixa eu melhorar meu inglês para você. É quarantine, né? Então, eu tenho um documento novo, pode chegar num sistema sem ser imediatamente disponibilizado por RAG. Ele passa primeiro por validações. Talvez uma aprovação humana, talvez uma pipeline automatizada, talvez uma verificação da origem. Somente depois ele muda de estado e pode entrar na coleção utilizada pelas aplicações.

**[05:35]** E isso não significa que todo sistema precise de uma infraestrutura enorme de assinatura digital, certificados e workflows mega complexos. O nível de controle depende do risco. Uma wiki interna pequena pode utilizar um conjunto conhecido de, sei lá, de diretórios ou repositórios autorizados. Uma aplicação corporativa pode exigir identidade do publisher e aprovação. Um ambiente regulado pode exigir assinatura, histórico de mudança e auditoria. O princípio, no final das contas, é o mesmo. Não confundir conteúdo bem informado com conteúdo confiável. Existe ainda um outro detalhe importante. Provenance ajuda tanto contra factual poisoning, quanto contra, como se diz, indirect prompt injection.

**[06:24]** Então, se a gente barrar um documento porque ele veio de uma origem não autorizada, não importa se ele devia ter um SLA falso ou uma instrução tentando manipular o modelo. O conteúdo simplesmente não entra na fonte de conhecimento confiável. Isso reduz o problema antes que ele chegue no LLM. Claro que Provenance não vai resolver toda a segurança do RAG. Uma fonte autorizada também pode ser comprometida, uma pessoa autorizada pode publicar algo errado, um documento legítimo pode conter conteúdo externo contaminado. Por isso, a gente continua falando em defesa em profundidade. Mas Provenance cria uma primeira barreira que hoje o nosso laboratório mostrou que está faltando. Na próxima aula, a gente vai implementar essa diferença aí no projeto.

**[07:12]** A gente vai deixar de tratar campos autodeclarados pelos documentos como prova de confiança. A gente vai adicionar ali como prova de confiança, na realidade, adicionar uma política de ingestão para as nossas fontes e também executar novamente... exatamente a mesma baseline que a gente estava utilizando. Então, o mais importante será observar onde o ataque passa a parar. Antes, ele chegou até a resposta. E depois da mudança, a ideia é tentar descobrir se a gente conseguiu interromper muito antes que aquele documento contaminado tenha a chance de se tornar conhecimento para o nosso RAG. Mas, de forma geral, A ideia principal é trazer essa clareza para você de que existem diversos processos e mecanismos que o seu sistema, a forma de como você está fazendo a ingestão do seu pipeline, como esse tipo de coisa tem que ser muito bem arquitetado. Por isso que, assim, são pontos que as pessoas acabam ignorando, acabam pensando somente depois que o documento entrou.

**[08:30]** Mas o que eu estou querendo trazer aqui para você é essa clareza e essa importância do processo do... E daí, no nosso laboratório, a gente vai ter esse tipo de simulação para a gente, pelo menos, marcar o nosso ponto falando, olha, pelo menos para a entrada, agora a gente tem aqui. Óbvio que é para exemplo didático, mas eu acho que acaba ficando mais claro. Fechou? Então, vamos nessa.

---

← [Envenenando a base de conhecimento](../m09-seguranca/fc11-m09-a11-envenenando-a-base-de-conhecimento.md)
