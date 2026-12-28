---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Keycloak"
aula: 2
titulo: "Subir os containers do keycloak"
duracao: "06:58"
status: transcrita
conteudo_id: 11981
video_id: "4efc27b2-3b97-4371-9c37-c14fe550927f"
temas: []
---

# Subir os containers do keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Keycloak](f339-m19-keycloak.md)

← [Boas-vindas ao módulo de autenticação e autorização com keycloak](../m19-keycloak/f339-m19-a01-boas-vindas-ao-modulo-de-autenticacao-e.md) · [Navegando no painel do keycloak](../m19-keycloak/f339-m19-a03-navegando-no-painel-do-keycloak.md) →

## Transcrição

**[00:00]** Então, agora a gente vai na prática, começar a trabalhar com Keycloak. Primeira coisa que a gente precisa fazer, obviamente, é subir os nossos containers. Então, para subir o container, o que é que nós vamos fazer? Eu pego aqui o meu terminal... Estou zoando aqui dele... E aqui no terminal, você sabe que o diretório onde estão os projetos... Vou criar aqui um novo diretório, chamado, por exemplo, Keycloak. Eu poderia também, obviamente, colocar os containers do Keycloak junto com os containers que a gente já tem na aplicação. Funciona certinho.

**[00:54]** E aqui eu vou abrir o Converse Code. Vou ajustar aqui... Beleza. Então, aqui eu vou criar um arquivo chamado docker-compose.yml Aqui eu começo especificando a versão. A versão que eu vou deixar aqui da end do docker é a 3. Declaro nossos serviços. E vamos ter aqui um serviço do Keycloak. Beleza. Qual imagem que eu vou utilizar aqui? Tem uma imagem do JBoss. Eu vou mostrar essa imagem agora. Essa imagem aqui, o JBoss.

**[01:40]** Ela é muito boa. Vai vir aqui em Tags. A gente vai pegar essa tag aqui, especificamente. Essa daqui. É bom fixar essa versão. Porque a gente trabalha no mesmo setup, na mesma configuração. Então, coloca esse cara aqui. E tantas configurações importantes também a gente tem que colocar. Como, por exemplo... Vou pegar aqui. E colocar aqui. Além disso. Essa configuração de environment. Environment. Aqui a gente vai passar um Keycloak. User.

**[02:25]** É o usuário. Chamo ele de admin, por exemplo. Pode ser o nome que você quiser. Vou clicar nesse cara aqui. Vamos ter um Keycloak password. Olha. Também vou deixar com admin. E o banco de dados. Ele permite trabalhar com SQL, com Postgres. Vários tipos de banco de dados. A gente vai utilizar, no caso aqui. Vou pescar com a partida db-inver. db-vendor. Vou utilizar esse h2. Beleza? E para finalizar. Eu vou expor a porta. No caso aqui eu posso expor a porta. 8080.

**[03:11]** Ou 80, tanto faz. Escutando a porta 8080 do container do Keycloak. Só isso e nada mais. Essa aqui é uma das formas de subir. E você pode trabalhar dessa forma aqui com sucesso. Inclusive vou deixar isso aqui também no GitHub. Acho interessante deixar essa dinâmica aqui no GitHub para vocês. Beleza. Então isso é o que eu preciso para subir o container do Keycloak. Só isso e nada mais. Outra alternativa para subir. Especialmente para quem está no meio aqui. Com o chip da própria. Da própria Apple. Essa alternativa aqui. Ela vem na própria documentação do Keycloak. Keycloak.org. Get Started. E aqui tem como você iniciar com o Docker. Simples assim.

**[03:56]** Só que ele utiliza uma imagem aqui diferente. Essa imagem que não costuma dar problema. Para quem está com o chip da Apple. Vou copiar isso aqui. Vou lá no meu terminal. Terminal. Aqui. Coloco isso. Veja que vai expor a porta 8080. Como eu. Aqui. Vou copiar a formação completa aqui.

**[04:48]** Talvez eu não copiei tudo. Aqui. Agora está subindo o meu container. Vou passar aqui. Para acessar aqui. Basta simplesmente colocar o local host. O host. Porta 8080. A porta que a gente expôs ali. Já deu certo aqui. O que a gente vai precisar então?

**[05:34]** Admin console. Lembrando que utilizando essa imagem aqui. Para a do JBoss muda pouca coisa. A dinâmica é a mesma. A ideia é a mesma. Às vezes muda uma coisa na interface. Mas a ideia é a mesma. Coloco minha senha. Meu usuário e minha senha. E vou lá. Estou lá dentro do Keycloak. Beleza? Aqui eu já mostro meus realms. Eu tenho apenas este aqui. Que é no caso o master. A gente vai criar um outro. Específico para esse projeto. Ele é multitenas. Vou criar um outro chamado. Por exemplo. Arco. Pode ser o nome que você quiser. Deixe ele habilitado. Pode importar também. E só isso. Já estou dentro dele.

**[06:20]** E tudo que a gente vai fazer é dentro desse próprio realm. Esse master aqui. Ele é para gerenciamento do próprio Keycloak. E o fullcycle é para cada projeto que você tiver. Cada tenas. No caso aqui a gente tem um tenas fullcycle. É que eu posso gerenciar todos os projetos dele aqui. Então, por hora que a gente precisa fazer isso. Ter o Keycloak funcionando. Novamente eu repito. A interface desse aqui é um pouquinho diferente. Diferente daquela do JBoss ali. Mas a dinâmica é a mesma. O que muda aqui é talvez um posicionamento do menu. Mas o funcionamento é o mesmo para todos. Então é isso aí. E bora continuar.

---

← [Boas-vindas ao módulo de autenticação e autorização com keycloak](../m19-keycloak/f339-m19-a01-boas-vindas-ao-modulo-de-autenticacao-e.md) · [Navegando no painel do keycloak](../m19-keycloak/f339-m19-a03-navegando-no-painel-do-keycloak.md) →
