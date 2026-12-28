---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 8
titulo: "Prova dos noves - Usando a IA crua"
duracao: "09:55"
status: transcrita
conteudo_id: 17648
video_id: "daca04b4-5b94-43f7-98db-1f380586f207"
temas: []
---

# Prova dos noves - Usando a IA crua

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Guia de instalação do Docker](../m07-projeto-pratico-workflow-base/fc08-m07-a07-guia-de-instalacao-do-docker.md) · [A fundação de IA que vamos implementar](../m07-projeto-pratico-workflow-base/fc08-m07-a09-a-fundacao-de-ia-que-vamos-implementar.md) →

## Resumo da plataforma

### IA crua produz volume, não necessariamente qualidade
Modelos atuais conseguem gerar muito código a partir de prompts curtos, especialmente em stacks populares como Node.js, TypeScript, NestJS e Next.js. Esse desempenho cria a impressão de que basta descrever uma feature em alto nível para obter uma implementação pronta e confiável. O problema é que a IA preenche lacunas com inferências próprias: escolhe bibliotecas, estrutura módulos, define fluxos e cria testes sem que essas decisões tenham sido explicitamente validadas. O resultado pode parecer completo, mas já nasce com decisões arquiteturais questionáveis.

### Prompt genérico delega decisões demais
Pedir “implemente a fase de autenticação com boa arquitetura, boas práticas e todos os testes” transfere para a IA decisões que deveriam estar sob controle de engenharia. Retomando o planejamento do StreamTube, a IA inferiu ORM, estratégia de autenticação, estrutura de módulos, criação automática de canal para usuário e até testes end-to-end. Isso mostra capacidade de síntese, mas também mostra o risco: a ferramenta passa a decidir detalhes estruturais do sistema com base no treinamento, não no contexto real do projeto. Quanto mais aberto o prompt, maior a chance de a implementação refletir defaults genéricos em vez de critérios do time.

### Inferência automática pode introduzir dependências obsoletas
A IA tende a recorrer a soluções recorrentes no seu histórico de treinamento, mesmo quando já existem abordagens mais atuais. No caso analisado, ela adicionou `PassportModule` para um fluxo em que o `JwtModule` já seria suficiente, caracterizando overengineering. Esse tipo de escolha não quebra o sistema imediatamente, mas aumenta complexidade, superfície de manutenção e acoplamento com padrões antigos. Em projetos modernos, a revisão dessas dependências é obrigatória porque “funcionar” não é o mesmo que “estar adequado”.

### Código plausível pode conter erros de contrato
Uma implementação gerada automaticamente costuma ser coerente na aparência: módulos organizados, endpoints criados, entidades definidas e fluxo completo de autenticação. Mesmo assim, erros centrais podem aparecer em contratos básicos, como um login que recebe `id`, `email` e status de confirmação em vez de credenciais de autenticação. Esse tipo de falha é perigoso porque o código parece sofisticado o bastante para passar em uma leitura superficial. A validação precisa descer ao nível de entrada, saída, regras de negócio e consistência do caso de uso.

### Teste em grande quantidade não garante verificação real
A IA também produz muitos testes com facilidade, mas quantidade e extensão não significam cobertura útil. Quando um teste de unidade faz mock de todos os serviços relevantes, ele deixa de verificar os comportamentos críticos do componente, como a geração real de JWT com assinatura correta. O efeito é um conjunto de testes visualmente impressionante, porém incapaz de detectar defeitos importantes. Teste bom não é o que ocupa centenas de linhas; é o que falha quando o comportamento essencial quebra.

### Acoplamento incorreto entre serviço e HTTP degrada a arquitetura
Usar exceções orientadas a HTTP dentro da camada de serviço mistura regra de negócio com detalhe de transporte. Em NestJS isso pode até parecer natural, porque o framework oferece essas abstrações prontas, mas a consequência é um serviço menos reutilizável e mais acoplado à interface web. A camada de serviço deve expressar erros de domínio ou de aplicação; a tradução para HTTP pertence à borda da aplicação, como controllers ou filtros. Quando a IA ignora essa separação, ela acelera a entrega ao custo de piorar a arquitetura.

### Nem a execução automática garante validação completa
Retomando o fluxo gerado, a própria implementação indicava que os testes end-to-end exigiam Postgres, embora o ambiente já tivesse Postgres disponível. Isso revela outro padrão comum da IA crua: ela monta artefatos que parecem prontos, mas não necessariamente fecha o ciclo de execução e validação. O mesmo vale para infraestrutura auxiliar, como a inclusão de `MailHog`, uma ferramenta conhecida, porém desatualizada e sem manutenção recente. A geração automática resolve o caminho mais provável, não o caminho mais adequado.

### Velocidade de geração acelera a criação de débito técnico
Antes da automação generativa, degradar um projeto exigia mais tempo de implementação manual. Agora, em poucos minutos, é possível introduzir decisões ruins em autenticação, testes, infraestrutura e organização modular ao mesmo tempo. Esse ganho de velocidade amplia tanto a produtividade quanto o potencial de dano. Sem fundação prévia — contexto, padrões, restrições e critérios de qualidade — a IA vira um multiplicador de débito técnico.

### Uso profissional de IA exige fundação explícita
As aulas anteriores já estabeleceram a importância de contexto, regras e workflow orientado por engenharia; aqui aparece a prova prática do porquê isso é necessário. A IA ajuda mais quando recebe limites claros sobre arquitetura, dependências permitidas, estratégia de testes e critérios de implementação. Sem essa fundação, ela usa o que “parece certo” segundo o treinamento e entrega um sistema plausível, porém inconsistente com o padrão esperado do projeto. O uso profissional da ferramenta começa quando a geração deixa de ser delegação cega e passa a ser execução guiada.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer o uso da IA crua. Nós sabemos que nós não devemos usar dessa forma, mas devemos entender o que vai acontecer ao usar a IA de forma crua. Olha, nós temos o modelo OPUS 4.6 com 1 milhão de tokens, que já foi liberado pela Antropic, 1 milhão de tokens, 5 vezes mais do que estava disponível, que era os 200 mil. Isso está liberado até no modelo SONNET. Aplicações Node, TypeScript, JavaScript são muito mais manuseadas de forma correta pela IA. Eu posso pedir algo para a IA de uma forma bem singela e ela vai conseguir desenvolver a feature. Mas nós vamos ver o que ela vai acabar fazendo. Esse é o ponto.

**[00:55]** Então eu tenho aqui no index o project plan e tem o planejamento geral eu tenho fases nós vamos ver isso aqui com calma só estou mostrando de forma antecipada eu tenho a fase número 2, que é a que começa o desenvolvimento, que a 1 é de configurar o ambiente, que é o que nós estamos fazendo, mas aqui começa cadastro, login, gerenciamento de conta. Então eu tenho um prompt. Eu vou pedir para que ele implemente a fase 2 do documento, a parte da autenticação. Quero implementar toda a fase, mas somente o back-end. Pense numa boa arquitetura, use boas práticas de Node.js e TypeScript e crie todos os testes possíveis, valide todos os cenários. Não é assim que a gente deve pedir para a IA e ela vai conseguir fazer? Vou ativar o modo planning e vamos ver o que vai acontecer. Como eu estou com o bypass nas permissões, ele já vai criar o plano vamos ver o que vai ser gerado ele acabou de gerar o plano olha só tem o contexto exatamente ele viu ali no arquivo do planejamento geral streamtube é uma plataforma de vídeos A fase 1 está concluída, que é a definição do setup, ele entendeu assim. Não tem nenhum RM, ou ALF, ou banco configurado. Então ele vai usar ou type o RM, tomou a decisão por ele, a autenticação usando o spasport, validação, configuração do próprio nest para ler.

**[02:39]** As senhas serão administradas pelo Bcrypt e tem até um serviço de e-mail que ele vai usar. Colocou a estrutura de módulos que ele vai criar, olha só. Tem os specs, ele vai criar um teste do serviço, vai até criar o canal, ele já inferiu que tem que ser criado um canal quando um usuário vai ser criado. Tem teste do serviço de autenticação, teste do controller, estratégias de refresh token, Isso está implícito também, ele inferiu. E até um teste end-to-end. Tem a tabela do banco de dados de usuário, tabela de channels e os endpoints. Olha quanta coisa ele conseguiu fazer com aquelas quatro linhas que eu coloquei. Ele está pedindo aqui Eu posso dar autorização para ele fazer um ClearContext que vai dar 4% e fazer um BypassPermission. Então, bora lá. Vamos ver o que vai acontecer. Pronto, a IA terminou de fazer toda a implementação. Olha só o que ela acabou gerando. Infraestrutura, alterou os arquivos, até mesmo fez um update lá no...

**[03:57]** Compose.yml, fez parte de configuração, banco de dados, entidades, a parte de módulos, que é um conceito bem fundamental no Nest, criou todos esses endpoints, provavelmente trabalhando com boas práticas do REST, preocupou com a parte de segurança, fez testes e verificações. Veja essa frase. Os testes, o grupo de testes end-to-end está pronto. Requer Postgres para rodar. Postgres estava disponível. Então, ele nem rodou o end-to-end que está aqui. Provavelmente ele criou de forma correta. Vou até tirar o Cloud Code daqui. Então, ele está fazendo aqui todo o fluxo. Registrar, confirmar, login, refresh, logout.

**[04:51]** Aqui no docker-compose, ele criou mais um serviço que é esse mail-hog. Ah, legal, tem um serviço para que a gente possa testar o envio de e-mail local. Porém, esse serviço já foi depreciado. Ele não é mantido há mais de quatro anos. Existe um outro que substitui ele e outros também que podem ser utilizados. Então, veja, ele pegou porque está lá no treinamento dele. Vamos dar uma olhada no código. Então, nós vemos que nem tudo está tão bom quanto parece. O módulo de autenticação, que é um dos principais... Esse Alph Service, onde está concentrado tudo. Tem registro de usuário. Vamos ver o login. O login que deveria receber e-mail e senha, ou e-mail e password, está recebendo id, e-mail, e se o e-mail está confirmado. Estranho isso, né? Mas aqui nós vemos geração de token.

**[05:51]** Aqui em cima, nesse serviço, temos os serviços que esse está utilizando. Então, tem até aqui o JWTService, que em algum lugar ele está fazendo a geração de tokens com ele. Então, esse sign aqui, ele acaba gerando accessToken, refreshToken, esse método de generateTokens. Vamos olhar o módulo que carrega todos esses serviços. Então, eu tenho o JWTmod, mas tem esse PassportMod, que é uma biblioteca da comunidade Node, que tem também para o Nest, mas ela é uma biblioteca que não é necessária para a gente trabalhar com o JWT aqui. Apenas essa aqui é necessária. Então, ele está fazendo overengineering em uma forma antiga de se trabalhar que não é mais necessária.

**[06:40]** Exatamente por conta que o treinamento dele é de versões mais antigas do NestJS apesar de nós termos criado uma aplicação mais atual. Então, nós já vemos aqui que ele pode ter tomado várias decisões que não são mais atualizadas. Vamos dar uma olhada nos testes desse Auth Service. Nós vimos lá que ele usa vários serviços. Ele usa User Services, Channels Services, JWT Services, e aí ele já começa a fazer mocs de usuário, fazer mocs dos serviços. ele está fazendo mock de todo mundo nesse teste de unidade então na verdade ele não está fazendo teste principalmente desse cara nós tínhamos que ver se o token jwt está ok e aferir se está sendo gerado com assinatura certinha mas tudo é mock então esse teste aqui ele é inútil na verdade ele criou um teste lindo 425 linhas quando olhar poxa se lança uma uma falha aqui de AuthorizationException, se o RefreshToken não dá match. E aqui já tem um problema, pela experiência que eu tenho com o Nest, ele está utilizando exceções dentro da camada de serviço que aponta para o HTTP, isso aqui já está errado. Então o ponto é que o meu projeto, em três minutos, que ele demorou mais ou menos para implementar isso, já tem uma série de questões, uma série de débitos técnicos.

**[08:14]** Então, nós não devemos desenvolver dessa maneira. Imagina, em duas semanas, desenvolvendo features exatamente dessa forma aqui, o estrago que você não vai fazer. Antes, um desenvolvedor demorava muito tempo para estragar o projeto. Agora, em alguns dias, você já pode ter vários problemas que vai ser muito complicado de solucionar. Eu vou disponibilizar o histórico dessa implementação. Dá para exportar? Eu vou pegar todo esse contexto, tudo que ele fez, porque ele ficou rateando, ele não usou Docker em nenhum momento, apesar dele ler o arquivo. Eu vou adicionar juntamente com toda essa implementação numa brand separada, no código-fonte do projeto. Então você vai poder avaliar o passo a passo. Ele deu muita volta para poder rodar, ficou fazendo várias coisas, perdendo tempo e jogando Token fora desnecessário.

**[09:11]** E é interessante porque esses modelos mais conhecidos, eles são muito bem treinados nessas tecnologias mais voltadas para a web, mais utilizadas como Node, PC, Nest, Next.js. Então se você pede uma coisa, ele já sabe alguns fundamentos, mas isso não significa de fato e vai gerar algo que seja bom. Nós vimos aqui só alguns lugares que já tem uma série de problemas. Então, se é uma ferramenta ainda que consegue nos ajudar, que ela está mais bem treinada, nós devemos ter essa fundação definida para criar o nosso resultado esperado e utilizar essa ferramenta de modo profissional, que é o que nós esperamos.

---

← [Guia de instalação do Docker](../m07-projeto-pratico-workflow-base/fc08-m07-a07-guia-de-instalacao-do-docker.md) · [A fundação de IA que vamos implementar](../m07-projeto-pratico-workflow-base/fc08-m07-a09-a-fundacao-de-ia-que-vamos-implementar.md) →
