---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Recursos do Buildkit"
aula: 1
titulo: "Introdução aos recurso do Buildkit"
duracao: "02:35"
status: transcrita
conteudo_id: 16470
video_id: "904f7ace-c06b-4d20-b4ea-ac5fdad49c18"
temas: []
---

# Introdução aos recurso do Buildkit

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Recursos do Buildkit](f405-m04-recursos-do-buildkit.md)

← [Modelos de distribuições de imagens multi-plataforma](../m03-sistema-de-build-do-docker/f405-m03-a11-modelos-de-distribuicoes-de-imagens-multi.md) · [Mount Secret](../m04-recursos-do-buildkit/f405-m04-a02-mount-secret.md) →

## Transcrição

**[00:01]** Nesta aula nós vamos falar sobre a ideia desse capítulo que é ver os recursos principais do BuildKit para criar imagens. No último capítulo, nós falamos sobre o sistema de build do Docker, vimos a arquitetura, como que funciona por debaixo dos panos, falamos desse Build Kit, do Build X, que é o client para ele, que tem ali o daemon e etc. Então entendemos a ideia por trás, até mesmo inspecionamos imagens, vimos as camadas, falamos sobre multiplataforma. Agora nós estamos caminhando cada vez mais para criar imagens eficientes e usando as boas práticas. Isso significa que nós queremos que as imagens sejam criadas o mais rápido possível, com a velocidade maior possível, que elas sejam pequenas, porque isso vai melhorar os nossos deploys, vão ficar cada vez mais rápidos e vai reduzir custo, e que elas sejam seguras.

**[00:58]** que elas impeçam determinadas execuções de qualquer tipo de rotina dentro dos próprios containers, que evite vazamento de credenciais, o que é muito comum. Então, para que a gente possa atingir esse objetivo, é necessário, no mínimo, conhecer esses recursos que eu vou passar nesse capítulo, que são os secrets, cache, network, e o bake com builds personalizados. Na verdade, não é necessário você usar nenhum desses recursos. Eles são totalmente opcionais. Isso depende do tipo da imagem que você está criando. Mas, por exemplo, se você quer criar imagens muito rapidamente, você tem que aproveitar o sistema de cache que é fornecido pelo buildkit.

**[01:53]** pelo menos, é porque a gente vai criando imagens ao longo do tempo para poder gerar os artefatos da nossa aplicação, nós vamos ter que trabalhar com cache de uma forma ou de outra, secrets nem sempre você vai trabalhar, network nós vamos falar que às vezes também não é necessário fazer e o bake também não, mas conhecer tudo isso aqui vai te dar mais uma gama de ferramentas e conhecimento para que você tenha segurança ao montar essas imagens, que você tenha certeza que você está montando essa imagem eficiente e utilizando as boas práticas do Docker. Então, simbora lá!

---

← [Modelos de distribuições de imagens multi-plataforma](../m03-sistema-de-build-do-docker/f405-m03-a11-modelos-de-distribuicoes-de-imagens-multi.md) · [Mount Secret](../m04-recursos-do-buildkit/f405-m04-a02-mount-secret.md) →
