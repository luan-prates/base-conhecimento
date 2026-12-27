---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 9
titulo: "Código e Docker Compose"
duracao: "05:09"
status: transcrita
conteudo_id: 18756
video_id: "00e4b316-c170-40a8-ba51-4ffd3be7548a"
temas: []
---

# Código e Docker Compose

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Enviando traces para o Langfuse via OTLP](../m07-observabilidade/fc11-m07-a08-enviando-traces-para-o-langfuse-via-otlp.md) · [Privacidade, cardinalidade, sampling e retenção](../m07-observabilidade/fc11-m07-a10-privacidade-cardinalidade-sampling-e-retencao.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Somente para eu dizer que eu não mostrei o código, né? Apesar de você ter acesso a todo esse repositório, eu queria mostrar... algumas coisinhas aqui que eu acho que vale a pena simplesmente citar. A ideia aqui, de forma geral, não é dar uma aula de OpenTelemetry, uma aula de Python e etc. Eu acredito que isso aí é o menos importante em relação à parte conceitual, em relação à parte de arquitetura. Mas é importante eu trazer algumas coisas aqui para você. Se você olhar, eu já deixei... aqui como padrão, o caminho onde vai ser enviado as informações para o LangFuse, o header que ele precisa e a versão que ele pede aqui, que é a versão nesse momento, pelo menos 4. O padrão do OpenTelemetry sempre normalmente é um barra V1, barra traces.

**[00:50]** Isso aí já é meio que padrão, se você já trabalhou com OpenTelemetry, basicamente é esse o caminho, principalmente quando você está trabalhando com algumas outras ferramentas. E aqui... que vem a grande questão, né? Se você olhar aqui nesse meu caso, deixa eu olhar aqui, sete atributos, a gente já tinha tudo isso antes, eu tenho o build, a OpenTelemetry exporter, tá? E aqui, se você perceber, eu estou pegando os headers, o endpoint, e aqui nesse caso, eu fiz basicamente um if em relação. Se eu tiver a public key e a secret key, eu estou falando com o meu endpoint, ele vai entrar também com o caminho do endpoint do LangFuse e eu estou passando um dado de autorização básico com as credenciais e passando, adicionando tudo isso aqui no meu header. E daí, acabou.

**[01:43]** E no final das contas, caso ele não passe por esse if e tudo mais... eu vou ter essa opção, né? Se o header, né, tiver nome somente, né, e ele não vai carregar as credenciais, eu boto um none, e daí eu sei que no final das contas ele não vai apontar ali para o meu LangFuse, e a gente vai trabalhar ali com o nosso Jaeger, tá? Então ele manda para uma URL padrão. E a parte de credencial aqui do LangFuse, basicamente a... É bem simples, no final das contas, eu estou dando um encode naquela nossa secret key que a gente tem. Então, de forma geral, é isso. A Docker Compose, se você acessar aqui, o Docker Compose ficou bem grande. O que é o seguinte?

**[02:29]** Nós já temos no Docker Compose, desde o início, o PgVector, mas agora eu tenho um Docker Compose extremamente simples, nesse caso, que é para o Jaeger. Então, no caso do Jaeger, eu tenho a imagem, o nome do container, e aqui, só para você saber, isso aqui eu gastei um tempinho bobo em cima disso, que... Existe um arquivo uiconfig.json no Jaeger. A minha tela, eu uso ela no padrão dark, e aí o que acontecia? Aparecia tudo meio bagunçado, é um bug, pelo menos nesse momento que existe no Jaeger. Então, no arquivinho de configuração, eu coloquei que eu posso configurar para ele fazer um toggle de a versão dark e a versão light que tem. E é isso a parte do Jaeger. Mas o grande ponto aqui é que eu tenho aqui como profiles, que é um recurso do Docker Compose, que no final das contas... o que ele faz?

**[03:20]** Se eu der um docker compose, --profile jaeger e app -d, ele vai subir esse cara sozinho. E por quê? Porque eu não quero que quando você teste o sistema, obrigatoriamente você tenha que trabalhar com jaeger ou com Langfuse, eu não quero que você fique gastando memória no seu container. Aqui já é diferente. Nós já temos aqui um profile de observability e nesse caso eu tenho aqui o Langfuse Web. Se você perceber, esse cara aqui... Ele é grande, porque ele tem um monte de variável de ambiente, que são das configurações. E aí, o Langfuse, ele já precisa de Redis, ele precisa de um local para armazenar as informações. Então, eu tenho um Minio aqui, que é como se fosse um S3 local aqui na minha máquina.

**[04:06]** Ele precisa do ClickHouse. Então, quando você olha, ele precisa de um worker para processar. Então, o Langfuse, ele trabalha... de uma forma diferente. Então, se você perceber, eu tenho o ClickHouse, eu tenho o Postgres, eu tenho o Redis aqui, eu tenho o Menu, que é para a parte de Storage dessas informações. Então, ele tem um Profile, onde você também pode subir nesse formato que eu falei para você. Assim, você não precisa necessariamente, toda vez que vai trabalhar com a aplicação, ter que subir, na realidade, todas essas stacks. Mas, basicamente, a ideia foi essa para trazer como exemplo para você. Mas o nosso grande ponto aqui não está no Langfuse, não está no LangSmith, não está no Jaeger, no Phoenix, etc. Na realidade, a ideia de que nós podemos agora analisar...

**[04:59]** e entender passo a passo o que está acontecendo com a nossa aplicação e agora com ferramentas de busca e etc e tudo mais. Fechou? Então, vamos seguir, galera.

---

← [Enviando traces para o Langfuse via OTLP](../m07-observabilidade/fc11-m07-a08-enviando-traces-para-o-langfuse-via-otlp.md) · [Privacidade, cardinalidade, sampling e retenção](../m07-observabilidade/fc11-m07-a10-privacidade-cardinalidade-sampling-e-retencao.md) →
