---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Segurança e boas práticas"
aula: 6
titulo: "Teoria do CSRF Attack"
duracao: "08:10"
status: transcrita
conteudo_id: 15810
video_id: "734ed23f-5b4b-4ea5-87d4-18830af1abd9"
temas: []
---

# Teoria do CSRF Attack

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Segurança e boas práticas](f428-m09-seguranca-e-boas-praticas.md)

← [XSS Attack](../m09-seguranca-e-boas-praticas/f428-m09-a05-xss-attack.md) · [Simulando ataque CSRF](../m09-seguranca-e-boas-praticas/f428-m09-a07-simulando-ataque-csrf.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre o CSRF, ou Cross Site Request Forger, ou falsificação de solicitação entre sites. E esse ataque aqui é um ataque que muitas pessoas não têm nem noção que ele pode acontecer. Você acha que a sua aplicação está segura, mas ela na verdade não está. Então imagina que você tem lá o seu site do banco, você acessa a sua conta e faz as suas transferências. Esse site a princípio ele nem trabalha com single page application, um site convencional, então ele utiliza lá a velha autenticação via cookie e sessão, então tem um cookie gravado no seu browser. Mas aí o usuário por qualquer motivo, ele pode estar acessando um site malicioso, pode ter recebido um e-mail que direciona ele para um lugar malicioso, ele está interessado em fazer alguma coisa, então tem lá o site malicioso, de qualquer forma que ele fez o acesso.

**[01:14]** Então, nesse site malicioso, tem alguma coisa que o usuário está interessado, ele vai acabar clicando, mas, na verdade, esse site malicioso vai fazer uma chamada para o back-end desse banco, que pode ser o mesmo endereço do site. Ele vai fazer uma chamadinha para cá. Então nós podemos ter aqui uma tag formulário, quando o usuário clica em alguma coisa, mas uma tag form que vai ter uma transferência bancária para a conta dele. Posso ter esse cenário perfeitamente. Então ele clicou ali no link, mas na verdade ele está fazendo o submit de um formulário com método post.

**[02:10]** E a action vai ali para o site do banco. Site do banco. Então nós vamos conseguir fazer essa transferência. Claro, não estou falando que o site do banco vai ter essa vulnerabilidade, mas é algo que acontece. Por quê? Quando mesmo estando em outro endereço, dependendo de como eu fiz a criação desse cookie aqui, de outro site, se eu fizer a chamada aqui para o site do banco, o navegador envia o cookie de autenticação, os cookies relacionados àquele site. Então, eu estou falsificando a chamada em benefício próprio, para poder fazer alguma coisa, e o browser ajuda nesse contexto.

**[03:02]** Por isso que cookie é um assunto tão complicado, porque você tem que saber exatamente o que você está fazendo. Aí várias políticas foram sendo criadas ao longo do tempo. Foi-se adicionando ali, por exemplo, o same site. Nós já vimos isso aqui durante o curso. Então ajuda a mitigar isso se eu tiver um same site strict, porque aí se eu tiver aqui no outro endereço, eu não vou, se eu tiver esse form sendo executado aqui, como o cookie está com same strict aí eu não, a chamada não vai ser, o cookie não vai ser enviado ao fazer esse submit aqui do formulário, mas a gente sabe que muitas vezes o cookie criado não está com o semisite strict.

**[03:57]** Nós podemos pegar o próprio exemplo da nossa aplicação. exemplo da nossa aplicação. No author aqui, nós não criamos o cookie com o same site none, exatamente porque eu tenho uma SPA que roda no outro endereço versus o back-end. Então, tem que ser com essa política, ele vai exigir obviamente aqui com o secure true ele vai exigir, obviamente, aqui com o Secure True, que vai evitar que o cookie seja acessível ali. A gente viu que não só o HTTP only, mas isso depende do browser, né? Se eu fizer um document.cookie, eu não aceito. O ponto é que para esse CSRF acontecer, a princípio você tem um formulário que faz um post. É porque formulários no HTML ainda, eles só suportam dois métodos, get ou post. Os outros verbos lá a gente acaba usando com o rest. Mas em get a princípio, a gente espera que seja uma operação que não tenha mudança de estado no servidor.

**[05:08]** Porque GET é só para poder fazer uma consulta. Então, essa separação também é importante. Isso entra dentro dessa questão do... Porque se você está usando o verbo GET e faz um cadastro de alguma coisa lá, então o GET também vai estar vulnerável. Mas, normalmente, é só a princípio, quando eu estou trabalhando conforme o POST, que eu estou enviando os dados para que vai fazer alguma modificação, vai fazer uma transferência, vai fazer um cadastro ou qualquer coisa desse tipo. Então é isso, é um outro site fazendo uma chamada de formulário para o endereço alvo ali que ele quer fazer o ataque. chamado de formulário, para o endereço alvo que ele quer fazer o ataque. Mas aí que está a questão, porque o CSRF não se limita somente aos formulários.

**[06:03]** Falando agora de APIs REST, eu não preciso de ter um form aqui no HTML, eu posso ter apenas um botão que ele vai desencadear um fat e vai fazer a chamada, tem ali um site malicioso que vai fazer a chamada lá para o outro a questão é como que a gente vai se proteger e aí eu deixo também como referência a página aqui da WASP que ele tem aqui a prevenção para esse tipo de ataque a gente vai ver isso implementado na próxima aula, mas vai ser basicamente criar um outro token, que não é um token JWT, vai ser um token opaco, que nós vamos verificar em conjunto com o JWT, para ver se de fato é uma requisição idônea vindo aqui do nosso site que eu estou aberto e não de um site cruzado, um outro site que está acontecendo. Mas eu tenho que entender que os cookies são...

**[06:51]** A questão é justamente os cookies são enviados. Se você tem os cookies sendo... Podem ser enviados quando você está usando um outro site, então você tem esse risco. Então, independente se seja uma autenticação JWT que a gente está usando, se seja a seção eCookie, você pode estar sujeito a esse CSRF. E aí que muitos frameworks que você usa acabam adicionando essa camada de autenticação que a gente nem percebe e ela é muito importante. Então você vai encontrar todos os frameworks aí, NXPTO, de qualquer linguagem, você vai encontrar lá um CSRF token, que é o token para prevenção do ataque de CSRF. Então outro site malicioso não vai conseguir fazer essa forçação de barra aqui para poder fazer a chamada, tá?

**[07:43]** Mas olha só, né? Muitas aplicações às vezes fazem mudança de estado com o verbo get, né? Então você está vulnerável a outros verbos. Deveria ser somente o post ou somente os verbos que fazem mudança de estado. Post, o pet, o put e o delete, que são os verbos HTTP que a gente espera que faça alguma mudança ali do lado do servidor, mas na próxima aula vai ficar bem claro esse ataque que nós vamos simular aqui.

---

← [XSS Attack](../m09-seguranca-e-boas-praticas/f428-m09-a05-xss-attack.md) · [Simulando ataque CSRF](../m09-seguranca-e-boas-praticas/f428-m09-a07-simulando-ataque-csrf.md) →
