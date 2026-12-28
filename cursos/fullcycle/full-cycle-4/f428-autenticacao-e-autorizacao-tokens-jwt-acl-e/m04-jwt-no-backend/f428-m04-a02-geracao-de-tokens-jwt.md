---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT no backend"
aula: 2
titulo: "Geração de tokens JWT"
duracao: "09:20"
status: transcrita
conteudo_id: 15655
video_id: "e00b810a-d31e-4632-b3a0-166a98ff3aac"
temas: []
---

# Geração de tokens JWT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT no backend](f428-m04-jwt-no-backend.md)

← [Configuração de ambiente e projeto do curso](../m04-jwt-no-backend/f428-m04-a01-configuracao-de-ambiente-e-projeto-do-curso.md) · [Validação do JWT](../m04-jwt-no-backend/f428-m04-a03-validacao-do-jwt.md) →

## Transcrição

**[00:00]** Uma vez que nós temos a nossa API REST, que vai ter mais coisas depois, mas tem no momento a gerência de usuários, nós vamos querer que somente usuários autenticados façam a manutenção aqui, acessem o recurso de usuários. É aí que vai entrar a questão do JWT. E a LIB que nós vamos escolher, como eu falei que não é recomendado que você gere manualmente, vai ser exatamente a da própria Auth0, que mantém essa página da JWT.io. Ela é uma empresa muito reconhecida por prover serviços de autenticação. Inclusive, se você quiser delegar toda essa questão de autenticação e autorização para eles, eles têm esse serviço de prontidão. Mas aqui para o Node, nós temos três libs que são as recomendadas. Então, tem a que eles próprios mantêm, que é a mais famosa. Mas aqui para o Node, nós temos três libs que são as recomendadas.

**[00:45]** Então tem a que eles próprios mantém, que é a mais famosa. Esse panva-rosé que detém todos os pontos, isso não significa que é uma lib melhor. A única diferença é que a lib da Auth0 não suporta esses dois algoritmos de criptografia e verificação do tipo que fica lá no header. Mas tem também uma lib da própria AWS. A questão é o escopo, o contexto, o objetivo ali da lib. Você vê que a lib da AWS não se preocupa com o algoritmo HS256. Então, nós vamos usar essa lib no nosso sistema. Na verdade, ela já está instalada aqui, que é o JSON Web Tokens, eu tenho que instalar a tipagem do TypeScript dela, porque vem separado, então, só fazer um JSON Web Tokens, ou melhor, token no singular, ela já vai estar aqui para o nosso uso.

**[01:39]** Então agora, eu vou chegar aqui no meu app, pode ser... Aqui eu vou deixar para colocar outras coisas depois. Nós vamos criar aqui uma ação que vai usar o verbo post barra login. Depois nós vamos gerar o novo token, recebo aqui a request e a response. E nós vamos gerar esse JWT aqui. Então a primeira coisa que eu vou pegar, inclusive eu vou até desativar a minha inteligência artificial que isso vai, tende a me atrapalhar a digitar. Eu quero pegar o e-mail e o password, que são as duas informações que vão ser passadas do HackBory. A gente vai passar como um JSON. Como tem esse ExpressJSON aqui em cima, eu já consigo receber esse JSON corretamente.

**[02:30]** Beleza. Então, agora, eu quero pegar aqui o meu repositório de usuários porque a gente vai precisar, antes de gerar esse token, verificar se esse usuário existe, se a senha está batendo. Então, eu tenho aqui o Create Database database connection, que eu já tinha mostrado na aula anterior. Conecta com o banco de dados e me dá aqui o repositório de usuário. Então, a primeira coisa é consultar se esse usuário existe. Vou fazer um await user repository. Melhor, eu já estou com a ideia aqui de um this. Não preciso de this, findOne onde é igual ao e-mail.

**[03:16]** Aqui a gente vai fazer a comparação da senha aqui no próprio código. próprio código. Então, se eu não tiver usuário, ou se eu comparar a senha do usuário com a senha que foi passada, isso aqui retorna um boolean. Se isso aqui não for satisfeito, então eu vou ter um draw new error com invalid credentials. Essa é a validação básica que eu preciso fazer. Ah, e agora vem a geração do nosso token. Então, eu vou usar aqui um JWT que é a lib que eu vou importar aqui em cima do JSON Web Tokens.

**[04:01]** Então, import JWT from JSON Web Tokens. Aí o método que nós vamos passar aqui vai ser o sign, que é a questão de assinatura. Aqui eu coloco todo o payload que eu quero. Lembra que a gente falou que eu posso colocar os climes personalizados, os climes públicos? Então, eu posso colocar o claims personalizados, os claims públicos, então posso colocar o nome do usuário, não tem problema, não pode ser nenhuma informação sensível. Posso colocar também o e-mail dele. Eu não tenho mais nenhuma outra informação que eu colocaria nesse usuário. É a pessoa de Avermation que eu posso colocar, então são essas informações. é o password que eu realmente não posso colocar, então são essas informações. E aí o segundo parâmetro vai ser a minha chave secreta.

**[04:56]** Aqui por padrão nós estamos utilizando o hs256, então hmec com ch256. Então a chave secreta é exatamente uma string qualquer, vou colocar aqui como secret. Então ele vai me gerar esse token e aí eu vou retornar esse token aqui. Eu posso passar outras opções para poder usar outro algoritmo de assinatura e etc. Tem muitas opções que podem ser passadas aqui. Show de bola! Então vamos fazer um npm run dev. Aí eu vou criar um outro arquivo que vai ser o login.http. Então a gente vai fazer um http:// colocar o host na porta 3000 barra login, eu tenho que passar o content type, que é o application.json, que é o formato de dados que eu estou passando, e aqui vai ser o e-mail, que eu já tenho padrão na minha aplicação, que é o admin.user.com, e a senha, que é admin. Pronto. Minha aplicação está ok, então posso fazer o meu teste. E aí está meu carinha pra cá. Na verdade ele não copiou.

**[06:29]** Pronto. Então tá aqui o meu hs256, o tipo JWT, aí o meu e-mail, acho que eu coloquei errado, né? Eu tinha observado aqui, que é e-mail. Mas não tem problema. E aqui ele acrescentou essa informação que é o WishedAt, que é o timestamp, exatamente com o horário que eu acabei gerando esse token. Ele está falando que a assinatura é inválida, se eu colocar aqui SECRET, a assinatura bate. Então é assim que a gente vai ver depois a verificação do token.

**[07:20]** Eu quero fazer uma mudança aqui e já falar sobre um conceito por trás desse token. Eu posso chamar ele de token, não tem problema nenhum, mas aqui a gente está falando, na verdade, de um access token, porque quando eu estou trabalhando com o JWT, eu posso gerar um JWT por vários motivos. O meu objetivo aqui é criar um token de acesso para permitir que quem queira acessar a minha API de usuários ou outras coisas passe esse token de acesso. Isso aqui é apenas um conceito. Depois a gente vai falar também sobre outros tipos de token. Aí vai ficar bacana porque a gente vai sempre dar um nome diferente para esse token e eu sei exatamente qual é o objetivo dele.

**[08:09]** Nós podemos pensar também sobre o payload, o que eu devo colocar no payload. Isso vai de acordo com as suas necessidades. Nós temos que ter em vista que o token JWT também não é só essa questão de autenticar, nós estamos transmitindo informações de um sistema para o outro. Então, nós estamos comunicando informações, você pode colocar as informações pertinentes para os sistemas clientes poderem usar essas informações. Então, isso aqui vai agilizar, fazendo com que a gente não tenha que fazer uma nova chamada para a API para poder pegar as informações do usuário. Pode ser que algumas informações específicas, eu tenho que fazer uma chamada, mas nome, e-mail, as permissões desse usuário, outras informações, já estando aqui, já facilita para quem estiver consumindo.

**[09:00]** Então, não existe uma regra. consumindo. Então não existe uma regra. Só existe de fato as climbs padrões que nós já falamos lá atrás. Aí você tem que respeitar justamente o objetivo dela e o uso de forma correta para que você tenha um token seguro.

---

← [Configuração de ambiente e projeto do curso](../m04-jwt-no-backend/f428-m04-a01-configuracao-de-ambiente-e-projeto-do-curso.md) · [Validação do JWT](../m04-jwt-no-backend/f428-m04-a03-validacao-do-jwt.md) →
