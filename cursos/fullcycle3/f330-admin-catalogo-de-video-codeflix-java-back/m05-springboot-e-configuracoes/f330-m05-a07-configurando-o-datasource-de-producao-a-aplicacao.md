---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Springboot e Configurações"
aula: 7
titulo: "Configurando o datasource de produção a aplicação"
duracao: "03:50"
status: transcrita
conteudo_id: 8413
video_id: "632bc6e5-48d8-4d9c-9d97-fef22dca70a8"
temas: []
---

# Configurando o datasource de produção a aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Springboot e Configurações](f330-m05-springboot-e-configuracoes.md)

← [Configurando o datasource de testes da aplicação](../m05-springboot-e-configuracoes/f330-m05-a06-configurando-o-datasource-de-testes-da-aplicacao.md) · [Customizando o hibernate e o hikari para alta performance](../m05-springboot-e-configuracoes/f330-m05-a08-customizando-o-hibernate-e-o-hikari-para-alta.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. Nas aulas passadas, a gente configurou a conexão com o banco nos perfis de development e de teste. Agora, apenas por curiosidade, para mostrar para vocês como que a gente faz com um profile de produção ou de homologação. Então, vamos criar juntos aqui para que vocês aprendam. Então, vamos ir aqui no main, resources, e assim como a gente tem o development, eu vou copiá-lo e vou colá-lo aqui, renomeando para production. Aqui no production, eu vou remover essa parte de server, que a gente já configurou no application YAML, que normalmente aqui é utilizado para tudo, e eu quero mostrar para vocês como é que a gente customiza o MySQL, como é que a gente customiza a conexão com o banco de dados. E aqui, ao invés da gente deixar a root, 1, 2, 3, deixar de fato a senha e o password na aplicação, no repositório, isso aqui já não é mais tão uma boa prática assim. O ideal é que a gente configure isso com base em variáveis de ambiente. E como é que a gente configura com variáveis de ambiente? É basicamente vir até aqui e utilizar essa dessa maneira. E aí a gente utiliza, passa qual é o nome da variável. Então, por exemplo, database, underline mysql, underline username. Assim, o Spring vai entender que é uma variável de ambiente e ele vai tentar ler essa variável. Caso não exista, a gente pode utilizar dois pontos e um valor padrão. Então, no caso, caso não exista, a gente utiliza dois pontos e root, utiliza root como valor padrão. A mesma coisa para o password

**[01:49]** e a mesma coisa para a URL. Ah, e esses dois pontos aqui, não tem problema, ele só vai enxergar do primeiro. Depois que ele lê o primeiro, tudo depois ele entende como um valor padrão. E aqui é a URL. Beleza, então, dessa forma, é como a gente deve fazer com os profiles produtivos ou de homologação. Esses caras são configurados com base em variável de ambiente e não ficam na aplicação por segurança. Se você não conhece, dê uma olhada no 12Factors, que é basicamente uma das regras que o pessoal da Heroku criou e uma das regras é justamente isso, não deixe essas configurações importantes no seu codebase, deixe elas em variáveis de ambiente. E aí, por exemplo, se a gente for executar a nossa aplicação agora, eu vou colocar com o default production, ele ainda vai funcionar porque ele vai cair como se fosse nos valores padrões, então ele vai conectar aqui com o nosso banco local. Mas, se a gente sobrescrever esses caras, vou sobrescrever, por exemplo, o username, só para vocês verem. Vou vir até aqui, edit configurations e aqui em variáveis de ambiente, vou expandir, vou criar uma nova, que é esse cara, eu vou colocar aqui, sei lá, user. Aí se a gente tentar executar a nossa aplicação agora, muito provavelmente ele vai dar um erro porque ele não vai se conectar no MySQL, porque ele tá tentando, deu um erro, tá vendo? Ele não conseguiu se conectar com o MySQL. Por quê? Porque

**[03:33]** na verdade não existe um usuário chamado user, o qual ele tentou utilizar aqui, só existe o root, mas eu coloquei para vocês verem como ele usa das variáveis de ambiente. Combinado? Espero que vocês tenham gostado, vejo vocês nas próximas aulas.

---

← [Configurando o datasource de testes da aplicação](../m05-springboot-e-configuracoes/f330-m05-a06-configurando-o-datasource-de-testes-da-aplicacao.md) · [Customizando o hibernate e o hikari para alta performance](../m05-springboot-e-configuracoes/f330-m05-a08-customizando-o-hibernate-e-o-hikari-para-alta.md) →
