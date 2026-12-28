---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Autenticação e Autorização com Keycloak"
aula: 1
titulo: "Introdução ao Módulo"
duracao: "03:40"
status: transcrita
conteudo_id: 11204
video_id: "1cb0ce32-f7a7-4397-b6e7-da9c5fb6f8a5"
temas: []
---

# Introdução ao Módulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Autenticação e Autorização com Keycloak](f336-m22-autenticacao-e-autorizacao-com-keycloak.md)

← [Testes manuais](../m21-event-handler-do-encoder-de-videos/f336-m21-a16-testes-manuais.md) · [Adicionando Keycloak no docker compose](../m22-autenticacao-e-autorizacao-com-keycloak/f336-m22-a02-adicionando-keycloak-no-docker-compose.md) →

## Transcrição

**[00:00]** Olá, pessoal. Sejam muito bem-vindos a mais um módulo aqui do nosso curso. E agora nós iremos finalmente começar a falar sobre autenticação e autorização. Até o momento, nós desenvolvemos os nossos endpoints sem nos preocupar com a identidade do usuário que está solicitando determinada operação. Então, nós não verificamos se o usuário tem um perfil específico, se o usuário está autenticado ou não, até porque nós podemos ter endpoints que podem ser abertos para o público, que podem permitir acesso anônimo, como nós chamamos, ou não, ou todos os endpoints precisam ser acessados por um usuário autenticado. E nós também poderíamos ter endpoints acessíveis somente a determinado perfil de usuário. Porque, imaginem, às vezes nós podemos ter um perfil responsável simplesmente por fazer o cadastro de categorias e gêneros, porém um outro perfil que será responsável por realizar cadastro de vídeos e por realizar cadastro de membros de elenco.

**[00:54]** Nós poderíamos ter essa distinção em nossa aplicação. Então, a nossa aplicação precisa ser capaz de verificar se o usuário solicitando está autenticado e se o usuário solicitando determinada operação tem permissão para executar essa operação. Beleza? Nós iremos trabalhar, pessoal, com o Key Cloak, que é uma ferramenta que vai nos ajudar e muito em todo esse processo. Então, se nós tivéssemos que desenvolver tudo na mão, nós teríamos que fazer o gerenciamento de usuários, então nós teríamos que ter um cadastro de usuários, cadastro de perfis, cadastro de claims, como nós chamamos, que são as informações associadas ao usuário. Nós teríamos também que ter um mecanismo para gerar os tokens, nós teríamos que ter um mecanismo próprio para validação de tokens e assim por diante.

**[01:40]** Então, nós teríamos muito trabalho. E o Key Cloak, pessoal, ele já nos ajuda com isso, implementando o protocolo OpenID Connect, que é o protocolo que nós iremos utilizar na nossa aplicação. Ele faz todo o gerenciamento de usuários, de grupos, de permissões para nós, de uma forma muito simples. Ele possui um console, ele possui uma ferramenta administrativa e, através dela, nós podemos criar a nossa organização, criar os nossos clients, criar os nossos usuários, os grupos, as roles, tudo que é relacionado à autenticação. E, bom, a ideia desse curso, pessoal, e desse módulo exclusivo não é nós entrarmos muito na teoria e nos conceitos relacionados à autenticação e autorização. Até porque esse é um assunto bastante complexo, bastante teórico, tem vários padrões, vários standards, vários protocolos, vários flows.

**[02:31]** Então, nós teríamos que gastar um curso inteiro para nós simplesmente entendermos os conceitos por trás disso. E é por isso que nós temos aqui na plataforma da Full Cycle um curso totalmente direcionado a você que quer aprender sobre autenticação e autorização com o Kikloke. Então, eu recomendo que vocês pesquisem, que vocês acessem esse curso, que vocês entendam como o Kikloke funciona. Então, voltem aqui para que nós consigamos aplicar toda essa teoria na nossa aplicação. Claro que nós não vamos conseguir aplicar tudo que o Kikloke tem a oferecer. São muitos recursos. Nós vamos utilizar os mais importantes, os mais básicos, que são aqueles que nós iremos ver no nosso dia-a-dia, o que for mais importante para o nosso aprendizado, mostraremos aqui nesse módulo, beleza?

**[03:19]** Porém, é preciso que vocês tenham esses conceitos bem fixados, beleza? Senão vocês vão ficar muito perdidos. Então, eu espero que vocês estejam animados, eu espero que vocês já tenham conhecimento prévio sobre autenticação e nós iremos verificar como nós conseguimos aplicar tudo isso no nosso projeto. Portanto, vejo vocês na próxima aula.

---

← [Testes manuais](../m21-event-handler-do-encoder-de-videos/f336-m21-a16-testes-manuais.md) · [Adicionando Keycloak no docker compose](../m22-autenticacao-e-autorizacao-com-keycloak/f336-m22-a02-adicionando-keycloak-no-docker-compose.md) →
