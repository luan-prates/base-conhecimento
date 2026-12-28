---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Kafka listener do CDC de Categoria"
aula: 5
titulo: "Subindo os containers do kafka connect"
duracao: "20:28"
status: parcial
conteudo_id: 11808
video_id: "0fa3e57b-ed28-4330-b27b-cc6ab469542a"
temas: []
---

# Subindo os containers do kafka connect

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Kafka listener do CDC de Categoria](f334-m09-kafka-listener-do-cdc-de-categoria.md)

← [Configuração de testes integrados com embedded kafka](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a04-configuracao-de-testes-integrados-com-embedded.md) · [Compreendendo a biblioteca spring kafka](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a06-compreendendo-a-biblioteca-spring-kafka.md) →

## Transcrição

> A legenda da plataforma termina em 12:54 de 20:28. O restante está pendente.

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, a gente vai implementar o listener do cache, agora de fato. A gente vai fazer a primeira implementação, pra depois construir o teste em cima, pra ficar um pouco mais tangível o que a gente vai fazer no teste. Pra não ficar tão confuso. Então, primeiro a gente vai começar pela implementação. E bora lá, né? Porque a gente tem que subir algumas coisinhas antes de começar a implementar. Então, o que a gente vai fazer, né? Vamos até o terminal, porque a gente vai precisar voltar aqui. E vamos ver o que a gente tem aqui. Vamos entrar em Services, vamos ver o Cache Docker Compose. Tá, aqui a gente tem o Kafka Connect.

**[00:49]** Legal. Vamos voltar, eu vou voltar aqui até o meu projeto do admin. Do catálogo, aliás. Vou entrar em sandbox, aliás. CD Services. Cache Docker Compose. Por que a gente tem aqui Cloak, Rebs e tem o MySQL. Eu vou... Composer-D, MySQL. Eu vou subir o MySQL dele. Pra gente fazer um teste real de como funciona, né? Do que que tem no log do Kafka Connect. E agora a gente vai lá. Vou voltar lá pro catálogo de novo. Clear. CD Sandboxes. Services.

**[01:34]** E aí, Docker Compose. Composer-D. Deixa eu só ver aqui. Se... Tá de pé o MySQL. Beleza, tá de pé. Então, Docker Compose Up-D. Clear. E aí, eu só não me lembro se o meu querido Services... Cadê o MySQL? Tá de pé. Se o catálogo Kafka Connect tá de pé. Deixa eu ver só se...

**[02:21]** Se ele já conectou mesmo. Number of Topics. Replicators. Connect. Connect Default Degradation Connection. CDC. Failed. Catálogo Kafka Connect. Agora, por que que ele falhou? Catálogo Kafka Connect. Connector. Papapá. 9092. Admin. Portal Number. Boot. Chassan.

**[03:07]** Converter. Tá... Ok. Fazer o seguinte, vamos deletar. Vamos deletar ele. E a gente cria de novo. Abre o Postman. A gente já tem lá no Postman o post configurado, né? Ixi, pera aí. Beleza, já temos aqui no Postman. Deixa eu só ver que eu tava com umas coisas aqui do MBA. Deixa eu fechar. Mas é isso aqui ó. MySQL. Search. Papapá. 23456. Categories. Cast Member. Videos. Genres. Vamos fazer o post de novo. Beleza. Criou. Search.

**[03:54]** Number of Tasks. Style. Falhou. Agora, por que que ele falhou? Que é complicado. Deixa eu ver no log. O que que ele tá... O que que ele tá logando aqui? Create Refuser Root. Feito. Authenticate MySQL database Refuser Root. Tem que fazer a permissão. Tem que mudar a permissãozinha lá pra... Pra permitir. Pera aí, então vamos lá. Eu vou abrir o Datagrip porque é o... O que eu uso, mas vocês podem utilizar... Qualquer um. Opa.

**[04:40]** Preciso baixar a versão correta do Datagrip. Pera aí. Pronto. Coloquei uma versão que eu tenho aqui do Datagrip correta. Vamos conectar ao MySQL. Root. 123456. Apply. Connect. Vou perceber bem que aqui... Change Credentials. 123456. Ok. Beleza. Então já temos aqui o Admin. O que a gente precisa fazer é o seguinte. Open Default. Já até... Já até tenho aqui dos últimos testes. É isso aqui que a gente precisa fazer. Permitir que o... É dar... Alterar o root. Pra... Permitir... Conexão com o Native Person. 123456.

**[05:26]** É... Pra todos os hosts. Né? Pra... Pra qualquer um. Agora sim... O... Agora sim a gente vai conseguir... É... Resetar aqui o nosso querido... Nosso querido... Kafka Connect. Vamos ver como é que ele tá aqui. Vamos dar um refresh. Vamos ver. Conectar de novo aqui no log dele. Vamos lá. Topics. Connect. Unit Configure.

**[06:13]** All Connect. Vamos enviar de novo. Beleza. Oxe. Pera aí. Topics. Tem alguma coisa aqui quebrada. Deixa eu... Diretar o container e subir de novo. Vamos lá. Sandbox Services. Docker Compose. Upd. Tá indo. Vamos ver se ele já aparece por aqui.

**[06:59]** Ainda nada. Join. Opa. The connector has already been stopped. The connector is trying to re... The log started being... But this is no longer available on this server. Reconfigure the connector to use this snapshot when needed. Tá bom. Bom, vamos fazer o seguinte. Como pode ser que tem coisa aqui que já tem 2, 3 meses e foi corrompida. Vamos fazer o seguinte. Deixa eu ver os volumes aqui que eu tenho. Tenho uma par de volume.

**[07:46]** Inclusive. Em último. Vamos ver. Deixa eu ver os volumes aqui que eu tenho. Tenho uma par de volume. Inclusive. Em uso. Vamos deletar. Cadê? Em uso, em uso, em uso, em uso. Vou deletar tudo. Vamos fazer um fresh start aqui de todos os volumes. Todos os containers. A gente reconfigura, não tem problema. Beleza. Reconfigura tudo. Fechou. Agora vamos lá. Então vamos até, eu vou até o admin.

**[08:35]** FC3. Admin. Catalogo de vídeos. Sandbox Service. Executar o run aqui. Beleza. Eu acho que aqui a gente talvez nem precise. Mas, ok. Vamos executar tudo. Beleza. Agora sim, a gente vai lá de novo. No FC3. Catálogo de vídeo. CD Sandbox. LS. Clear. Run. Beleza.

**[09:28]** Vamos ver o que a gente tem aqui. Kafka. Control Center. Temos toda a stack ILK. Estamos executando bastante coisa aqui na máquina. Aja run. Só o... Deixa eu ver o que tem nesse cara aqui. Catálogo de serviços. LS. CD. Serviços. LS. Macro Compose. Eu primeiro deixo que tenha um... Ali no nosso run está com um problema. Não é mais catálogo de serviços. Agora é só serviços. Beleza.

**[10:14]** Então, vamos lá. Vamos ver aqui o... Nosso cluster já não é mais esse. Clusters. Temos um clusterzão aqui. Temos um connect aqui. Beleza. A gente tem um banco de dados. Temos um banco de dados. E a gente tem um... Banco de dados. Já tem tabela. Espera aí. Categories. Espera aí que... Como isto é possível?

**[11:01]** Deixa eu ver como é que está sendo executado ali. CD. FC3. Admin. Catálogo de vídeos. LS. CD. Standbox. Cat. Docker Compose. MySQL. Volume. Ah! Tem um volume... Ele está com um volume assim. LS. LS-LA. RM-RF. Docker. Fazer o seguinte. Vou parar de novo estes aqui.

**[11:49]** Delete. Beleza. Estes aqui eu vou deletar também. Sudo. RM-RF. Vamos para o Docker. Beleza. Agora a gente executa novamente os containers. Sem cache. CD-S3. Catálogo de vídeos. CD. Standbox. CD-S3. CD-S4. CD-S5. CD-S6. CD-S7. CD-S8. CD-S9. CD-S10. CD-S11. CD-S12. CD-S13. CD-S14. CD-S15. CD-S16. CD-S17. CD-S18. CD-S19.

**[12:35]** CD-S20. CD-S21. CD-S22. CD-S23. CD-S24. CD-S25. CD-S27. CD-S28. CD-S29. CD-S30. CD-S31. CD-S32. CD-S33. CD-S34. CD-S35. CD-S36. CD-S37. CD-S38. CD-S39.

---

← [Configuração de testes integrados com embedded kafka](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a04-configuracao-de-testes-integrados-com-embedded.md) · [Compreendendo a biblioteca spring kafka](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a06-compreendendo-a-biblioteca-spring-kafka.md) →
