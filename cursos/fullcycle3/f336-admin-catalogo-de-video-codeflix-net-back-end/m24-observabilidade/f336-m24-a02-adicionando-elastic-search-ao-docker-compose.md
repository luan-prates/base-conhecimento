---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Observabilidade"
aula: 2
titulo: "Adicionando Elastic Search ao docker compose"
duracao: "03:52"
status: transcrita
conteudo_id: 11317
video_id: "10bd5ffd-fa1f-49d0-a3d2-3b53c194737c"
temas: []
---

# Adicionando Elastic Search ao docker compose

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Observabilidade](f336-m24-observabilidade.md)

← [Introducao ao módulo](../m24-observabilidade/f336-m24-a01-introducao-ao-modulo.md) · [Adicionando Kibana ao docker compose](../m24-observabilidade/f336-m24-a03-adicionando-kibana-ao-docker-compose.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula do nosso curso e na aula de hoje o nosso objetivo é adicionar no Docker Compose o Elasticsearch. Então nós vamos configurar aqui para rodar localmente o Elasticsearch. Esse será o primeiro componente que nós iremos configurar, beleza? Bom, então eu vou acessar aqui o Visual Studio Code e para deixar um pouco mais organizado, pessoal, eu não vou adicionar esses componentes da Elastic Stack dentro do Docker Compose da nossa aplicação, com exceção do FileBits. O Bits nós iremos manter aqui porque nós teremos uma dependência com a nossa aplicação em si. Já os demais componentes nós vamos adicionar no Docker Compose dentro da pasta Elastic. Dessa forma nós poderemos ter a nossa aplicação um pouco mais organizada, né? Nós temos aí o Docker Compose dividido, porque nós teríamos muitos componentes em um único Docker Compose e todas as vezes que nós dessemos um Docker Compose Up-D nós estaríamos subindo tudo e às vezes nós não queremos subir esses outros componentes aí algumas vezes, ou na maioria das vezes, quando nós estivermos rodando localmente, certo?

**[01:06]** Até porque nós teremos agora todos esses containers rodando ao mesmo tempo, nós teremos um consumo muito grande de recursos da nossa máquina, beleza? Então, dessa forma nós vamos criar um Docker Compose à parte para a Elastic Stack. Então aqui dentro da pasta Elastic eu vou adicionar o arquivo docker-compose-email, certo? Nós vamos aqui copiar simplesmente essas duas linhas aqui, a versão, os services e ao final nós vamos adicionar também o networks aqui para nós executarmos todos esses componentes na mesma rede, certo? E agora vamos lá, eu vou copiar aqui pessoal toda a definição desse container e esse Docker Compose também está versionado no nosso repositório, então vocês conseguem acessar esse arquivo lá.

**[01:55]** Eu vou copiar porque não tem muito sentido eu ficar digitando aqui comando por comando, linha a linha, nós vamos simplesmente revisar. O que eu tenho aqui do nosso service, a imagem que nós estamos utilizando é docker.elastic.co.elasticsearch e aí nós estamos reverenciando a versão 7.17.10. E um ponto de atenção aqui pessoal é que todos os demais componentes da Elastic Stack precisam acompanhar a mesma versão, certo? Então sempre que eles lançam uma nova versão de um dos componentes, eles lançam também uma nova versão para os demais componentes e nós conseguimos andar aqui junto cada um desses componentes do Elastic Stack. O nome do container nós vamos deixar como elks01, 01 é simplesmente um sufixo aqui que o pessoal coloca, uma vez que o cenário mais comum é nós termos vários nodes do Elasticsearch.

**[02:48]** Mas aqui nós vamos manter um single node e é por isso que eu já vou explicar aqui para vocês esse environment aqui, essa variável de ambiente, nós estamos definindo como single node. Então quando nós estamos trabalhando simplesmente com um nó, nós precisamos setar esse discovery type aqui que está dentro das nossas variáveis de ambiente. Nós estamos aqui com a definição também de restart on failure, então se o nosso container ele for interrompido por alguma falha, ele tentará reiniciar, beleza? Nós teremos aqui também o mapeamento de portas, onde nós estamos mapeando a porta 9200 para a porta 9200 e a 9300 também para a porta 9300, um mapeamento simples de portas. E bom, é isso pessoal, a ideia era nós termos uma aula bem rápida mesmo para explicarmos a definição do Elasticsearch, deixar o novo arquivo e explicar para vocês também porque nós estamos dividindo os Docker Compose.

**[03:43]** Então nós temos uma aplicação um pouco mais organizada, beleza? Bom, na próxima aula nós vamos configurar o próximo componente da nossa Elastic Stack, vejo vocês lá.

---

← [Introducao ao módulo](../m24-observabilidade/f336-m24-a01-introducao-ao-modulo.md) · [Adicionando Kibana ao docker compose](../m24-observabilidade/f336-m24-a03-adicionando-kibana-ao-docker-compose.md) →
