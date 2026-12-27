---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 25
titulo: "Testando fase 02"
duracao: "13:55"
status: transcrita
conteudo_id: 17900
video_id: "47f28836-e2ee-4302-abc0-6cf903d77654"
temas: []
---

# Testando fase 02

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Executando as correções da fase 02](../m08-projeto-pratico-workflow-base/fc08-m08-a24-executando-as-correcoes-da-fase-02.md) · [Feedback da fundação de IA pós implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a26-feedback-da-fundacao-de-ia-pos-implementacao.md) →

## Resumo da plataforma

### Pré-checagem do ambiente e inspeção do banco
Testes manuais confiáveis começam com a confirmação de que o banco está no estado esperado. Retomando o uso do MCP do Postgres, a verificação das tabelas vazias evita falsos positivos e falsos negativos causados por resíduos de execuções anteriores. Isso é especialmente importante quando testes automatizados podem ter falhado e deixado dados persistidos. A inspeção assistida por ferramenta reduz trabalho operacional e elimina a necessidade de escrever SQL manual para conferências simples.

### Subida da aplicação e validação inicial da API
Com as migrations já aplicadas e o banco limpo, o próximo passo é subir o NestJS e validar se a aplicação responde na porta esperada. O teste de `Hello World` funciona como smoke test: ele não valida regras de negócio, mas confirma que servidor, roteamento e ambiente estão operacionais. Só depois dessa checagem faz sentido avançar para fluxos de autenticação. Isso reduz o custo de diagnóstico quando um erro posterior aparece.

### Cadastro de usuário e validação de conflito
O cadastro bem-sucedido confirma que o endpoint persiste o usuário e retorna os dados mínimos esperados, como ID e e-mail. Em seguida, repetir a mesma criação deve produzir `409 Conflict`, porque a restrição de unicidade do e-mail precisa aparecer como comportamento observável da API, não apenas como detalhe interno do banco. Esse teste manual complementa os testes automatizados já existentes ao verificar o contrato HTTP real. Quando a resposta retorna `email already exists`, a regra de domínio está corretamente refletida na interface externa.

### Bloqueio de login antes da confirmação de e-mail
Um usuário recém-criado não deve autenticar enquanto `isConfirmed` permanecer falso. A tentativa de login nesse estado deve retornar `403 Forbidden`, sinalizando que as credenciais podem até estar corretas, mas a conta ainda não está habilitada para uso. Esse comportamento valida uma regra central da fase 02: autenticação depende do ciclo completo de confirmação. A consulta à tabela de usuários serve para confirmar que o estado persistido corresponde ao comportamento observado na API.

### Confirmação de e-mail com token opaco via GET
A confirmação foi ajustada para `GET` com recebimento do token na query string, alinhando implementação e contrato já corrigidos anteriormente. O link extraído do MailPit mostra um token opaco, não um JWT, o que faz sentido porque esse token representa um segredo de uso específico, e não um artefato de autenticação genérico. Quando o endpoint responde com `204 No Content`, o navegador exibe uma página vazia por definição do protocolo HTTP. O efeito relevante não está no corpo da resposta, mas na mudança de estado do usuário para confirmado.

### Inspeção do MailPit como parte do teste de integração manual
O MailPit permite validar o fluxo completo sem depender de caixas de e-mail reais. Em vez de tentar automatizar a captura do token por fora da aplicação, a inspeção do último e-mail recebido revela o link efetivamente enviado e permite testar o endpoint como um usuário faria. Isso fecha a lacuna entre “o serviço gerou o e-mail” e “o link realmente funciona”. Em ambientes locais, esse tipo de conferência acelera muito a depuração de fluxos de autenticação.

### Access Token e Refresh Token após login
Depois da confirmação, o login passa a retornar dois tokens com papéis diferentes. O Access Token contém o mínimo necessário para autenticação imediata, como algoritmo, `sub`, e-mail, instante de emissão e expiração; já o Refresh Token inclui identificadores adicionais, como `jti` e família, para permitir rastreamento e revogação controlada. Essa separação é a base do modelo stateful adotado aqui. O token de acesso autentica requisições; o de refresh controla renovação de sessão com mais capacidade de auditoria e invalidação.

### Família de Refresh Tokens e revogação em logout
A presença de `family` no Refresh Token permite invalidar um conjunto relacionado de tokens, não apenas uma instância isolada. Isso é útil quando se deseja encerrar completamente a capacidade de renovação de sessão de um usuário, inclusive em cenários de suspeita de comprometimento. Ao executar logout e consultar a tabela correspondente, o campo `revoked` confirma se a revogação foi persistida. Essa verificação manual é importante porque logout seguro depende de estado armazenado, não apenas de resposta HTTP `204`.

### Limitação atual: Access Token continua válido após logout
O logout implementado revoga o Refresh Token, mas não impede o uso de um Access Token ainda não expirado. Isso acontece porque a validação atual no guard verifica assinatura, expiração e estrutura do JWT, mas não consulta uma lista de revogação para Access Tokens. Em um modelo stateful mais rigoroso, seria possível manter uma tabela de tokens revogados e acrescentar uma consulta ao banco durante a autenticação. O custo dessa abordagem é adicionar I/O ao caminho crítico de cada requisição protegida.

### Refinamento arquitetural orientado por novas Step Implementations
Quando um teste manual revela uma lacuna como a ausência de revogação de Access Token, a correção não precisa ser improvisada. Retomando o workflow já estabelecido, o ajuste pode virar novas Step Implementations ou até uma subfase, como `02.1`, mantendo granularidade e rastreabilidade. Esse padrão transforma descobertas de teste em evolução estruturada do processo. A maturidade do workflow cresce quando cada refinamento vira decisão explícita, e não correção ad hoc.

## Transcrição

**[00:00]** Nesta aula, nós vamos testar o nosso projeto. Se tiver alguma outra correção para ser feita, nós vamos fazer essas correções pontuais nesta aula, mas já ficou mais do que claro como que é o processo de usar a IA para fazer um desenvolvimento assistido, usando um paradigma bem estruturado. Eu estou com o Sonnet numa nova sessão. Inclusive, o reforço dele está como reforço médio, eu vou pedir para que... fazer a mesma pergunta lá do Postgres. Liste as tabelas do banco de dados e veja se elas estão vazias.

**[00:48]** Porque se tiver qualquer coisa ali dos testes, pode ser que algum teste tenha falhado e tenha sobrado algum lixo, isso vai afetar. O nosso funcionamento, por isso que ter aqui o MCP do Postgres vai ajudar demais, e você não tem que ficar fazendo os SQLs na mão. Então deixa ele fazer aqui as consultas, e obviamente poderia ter colocado aqui até um modo com execução direta, então é isso que a gente precisa, as duas migrações já estavam rodadas, as tabelas estão vazias, então eu quero que suba o ambiente do NestJS e... rode o servidor web.

**[01:41]** E aí nós vamos fazer o nosso primeiro teste. Já temos aqui a API HTTP com tudo o que precisa ser feito. Então já estamos com o servidor disponível na porta 3000. Vamos fazer o teste do Hello World. Então deu certo, excelente. E agora vamos registrar o usuário. Está aí. ID do usuário e o ID e o e-mail user@example.com, que foi o que nós colocamos. Se eu tentar fazer a criação de novo, status code 409, foi isso que nós determinamos, o e-mail already exists e o e-mail já está registrado.

**[02:27]** Então já está funcionando. Vamos chegar aqui novamente no Cloud Code e liste os dados da tabela de usuários. Aqui também a gente poderia até mudar para um modelo mais simples ainda como o Raico, ele iria executar mais rapidamente, mas o Sonnet pode ser interessante porque às vezes você já quer fazer algumas outras coisas no meio da sessão. Então eu tenho o usuário que corresponde, eu acho que aquele mesmo ID, tem aqui o usuário, o hash que está com Argon2, Ele não está confirmado. Então, se eu tentar fazer o login com esse usuário, ele já está marcado aqui nas duas variáveis, né?

**[03:14]** Se eu tentar fazer o login com ele, ele tem que me retornar um erro, que foi o que foi definido também. Olha só. Um forbidden 403. Então, o e-mail do usuário não foi confirmado. Nós precisamos fazer a confirmação. E aqui eu tenho que fazer a mudança porque... Tem que ser GET, na verdade não aqui, não recente, tem que ser aqui. Aí eu tenho que olhar como que está definido o parâmetro, que eu recebo aqui como carryString e a token mesmo. Então aqui vai ser dessa forma, passando o confirmation token. Então sai isso aqui, e o content type eu não preciso.

**[04:07]** somente da request. Mas eu não quero fazer isso porque eu vou acessar o meu serviço de e-mail. Então vamos colocar aqui localhost na porta 8025. Está aqui os vários e-mails recebidos. Isso por conta dos testes que foram sendo executados e o container não foi destruído. Nós temos o último e-mail que foi o que foi recebido. Então vamos copiar o link para ver como que ficou. Ele vai chamar ALF com e-mail, passando token que é um token opaco, não é um token JWT. Então isso está correto. E a título de curiosidade, nós colocamos, estava especificado um 204.

**[04:59]** Então quando eu clicar no link, vai ficar vazio. Quando eu clicar aqui, não vai aparecer nada, porque ele é um 204. Então a princípio deu certo. Nós podemos, antes de continuar, listar novamente os usuários. Podemos usar o MCP aqui à vontade para ver se aquele... Ou poderia fazer outra pergunta para ver se o is confirmed foi para true. Ah, agora está true. Então, excelente. Agora, se eu tentar fazer login, está aí. Os meus dois tokens, vamos avaliar com o JWT aí, esses dois tokens.

**[05:52]** O HS256 está correto. O subject, que é o próprio ID do usuário, o e-mail dele, o issued at, que é quando ele foi criado, e também o expiration time. Isso aqui é o mínimo que nós criamos para um token. Poderíamos adicionar várias outras informações, aí já entraria em uma outra seara. É que são boas práticas de autenticação. Fizemos aqui... o mínimo para que nós possamos ter essa autenticação, garantindo a segurança do projeto. Ao Refresh Token. Aqui já foi acrescentado o JWT ID, isso aqui serve porque ele vai armazenar essa informação no banco de dados quando ele precisar recuperar esse token, para ele saber qual é, e a família.

**[06:49]** Então a partir da família eu posso desativar uma série de Refresh Tokens para permitir que ninguém use mais esses tokens gerados ali para aquele usuário, permitindo quebrar totalmente os acessos. Essa aqui é uma boa prática de segurança que foi implementada também. Então, ótimo. A partir disso aqui, ele já colocou os dois valores nas duas variáveis. Nós temos aqui como acessar os dados do usuário autenticado. Vamos ver se a gente consegue acessar. Olha que legal. Então, temos aqui o ID do usuário. Ele retornou as informações do próprio payload, né? Poderíamos ter trabalhado nisso se quiséssemos.

**[07:36]** E aqui se eu passar um token inválido, o que vai acontecer? Aí um 201, ou melhor, um 401, não estamos autenticados. E aí podemos fazer aqui um logout que retorna ali o 204. Então vamos pedir para o MCP do Postgres. Liste os dados da tabela de Refresh Token. O debug se torna bem mais agradável. Então, a recomendação aqui é que você use várias ferramentas que vão estar conectadas com o que você precisa da sua aplicação para facilitar a sua inspeção. Não precisa ficar fazendo as coisas mais de forma manual.

**[08:24]** Veja que eu não estou fazendo SQL nenhum aqui. Então, ele tem aqui o ID do... Do ifrash token, o hash, a família. Aí tem aqui o revoked. Então, é isso aqui que eu queria ver. Se aquele token JWT foi revogado. Então, eu não posso utilizá -lo mais. Inclusive, se eu tentar fazer o acesso aqui com o access token, eu vou conseguir fazer. Porque eu não fiz a revogação do access token. do refresh token eu fiz, que é o que é mais sensível, que permite que o usuário gere novos tokens. Até mesmo se a gente... a gente não tem a operação como de fazer um refresh, poderia ser uma outra operação acrescentada, mas aqui no logout, uma vez que nós revogamos todos os refresh tokens, está faltando aqui revogar também o access token para que ele não possa ser utilizado, então... O que eu poderia fazer?

**[09:34]** Criar mais Step Implementations nessa fase. Ou criar subfases, não tem problema. O nosso modelo aqui suporta também que nós adicionemos um 02 .1 e por aí vai. Quantas forem necessárias para poder fazer a separação, para não aumentar esse arquivo mais. Chega um ponto aqui que talvez não valha a pena continuar. colocando mais Step Implementations. Mas enquanto ainda nós não fizemos toda... não subimos para algum lugar, não está em produção, nós temos a oportunidade de continuar fazendo essa atualização. Então, num caso como esse, eu poderia tomar essa decisão do Access Token baseado no que eu já tenho aqui de Refresh Token.

**[10:23]** Então, isso é interessante, porque a IA vai usar a mesma estratégia ou vai se basear para tomar aquela decisão, então vai ser uma decisão melhor. Ele poderia colocar aqui a estratégia de revoke do token também. Então, juntamente, quando ele fizer offController .cdLogout, nós temos a operação de refresh. Ele que não fez, né? Ali no API .http já estava previsto. Achei que ela não tinha sido feita. Aqui no logout, ele salva apenas do refresh token. Então, como nós estamos trabalhando de modo stateful, armazenando as informações, então eu poderia ter uma tabela também dos access tokens que estão revogados.

**[11:16]** Então toda vez que eu acesso o projeto, nós temos aqui o guardião, que é essa parte que vai fazer a validação, ele vai verificar que através do JWT service, se esse token é válido. Então ele vai extrair ali do header, E se tudo der certo, ele vai fazer a validação com esse JWT Service que está aqui, que é feita a verificação. Aqui nós não temos a validação do Refresh Token. Olhando para a implementação do Refresh Token, aqui nós vamos ver se ele existe, se ele não está expirado.

**[12:16]** Se ele não está revogado, porque o refresh token é passado somente nessa operação. Mas imaginando que eu vou trabalhar também com esse access token, eu teria que talvez até abstrair, isso seria bom para poder fazer essa consulta, ou fazer de forma separada, enfim, teria várias formas de fazer, mas aqui no guardião, toda vez que eu acesso, eu acrescento agora uma camada de consulta no banco de dados. O que não basta é validar o token, ele pode estar válido, pode... não ter expirado, o token está ok, passou aqui a senha do JWT, não tem nenhum problema, mas ele já está revogado no banco, então negaria o acesso, retornando aqui esse UnauthorizedException, que é até uma exceção do próprio NestJS.

**[13:03]** Então tem vários refinamentos que nós podemos fazer, e eu recomendo que para que você pratique, e até vá criando o seu próximo, na verdade o seu... sua própria forma de implementar as coisas, pegue essas situações que nós não fizemos e faça essa implementação. Nós temos seis fases a serem construídas. É a oportunidade de você melhorar o seu processo, melhorando... a sua skill de fases ou adicionando mais camadas conforme você vê necessário, de acordo com as experiências, os projetos que você lida, para que de fato você vai ganhando cada vez mais maturidade nesse workflow. Sempre trabalhando com workflow, nunca trabalhando de forma desestruturada.

---

← [Executando as correções da fase 02](../m08-projeto-pratico-workflow-base/fc08-m08-a24-executando-as-correcoes-da-fase-02.md) · [Feedback da fundação de IA pós implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a26-feedback-da-fundacao-de-ia-pos-implementacao.md) →
