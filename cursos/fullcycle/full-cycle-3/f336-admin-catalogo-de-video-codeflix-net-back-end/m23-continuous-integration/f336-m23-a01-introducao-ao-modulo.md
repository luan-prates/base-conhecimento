---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Continuous Integration"
aula: 1
titulo: "Introdução ao Modulo"
duracao: "03:54"
status: transcrita
conteudo_id: 11272
video_id: "0f77fa91-2bf7-4700-8ce1-2d5e3a2b67ca"
temas: []
---

# Introdução ao Modulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Continuous Integration](f336-m23-continuous-integration.md)

← [Adicionando testes para usuários não autenticados ou sem permissão](../m22-autenticacao-e-autorizacao-com-keycloak/f336-m22-a09-adicionando-testes-para-usuarios-nao-autenticados.md) · [Primeiro Passos com GitHub Actions](../m23-continuous-integration/f336-m23-a02-primeiro-passos-com-github-actions.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais um módulo aqui do nosso curso, e hoje nós estamos começando o módulo sobre integração contínua, beleza? É um módulo bastante aguardado por todos, porque integração contínua é algo que nós vemos em cada um dos projetos, em cada uma das empresas, todas as empresas têm adotado isso, porque é muito interessante, ajuda muito o dia a dia do desenvolvedor, nos permite publicar as nossas alterações, os nossos projetos, de uma forma muito rápida e muito simples, sem intervenções manuais, então é algo que realmente o desenvolvedor hoje precisa ter conhecimento, beleza? Porém existem várias plataformas, várias ferramentas de CI e CD no mercado, e aqui no curso nós escolhemos o GitHub Actions, já que todo desenvolvedor tem uma conta no GitHub, todo mundo consegue habilitar o GitHub Actions de uma forma muito simples, nós não precisamos pagar, como desenvolvedores individuais, para projetos de teste, para projetos de estudo, então nós não teremos nenhum problema com isso, e todos os conceitos que nós veremos para criar a nossa pipeline lá no GitHub Actions, nós conseguimos aplicar, nós conseguimos fazer uma correspondência com qualquer outra ferramenta de CI e CD, todas elas funcionam de uma forma muito similar, claro, com suas especificidades, com sua sintaxe específica, porém os conceitos ali são os mesmos, as funcionalidades, as features que nós esperamos em uma plataforma de CI e CD geralmente são as mesmas, beleza? Bom, nós iremos, pessoal, no decorrer deste módulo, criar uma pipeline ou workflow, conforme a nomenclatura lá do GitHub, que faça o build da nossa aplicação, e aí por build eu estou dizendo realmente dar um .NET build mesmo, e depois execute todos os testes, inclusive os testes

**[01:45]** end-to-end, então nós temos aí um desafio, porque nós precisamos rodar os contêineres ali que nos dão suporte aos testes end-to-end, será algo bem interessante, e após a execução de todos os testes com sucesso, nós iremos criar uma imagem no Docker, iremos publicar essa imagem lá no Docker Hub, e é por isso que eu vou mostrar pra vocês também como criar um repositório público lá no Docker Hub, nós iremos fazer a publicação das nossas imagens nesse repositório, beleza? E o próximo passo seria nós de fato publicarmos ou fazermos o deploy dessa imagem em algum serviço de cloud aí, como por exemplo a AWS ECS, ou GCP, ou Azure, seja lá qual for o serviço desses provedores, porém nós não iremos fazer isso neste curso, nós vamos mostrar pra vocês somente até o passo de publicação da imagem lá no Docker Hub, mas vocês conseguem de uma forma muito simples mesmo, encontrar actions já definidas, já criadas lá no GitHub Actions, e vocês vão precisar simplesmente configurar os secrets, configurar o nome do repositório no GitHub, e essa action já faz a publicação pra vocês no serviço que vocês desejam publicar, tá bom?

**[02:59]** Essa é a parte mais simples, a ideia é nós entendermos o conceito ali por trás, o que são jobs, o que são actions, o que são as triggers, nós criarmos relatórios para os nossos testes, beleza? Todos esses conceitos vocês vão conseguir aplicar em qualquer plataforma que vocês estejam trabalhando. A ideia também não é deixar vocês aí experts em GitHub Actions, porque tem muitas particularidades, muitas features específicas ali do GitHub que nós conseguiríamos utilizar, porém a ideia é nós trabalharmos em uma abordagem mais ampla, que se aplique aí ao dia a dia da maioria das empresas, da maioria dos desenvolvedores, e falar das necessidades básicas aí de uma equipe que deseja implementar integração contínua no seu time, beleza? Eu espero que vocês estejam bastante animados e na próxima aula nós já começaremos a trabalhar com o GitHub Actions. Vejo vocês lá!

---

← [Adicionando testes para usuários não autenticados ou sem permissão](../m22-autenticacao-e-autorizacao-com-keycloak/f336-m22-a09-adicionando-testes-para-usuarios-nao-autenticados.md) · [Primeiro Passos com GitHub Actions](../m23-continuous-integration/f336-m23-a02-primeiro-passos-com-github-actions.md) →
