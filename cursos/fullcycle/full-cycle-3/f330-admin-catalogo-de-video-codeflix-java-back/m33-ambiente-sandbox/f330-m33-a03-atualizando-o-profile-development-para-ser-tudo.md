---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Ambiente Sandbox"
aula: 3
titulo: "Atualizando o profile development para ser tudo em memória"
duracao: "07:59"
status: transcrita
conteudo_id: 10713
video_id: "7e84c04e-85f3-44f9-8d47-2227fb09cd99"
temas: []
---

# Atualizando o profile development para ser tudo em memória

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Ambiente Sandbox](f330-m33-ambiente-sandbox.md)

← [Configurando o profile sandbox para da aplicação](../m33-ambiente-sandbox/f330-m33-a02-configurando-o-profile-sandbox-para-da-aplicacao.md) · [Criando a estrutura de sandbox com docker](../m33-ambiente-sandbox/f330-m33-a04-criando-a-estrutura-de-sandbox-com-docker.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai implementar, ou melhor, ajustar o profile de development, como a gente já havia já falando, então a gente começou com o profile sandbox, que é um profile que vai rodar e fazer integrações com os containers e agora a gente vai deixar o profile development o mais in-memory possível, ou seja, o mais fácil de executar possível, a gente vai manter o mysql, então vamos lá, vamos mudar ele aqui, o que a gente vai fazer? O qcloak não vai ter, a mqp não vai ter, essa parte aqui esquece também, vamos deixar só a parte do mysql e a gente pode vir aqui, a gente vai copiar isso aqui, beleza, e aí a gente vai adicionar outras auto-configurations, vamos excluir outras auto-configurations também, como a do security auto-configuration, é mais fácil buscar por isso aqui, security auto-configuration, então shift shift, security auto-configuration, copia o package, cola aqui, e aí copia o nome da classe e cola aqui, e tem mais uma que é o alph2-resource-fever-auto-configuration, esse aqui é isso mesmo, então vamos copiar esse cara aqui, vamos trazer pra cá, esse cara aqui, ponto aqui, perfeito, beleza, então o que isso significa? No ambiente de

**[01:41]** desenvolvimento, vamos até aqui, mudar pra development novamente, no ambiente de desenvolvimento a gente só vai ter o mysql como integração, a gente vai excluir rabbit, vamos excluir a parte de segurança, e aí vamos ver como é que tá aqui as outras coisas agora, a mqp-config, esse cara a gente até excluiu o rabbit, então possivelmente não vamos precisar mexer nada nele, ou não, agora vamos colocar aqui, arroba profile, not development, quer dizer, na verdade, a gente nem precisa colocar isso aqui, não vai fazer muita diferença não, porque mesmo que a gente declare aqui, não vai ter o auto-configuration, então ele não vai usar pra absolutamente nada, a gente vai ter que fazer uma mudancinha aqui, que é o seguinte, lá no nosso services, a gente não tem um event-service local, a gente só tem a implementação do event-service, vamos fazer aqui, vamos fazer na mão aqui um novo cara, então shift-insert, auto-insert, javaclass, in-memory, in-memory event-service, esse cara implementa event-service, e aí a gente vai colocar só um simples log aqui, logger, log, logger-factory.get-log, in-memory, legal, e aí a gente até pode copiar

**[03:34]** esse carinha aqui que ele tá usando, e aí a gente usa o log aqui, .info event-was-observed, legal, por que que a gente tá configurando esse cara? Porque agora, lá no event-config, a gente vai fazer igual a gente fez aqui pro storage, por exemplo, então esse cara com integração para o Rabbit, ele vai ser no condition on missing bin, e aí a gente vai ter basicamente aqui a mesma coisa, só que esse cara, ele vai ser, deixa eu até copiar, ele vai ser isso aqui, só que não com teste, porque no teste a gente tá mocando a parte do Rabbit, então vamos deixar só development, development in-memory event-service, não vai precisar disso aqui, de nenhuma dependência, e aqui é in-memory event-service, ele também não tem nenhuma dependência aqui.

**[04:54]** Beleza, então para o event-service, quando for development em-memory, do contrário, ele vai fazer essa instância aqui, Google Cloud, ele já tá ignorando no profile de development, tá ok, security, o security a gente não tá ignorando aqui, então vamos ignorar aqui, profile, not development, ou seja, não quero configuração de segurança no development, inclusive até o autoconfig a gente já tá excluindo, storage, ok, local também, já tá funcionando, aqui, vamos até deixar um nome parecido, local video created event, beleza, e acho que é isso, vamos fazer um teste agora, vamos executar a aplicação, e vamos ao mesmo tempo aqui, já vou até pausar o Rabbit e o Keycloak, eu só deixei o MySQL aqui, então, beleza, declarou aqui as coisinhas, não tem problema, conectou o MySQL e tá funcionando, se a gente vier aqui no Postman, nem autenticação ele deve ter mais, ok, deu 500 porque eu não executei a migration, o nosso MySQL aqui não tá como persistente, a gente vai colocar ele como persistente também, pra não ter que ficar toda hora fazendo isso aqui, mas deu pra ver que já tá funcionando, então o nosso ambiente de desenvolvimento tá o mais clean possível, tá subindo o mais rápido possível,

**[06:40]** então é isso, vamos só fazer o seguinte, vamos rodar, na verdade, verification, vamos rodar todos os testes, pra ver se a gente não quebrou nenhum teste nessa brincadeira de ter o nosso profile de development e o profile de sandbox, então, beleza, application e domain passou, não interfere em nada, vamos ver agora a parte de infrastructure, que é onde de fato mexe com o contexto do Spring, que é onde de fato poderia quebrar alguma coisa. Bom, por enquanto tá indo liso, liso e lisinho, liso, lisinho e lisão, muito bom, muito bom, bom, ó lá, beleza, terminou aqui então, 431 testes passaram com sucesso, show de bola.

**[07:55]** Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Configurando o profile sandbox para da aplicação](../m33-ambiente-sandbox/f330-m33-a02-configurando-o-profile-sandbox-para-da-aplicacao.md) · [Criando a estrutura de sandbox com docker](../m33-ambiente-sandbox/f330-m33-a04-criando-a-estrutura-de-sandbox-com-docker.md) →
