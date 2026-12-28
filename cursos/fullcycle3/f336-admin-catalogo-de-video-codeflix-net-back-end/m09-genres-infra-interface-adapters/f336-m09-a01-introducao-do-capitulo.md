---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 1
titulo: "Introdução do capítulo"
duracao: "02:48"
status: transcrita
conteudo_id: 8385
video_id: "cc100786-a53d-4c21-af0c-fe24760e6bb4"
temas: []
---

# Introdução do capítulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Recapitulando](../m08-use-cases-genre/f336-m08-a25-recapitulando.md) · [Teste do Insert do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a02-teste-do-insert-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, bem-vinda a mais uma aula. Nesta aula aqui, a gente vai dar start em um novo capítulo, ok? Esse novo capítulo é a parte de infra, a parte de infra ali nos nossos interface adapters, na nossa camada de interface adapters, de tudo que a gente agenda. E o que é a nossa parte de infra ali na camada de interface adapters? É o nosso repositório, as questões relacionadas à persistência, que os nossos users precisam daquelas implementações, que a gente já criou alguns contratos e nesse capítulo a gente vai implementar esses contratos, fazer de fato o que o user case precisa para funcionar, beleza? Bom, vamos continuar aqui então, só para a gente recapitular onde que a gente está. Bom, a gente está aqui, né? Essa parte de infra que a gente chama, essa parte de gateway daqui. Bom, não sendo bem gateway, se a gente for pensar, o repositório de certa forma é um gateway, né?

**[00:48]** Ele pega o contrato aqui que o nosso user case precisa e faz um gateway até o banco de dados, né? Mas a gente chama de repositório, um repositório que é muito mais detalhado e muito mais especializado, né? Para ser o acesso à persistência das nossas agregações, das nossas entidades e raiz de agregação, ok? Então, aqui a gente vai trabalhar aqui nos nossos repositórios, né? E o que mais for necessário para a gente estar criando o nosso repositório de gênero, beleza? Então, é aqui que a gente vai estar atuando aí nesse capítulo, né? A gente vai atuar em outras partes, pequenas partezinhas ali também, mas a grosso modo o nosso foco é implementar o repositório, implementar tudo aí que o nosso user case precisa para funcionar, beleza? E vamos lá então. Lembrando aqui, né, que o nosso contrato do repositório, ele já foi escrito, né?

**[01:40]** Já foi definido lá no nosso domínio, né? Lá no comecinho. E aí a gente fez o user case que usa o nosso repositório sabendo apenas o contrato e agora, de fato, a gente vai fazer a implementação desse carinha aí, beleza? E vamos lá então. Bom, o que a gente vai fazer, né? Vai criar, de maneira geral, o repositório de gênero aí e tudo que for necessário para a criação do repositório e deixar ele funcional, ok? A gente vai trabalhar aí, né, com a relação com categorias, que vai ser uma relação bem legal que a gente segue ali o que o Vernon prega, né, de fazer essa relação por IDs. Vai ser bem legal a gente trabalhar nessa parte também. Outra coisa também é os testes de integração do repositório, que a gente vai fazer nesse capítulo também e os testes de integração do user case, né? Porque, poxa, a gente já fez ali o nosso repositório, já fez o teste de integração dele e o user case a gente já fez no capítulo passado, então vai ser só os testes de integração que a gente vai fazer nesse capítulo mesmo ali, passar nos user case fazendo também os testes de integração neles, beleza?

**[02:39]** E bom, é isso aí então. Bora estartar aí o nosso capítulo e até a próxima aula, hein? Muito obrigado por estar comigo mais uma aula e valeu! Abraço!

---

← [Recapitulando](../m08-use-cases-genre/f336-m08-a25-recapitulando.md) · [Teste do Insert do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a02-teste-do-insert-do-genrerepository.md) →
