---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Conceitos básicos"
aula: 2
titulo: "Verificação de email e senha temporária"
duracao: "10:44"
status: transcrita
conteudo_id: 10867
video_id: "48d3eb16-bde6-4704-a4cb-6070f2e4a656"
temas: []
---

# Verificação de email e senha temporária

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Conceitos básicos](f328-m03-conceitos-basicos.md)

← [Usuários e senhas](../m03-conceitos-basicos/f328-m03-a01-usuarios-e-senhas.md) · [Habilitando acesso super user aos usuários](../m03-conceitos-basicos/f328-m03-a03-habilitando-acesso-super-user-aos-usuarios.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuamos a saga aqui no Kiklowkin. Agora nós vamos ver como registrar um usuário nessa área administrativa. É indispensável que a gente saiba como adicionar um usuário para poder fazer a administração toda do Kiklowkin. Nós temos que observar alguns pontos nesse cadastro de usuário. Então, a gente vai fazer esse processo do zero. Inclusive, eu quero até habilitar algumas questões de verificação de e-mail, para vocês poderem ter esse primeiro contato de como o Kiklowkin funciona. Então, vamos entrar aqui com o admin. Estou de bola. Lembrando que, como eu estou com um pouco mais de zoom, para vocês vai aparecer já esse menu por padrão.

**[00:48]** Mas, quando eu dei o zoom aqui, então ele vai ficar escondido. Vamos pegar aqui em usuários. A gente tem esse Zezinho da Silva aqui. Inclusive, o e-mail do admin não tem. Então, ele coloca aqui não verificado. Se o usuário também tiver um e-mail, mesmo que ele tenha um e-mail não verificado, ele dá esse alerta aqui. Na verdade, a gente não tinha esse alerta antes também. Então, isso aqui é bem legal. Agora, vamos adicionar aqui. Eu não quero adicionar um e-mail real para a gente poder fazer uma verificação de e-mail, que é o primeiro passo. A gente vai entrar, ele vai falar... Enviei um e-mail para você, você tem que verificar. Então, a gente vai usar um serviço de e-mail falso.

**[01:36]** Está na outra aba minha ali. Vou colocar o user, arroba user.com. Como usuário e como senha vai ser igual. O e-mail não está verificado e aí eu posso pedir para esse usuário fazer a validação de e-mail dele, como uma questão de segurança, que é muito importante. E aqui a gente tem o Zezinho da Silva. Eu vou criar esse cara e vamos adicionar aqui uma senha. Então, vai ser uma senha que eu vou definir aqui. E vou deixar essa senha como temporária também. Então, quando eu entrar, ele vai pedir que eu redefina essa senha.

**[02:23]** Então, vou habilitar aqui o meu password. Está aqui definido com esse algoritmo criptográfico. Show de bola. Agora, como que nós realizamos um login com esse usuário? Nesse admin, a gente só tem esse realm como o único reino que dá para poder mexer. A gente vai criar ainda mais um reino, nós vamos fazer várias coisas durante o curso, mas como que eu faria para poder logar nessa mesma parte? A gente tem que saber o endereço, que, na verdade, seria exatamente esse que está aqui em cima. Localhost 8080, Admin Master Console. Então, esse aqui é o endereço dessa parte administrativa, mas a gente pode chegar aqui em clientes.

**[03:12]** O conceito de client é o mesmo conceito que a gente tem lá no AutoTool. Então, são aplicações que querem me usar, querem me conectar, querem conectar em mim para poder usar os meus serviços. Então, nós temos aqui aquele mesmo endereço. Então, esse admin que a gente está manipulando aqui, ele é um client também dentro do próprio Key Cloaking, chamado de Security Admin Console, com esse endereço. Então, a gente pode copiar esse endereço aqui. Eu não vou fazer login nesse mesmo lugar, vou habilitar uma aba privada aqui para não compartilhar a sessão, eu vou colocar aqui o endereço. Então, ele já vai pedir o meu usuário. Então, vamos lá. Vou colocar a senha, ainda bem que eu não esqueci.

**[04:04]** E aí, ele pediu ali, olha, você precisa mudar aí a sua senha. Então, eu vou definir a mesma senha novamente para não ter problema nenhum. E aí, ele fez aqui um envio do e-mail para que eu possa ativar a minha conta, que é aquela questão da verificação. Mas a gente não tem nenhum cadastro disso ainda. Vou voltar. A gente não tem nenhuma conexão com o serviço de envio de e-mail. Eu vou usar aqui na aula o MailTrap, que é um serviço de e-mail fake, bem legal para você poder até incluir em testes de aplicações. Então, usando as credenciais dele aqui, nós vamos chegar aqui no painel do Kikuki em Realm Settings, na configuração do nosso Realm.

**[04:57]** E nós temos aqui a parte do e-mail. Então, aqui no From, o que a gente tem que tomar cuidado é que num ambiente real, no From, vai ser aceito lá de acordo com as regras do seu servidor de e-mail. Aqui, como o MailTrap aceita qualquer coisa, eu posso colocar qualquer coisa aqui. Vamos supor que seja admin, user.com, não tem problema nenhum. Aí, aqui vai ser... Eu poderia até colocar suporte, talvez. Suporte... arroba kikuki.com. Aí, aqui vai ser o suporte, que é o nome que vai aparecer quando enviou o e-mail lá para o usuário. Vai aparecer isso aqui. Não quero reply, posso colocar também um reply to name, se eu estou acrescentando um outro envolvido aqui.

**[05:49]** Agora, vem as informações. A gente vai trabalhar com autenticação no nosso serviço. Então, o hosting... Lembrando que o MailTrap, você faz login com o seu GitHub, Google e etc., bem simples para poder fazer essas configurações. Eu tenho que criar uma nova caixa de e-mail aqui. Ou ele já me deu... Na verdade, é só mudar aqui, sei lá, para qualquer coisa. Pegar aqui, Jungle, sei lá, tanto faz. O host vai ser exatamente esse. Porta 2525, que é a que ele usa lá. A gente vai usar o StartTLS. Então, ele até não fala aqui, por causa do Jungle, mas se eu, sei lá, selecionasse um Laravel, então, eu terei que marcar esse camaradinha aqui.

**[06:40]** Aí vem o usuário e senha. Passo aqui o usuário. Passo o senha. E aí, eu posso fazer aqui o teste para ver se as configurações estão... Ok. Mas deixa eu salvar primeiro. E agora eu posso testar. No princípio... Será que foi? Aqui ele não vai ir, porque eu não coloquei nenhum e-mail associado a esse carinha aqui.

**[07:26]** Posso colocar, assim, admin, arroba user.com como e-mail. Que aí dá para a gente poder testar. Aí, voltando aqui... Temos settings, e-mail. Agora eu posso fazer um teste, connection. Pronto. Aparentemente, ok. Está aqui a mensagem do QCloak. Não vai ter nada de excepcional aqui. Então, já está funcionando. Show de bola. Então, voltando para cá, vamos abrir de novo. Na verdade, eu vou abrir com a rede Tor que eu só quero abrir o Manon. Vou ter que pegar o endereço lá. Vou pegar daqui.

**[08:14]** Não preciso ir lá em client, só mostrar a maneira que a gente pega. Então, vamos fazer um user, arroba user.com, mais o e-mail. Beleza. Não vai mostrar aquela parte de verificação da senha. Ou melhor, de você redefinir a senha, porque já foi definido. Ele só vai voltar aqui, porque enquanto você não verificar o e-mail, ele não vai deixar você logar. Então, vamos ver aqui se o e-mail chegou. Verificação do e-mail. Esses templates que você vai vendo durante o curso, você vê aqui, poxa, um templatezinho simples, que já daria para a gente poder trabalhar, tem como fazer todas as modificações.

**[09:00]** Ah, eu quero adicionar uma estilização, links e outras coisas da minha empresa. Tudo é possível. Show de bola. Então, eu tenho que copiar esse link aqui para o meu outro browser para a gente poder fazer a nossa verificação de e-mail. Show de bola. E aqui nós estamos. Zezinho da Silva. Mas o admin não foi liberado para nós. Eu só criei o usuário ali. Eu tenho que ter uma permissão muito maior do que a que eu tenho para poder acessar toda a parte do reino, mas eu posso manusear aqui a minha conta. Eu consigo ver as minhas informações pessoais. Aqui vêm questões da minha autenticação, de onde eu estou logado, e também as applications.

**[09:53]** A gente tem direito, vamos entender assim, a gente tem direito a acessar dois tipos de clientes. O Security Admin Console, apesar de ser acessado, não foi permitido que a gente visualize e faça nada. E o Account Console, que é essa parte que nós estamos aqui, que é o gerenciamento da sua própria conta. Então, é assim o primeiro passo para a gente poder criar uma conta e colocar ali as restrições. O usuário fez o login. Mas e agora? Como que a gente faz para dar permissão para esse usuário ter as mesmas permissões do admin, do usuário que nós criamos ali com as variáveis de ambiente quando subiu esse container aí do Kiklow?

**[10:38]** A gente vai ver isso na próxima aula, pessoal. Então, vamos seguindo a nossa saga. É isso aí e até a próxima.

---

← [Usuários e senhas](../m03-conceitos-basicos/f328-m03-a01-usuarios-e-senhas.md) · [Habilitando acesso super user aos usuários](../m03-conceitos-basicos/f328-m03-a03-habilitando-acesso-super-user-aos-usuarios.md) →
