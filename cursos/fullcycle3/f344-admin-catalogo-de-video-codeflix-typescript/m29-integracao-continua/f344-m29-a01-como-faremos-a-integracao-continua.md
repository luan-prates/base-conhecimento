---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração Contínua"
aula: 1
titulo: "Como faremos a integração contínua"
duracao: "06:08"
status: transcrita
conteudo_id: 12219
video_id: "db0b131b-c0b8-422c-8cab-6f68d9d02f54"
temas: []
---

# Como faremos a integração contínua

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração Contínua](f344-m29-integracao-continua.md)

← [Criando log com tags usando KV Filter](../m28-observabilidade/f344-m28-a04-criando-log-com-tags-usando-kv-filter.md) · [Ignorando arquivos com .dockerignore](../m29-integracao-continua/f344-m29-a02-ignorando-arquivos-com-dockerignore.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos essa saga aqui no nosso CodeFlix, nosso admin do catálogo, e chegamos ao último capítulo aqui do curso. Tudo que é bom acaba, mas tem que acabar. Então, vamos criar o nosso processo de integração contínua nesse capítulo. O objetivo não é que a gente crie um deploy contínuo, porque vai ter outro módulo aí para poder fazer esse deploy. Dessas aplicações que a gente está construindo aqui na área de desenvolvimento. Então, o nosso objetivo aqui como integração contínua, que você já viu lá no começo do curso, é pegar essa aplicação, rodar uma série de processos para ver se, de fato, ela está funcionando, e gerar um artefato, que vai ser, nesse caso, uma imagem docker, que já vai servir lá para o deploy.

**[01:02]** O objetivo da integração contínua é esse. Então, basicamente, o nosso desafio aqui é gerar uma imagem docker rodando os testes, fazendo um resumo. A gente não tem outras questões a serem feitas. Poderia adicionar um Sonar Cube ou outras coisas, aí vocês podem acrescentar. Eu não vou trabalhar com isso aqui no capítulo. O nosso objetivo é gerar uma imagem otimizada. Esse detalhe é muito importante. Nós vamos criar uma imagem bem pequena, porque quanto menor a imagem, ela vai ser mais segura, vai ser mais rápida de trabalhar, e vai ter menos custos de armazenamento também. A gente tem que sempre lembrar disso, porque as imagens vão ficar armazenadas no Container Registry da vida, e Container Registry é disco, e disco não é de graça.

**[01:54]** Pensando no armazenamento longevo, até que o armazenamento não é caro, mas pensando que você vai ter várias versões, vai ter outras aplicações também. Então, quanto menor, vai ser menor o custo para poder armazenar, até mesmo para poder capturar essa imagem, porque toda vez que você jogar no seu servidor, seja com Kubernetes ou não, o quanto menor ela for, ela vai ser transacionada ali via rede, de uma forma muito mais rápida. Claro, quanto maior a imagem, mais tempo ela vai demorar para ser carregada e também enviada para esse servidor. Então, vamos estabelecer aqui, nesse capítulo, deixa eu fechar as outras coisas aqui.

**[02:44]** A gente vai ter, então, fazer nesse capítulo aqui, a montagem de um Dockerfile de produção. E dentro desse Dockerfile de produção, nós queremos uma imagem pequena e otimizada. Mas não somente isso, nós queremos trabalhar com o cache dos layers da imagem. Porque não adianta nada também eu ter uma imagem pequena e otimizada se a cada integração contínua eu não consigo reaproveitar os layers da imagem, porque vai ter ali várias etapas que se não mudou nenhum arquivo, nós podemos trabalhar com o cache daquele layer, o que vai acelerar a criação dessa imagem, porque a gente vai criar ela para poder rodar testes e depois, definitivamente, para poder enviar.

**[04:02]** Então, quanto mais cache a gente tiver aqui, vai ser melhor. E, claro, nós vamos trabalhar sempre com um non-root user e com estratégias de segurança. Esse é o nosso objetivo aqui, montar a nossa imagem de produção. Depois, nós vamos criar uma integração contínua usando o GitHub Action. Nós vamos montar toda aquela listeira que você já viu lá no módulo inicial do curso, tem a integração contínua lá, a gente mostra o GitHub Action, aí nós vamos montar a imagem docker, rodar os testes, e publicar a imagem no container registry.

**[05:16]** Não importa muito aonde que a gente vai publicar, mas eu vou usar o container registry do próprio GitHub, que é o GitHub Packages. É uma boa opção também. Posso usar o Docker Hub, posso usar em qualquer lugar, a gente vai ter alguns benefícios de utilizar esse cara. Então, a gente vai rodar, o objetivo é rodar essa listeira de CI, ter essa imagem produzida, e aí nós vamos fechar o curso, pessoal. Então, é isso que nós vamos fazer. Preparados para poder fechar o curso? Tenho certeza que esse módulo aqui vai abrir a sua cabeça de como que a gente vai gerar essa integração contínua. Nós vamos ver muitas coisas legais.

**[06:04]** Então, vamos continuar a nossa saga. É isso aí, e até a próxima.

---

← [Criando log com tags usando KV Filter](../m28-observabilidade/f344-m28-a04-criando-log-com-tags-usando-kv-filter.md) · [Ignorando arquivos com .dockerignore](../m29-integracao-continua/f344-m29-a02-ignorando-arquivos-com-dockerignore.md) →
