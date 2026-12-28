---
tipo: aula
curso: "Analista de Dados"
disciplina: "Criando Base de Dados com SQLAlchemy – Um CRUD completo (projeto)"
modulo: "Aplicando em uma tela de login"
aula: 1
titulo: "Gerando senhas criptografadas seguras"
duracao: "06:30"
status: transcrita
conteudo_id: 889
video_id: "dc0060a4-9cf4-4ab9-a1f6-cdda0db24d79"
temas: []
---

# Gerando senhas criptografadas seguras

[Analista de Dados](../../00-analista-de-dados.md) › [Criando Base de Dados com SQLAlchemy – Um CRUD completo (projeto)](../da39-criando-base-de-dados-com-sqlalchemy-um-crud.md) › [Aplicando em uma tela de login](da39-m03-aplicando-em-uma-tela-de-login.md)

← [Modificando e deletando (o UD do CRUD)](../m02-criacao-de-banco-de-dados-e-crud/da39-m02-a03-modificando-e-deletando-o-ud-do-crud.md) · [Criando uma tela de login em Streamlit](../m03-aplicando-em-uma-tela-de-login/da39-m03-a02-criando-uma-tela-de-login-em-streamlit.md) →

Material: <https://drive.google.com/file/d/1LnmunOwReM9wlqZkzzvLiWKTfdj6ii-L/view?usp=sharing>

## Transcrição

**[00:00]** Meus amigos, bem-vindos a mais uma aula aqui do nosso projeto. Como eu falei na última aula, o nosso projeto está praticamente finalizado. Agora eu quero colocar alguns elementos também para melhorá-lo, para torná-lo mais profissional, para torná-lo mais utilizável em larga escala. E um desses elementos que estava fraco no nosso projeto até agora é a nossa senha. Vocês podem ver aqui na nossa base de dados dos usuários, já vou entrando aqui, é muito fácil de eu explorar e ver as senhas que cada usuário criou. Isso aqui não é uma prática boa, uma prática boa é manter as senhas que nem estão visíveis, fáceis de serem acessadas. Então o que a gente vai fazer agora? A gente vai fazer uma criptografia das senhas que o usuário fornece. E o que acontece? Eu passo uma string na hora de criar a senha, essa string é criptografada, então é modificada de forma a que não consiga mais ser visualizada de forma fácil e depois a gente pode descriptar ela ou simplesmente checar se essa senha está válida, se está certa no momento que eu quero acessar alguém com aquele usuário, algum aplicativo com aquele usuário.

**[01:08]** Vou mostrar tudo como é que se faz, vai ser bem simples, tá? Para isso a gente vai utilizar uma outra biblioteca chamada Werkzeug. from Werkzeug, Werkzeug, Werkzeug.security, import generate password-hash, check password-hash. Lembram que esse usuário é uma classe também, então como ele é uma classe eu posso definir métodos nele. E agora eu vou colocar um método novo que é define-senha, que vai receber a senha.

**[01:55]** Quando eu mandar esse define-senha o que ele vai fazer? self.senha igual a generate password-hash, generate password-hash da senha. E agora ele está criptografando, gerando um hash dessa minha senha. E se eu quero verificar se a senha, em algum momento eu quero ver se a senha que está sendo informada pelo usuário é aquela senha que estava definida na base de dados, eu posso já criar uma função aqui, que a gente vai utilizar depois, verifica a senha, self, senha, vou dar um return já do check password-hash, self.senha, self.senha, e uma senha.

**[02:42]** E agora eu vou mostrar para vocês como é que a gente vai utilizar isso. Para que isso funcione a gente vai ter que modificar alguns elementos do nosso CRUD. Ao invés de simplesmente inputar a senha nele, eu quero uma senha codificada. E para isso eu vou passar primeiro, esse hash vai ser maior do que uma string de tamanho 30, então eu vou colocar 128. Vou excluir a nossa base de dados que a gente tinha criado anteriormente, vou começar lá do zero. Vai ser 128, e agora a definição dessa senha vai ser dessa forma. Como é que eu faço isso? Quando eu crio o usuário, passo a senha, agora eu não vou simplesmente criar o usuário com a senha. Vou criar o usuário, e vou dar um session, usuário, ponto define senha, senha.

**[03:34]** Essa é a modificação que eu estou fazendo aqui. E, mais uma coisa, quando a gente modifica o nosso usuário, não vou só fazer a modificação do usuário à nova. If key igual a senha, vai ser usuário, zero, ponto define senha, vai ser o velho. Então, quando eu estou modificando o usuário, modificando os atributos do usuário, se for a senha, eu vou modificar ela dessa forma.

**[04:22]** Com aquela nossa função que a gente criou, a define senha. De outra forma, vai continuar que nem estava anteriormente. Acredito que seja só isso que a gente tem que modificar. E agora vamos criar um novo usuário. Vamos criar o Adriano Soares de novo. E vamos rodar. Rodamos, e olha o que vai acontecer com a nossa base de dados agora. Olha aqui como é que está a senha. Você vê que agora ninguém consegue entender o que é essa senha. Ela é um valor criptografado. Mas, eu ainda consigo saber se essa senha, consigo verificar essa senha. Vamos mostrar como é que a gente faz a verificação. Então, vou comentar aqui. Vamos fazer a verificação.

**[05:08]** Para fazer a verificação, eu vou ler o usuário. Mesmo código que a gente utilizou anteriormente. Vou ler o usuário. E vou fazer o usuário.verifica. Verifica a senha. A senha que eu coloquei é a minha senha, o underline. Vou dar um print. Então, vou ler o usuário. Vou ler o usuário 1. E vou verificar se a senha é essa aqui, minha senha. Vamos rodar. Deu true. Então, de fato, a senha é minha senha.

**[05:54]** Posso colocar qualquer outro valor aqui. Vamos rodar. E falso. Então, eu estou vendo que a gente consegue fazer essa verificação de senha, mesmo tendo o nosso item senha aqui criptografado. Então, a gente não consegue visualizar ele. Para essa aula era só isso. Como criptografar uma senha, agora nossa base de dados acaba de se tornar um pouco mais profissional. E ela já está basicamente pronta para ser utilizada em algo mais de larga escala. Então, obrigado por terem visto essa aula. E nos vemos na próxima e última aula do nosso projeto. Até lá.

---

← [Modificando e deletando (o UD do CRUD)](../m02-criacao-de-banco-de-dados-e-crud/da39-m02-a03-modificando-e-deletando-o-ud-do-crud.md) · [Criando uma tela de login em Streamlit](../m03-aplicando-em-uma-tela-de-login/da39-m03-a02-criando-uma-tela-de-login-em-streamlit.md) →
