---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Introdução a autenticação e autorização"
aula: 6
titulo: "Autenticação na Web"
duracao: "07:25"
status: transcrita
conteudo_id: 15515
video_id: "244729fd-7045-44d2-a812-0c8b33dafcea"
temas: []
---

# Autenticação na Web

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Introdução a autenticação e autorização](f428-m02-introducao-a-autenticacao-e-autorizacao.md)

← [Diferença entre autenticação e autorização](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a05-diferenca-entre-autenticacao-e-autorizacao.md) · [Historia do JWT](../m03-anatomia-jwt/f428-m03-a01-historia-do-jwt.md) →

## Transcrição

**[00:00]** Vamos falar um pouco sobre a autenticação na web. A web é um ambiente hostil onde qualquer um pode acessar qualquer recurso. Então, precisamos de mecanismos de autenticação para garantir a segurança dos nossos sistemas. Para que possamos entender os termos, quando estamos falando de informações de autenticação, estamos falando de informações que o usuário precisa fornecer para se identificar, como e-mail, senha, biometria, certificados que ele tem, etc. Todas essas informações são compatíveis com a web. Mas a questão é como manter o usuário autenticado, porque, em sua essência, o protocolo HTTP é stateless, ou seja, ele não mantém estado entre as requisições.

**[00:48]** Então, como manter o usuário autenticado? Temos várias formas de manter o usuário autenticado, como Basic Authentication, é um método de autenticação simples em que o usuário informa o seu e-mail e senha. Ao clicar no botão de login, o navegador codifica o e-mail e a senha em Base64 e envia com um header, como esse que está aqui na tela, com o header authorization basic, mais as duas informações codificadas com Base64. Obviamente, isso pode ser decodificado a qualquer momento. Após o servidor validar as credenciais, as próximas requisições continuam enviando este mesmo header.

**[01:36]** É isso mesmo. O e-mail e a senha são enviados em todas as requisições. A senha está totalmente exposta e sempre o servidor precisa validar as credenciais. Para se ter um pouco mais de segurança, é necessário usar HTTPS para criptografar a comunicação. Normalmente, todos os browsers têm suporte ao Basic Authentication. Até mesmo a tela de login é exibida pelo próprio browser. É usado ainda por sistemas mais antigos e interfaces web de roteadores mais antigos também. Depois surgiu o Digest Authentication, que é o mesmo princípio do Basic, mas a informação enviada no Header Authorization é criptografada.

**[02:23]** Quando um usuário acessa o endereço, o servidor responde exatamente dessa forma, com o status code 401, que você não está autenticado, mas ele devolve esse www.authenticate, passando informações para o browser de como que ele irá criptografar o próximo envio com as credenciais do usuário. O browser ou cliente imposta dessa informação usa para criar um hash e enviar no header, mas dessa vez criptografado. O servidor então valida o hash e se estiver certo, o usuário é autenticado. Então ele tem que enviar também essas informações sempre em todas as requisições, como no Basic Authentication.

**[03:11]** O Digest é mais seguro que o Basic, pois ele não expõe a senha, mas ainda assim é vulnerável a ataques como Man in the Mirror, em que o atacante pode interceptar a requisição e resposta e enganar o cliente a usar Basic Authentication ou um padrão diferente de hash fraco. Sessão e cookie está no topo entre os métodos de autenticação mais utilizados. Quando o usuário envia suas credenciais, o servidor gera um cookie que irá para o browser e guarda o ID do cookie na memória ou em outro lugar. Toda vez que o usuário acessar o site ou o sistema, o cookie é enviado no header cookie e o servidor valida o cookie com o ID da sessão que ele tem guardado.

**[04:00]** Se o cookie e suas informações forem inválidas, o usuário está autenticado. Esse método impõe sempre o conceito de stateful, ou seja, o servidor precisa guardar o estado da autenticação do usuário, o que pode ser um problema para a escalabilidade, porque se necessitarmos de mais servidores para aplicação, não poderemos guardar a sessão na memória. Ela não será acessível por todos os servidores ou instâncias. Para resolver isso, podemos guardar a sessão em um banco de dados. Mas isso pode ser um gargalo para a aplicação. Esse método também expõe o usuário a ataques de CSRF, em que o atacante pode enviar um link malicioso para o usuário e se ele clicar, o atacante pode fazer requisições para esse servidor em nome do usuário.

**[04:56]** É um método muito utilizado, mas muito ligado a browsers, porque cookie é um conceito de browsers. Já na autenticação por tokens, é o método mais flexível da web, porque qualquer tipo de cliente pode utilizar, seja ele um browser, um desktop ou qualquer outro dispositivo. Quando o usuário envia suas credenciais, o servidor gera um token e envia para o cliente. O token é armazenado no cliente e é enviado em todas as requisições no header, ou em situações específicas até no corpo da requisição ou na própria URL. O servidor valida o token e, se estiver correto, o usuário está autenticado.

**[05:44]** valido o token e se estiver correto, o usuário está autenticado. O token pode ser armazenado no local storage, session storage, cookie, etc. Temos também vários tipos de tokens. Os mais conhecidos são os tokens opacos, que nós mesmos geramos, que é um hash convencional qualquer, não há nenhuma informação contida nele. Ou os tokens JWT, os JSON Web Tokens, que vamos falar durante esse curso. Nós vamos falar muito sobre o JWT. O token é muito seguro, porque não expõe a senha, não expõe o usuário, não expõe a sessão, não expõe nada. É um hash que o servidor valida. Entretanto, o token precisa ser armazenado de forma segura, senão também podemos ser expostos a ataques de CSRF.

**[06:36]** Precisa de ter uma validade de uso e, claro, sempre usar o protocolo HTTPS. A questão é que existe uma infinidade de métodos de autenticação, cada um com suas vantagens e desvantagens. E a escolha de um ou outro dependerá do seu sistema, da sua equipe, do seu conhecimento, etc. Mas hoje, a autenticação usando tokens ganhou muito espaço na web, porque ajuda a manter o comportamento stateless do próprio protocolo HTTP, permitindo aplicar as boas práticas do REST com uma escalabilidade, além de permitir que qualquer tipo de cliente possa se comunicar, seja ele um browser, um desktop ou qualquer dispositivo.

---

← [Diferença entre autenticação e autorização](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a05-diferenca-entre-autenticacao-e-autorizacao.md) · [Historia do JWT](../m03-anatomia-jwt/f428-m03-a01-historia-do-jwt.md) →
