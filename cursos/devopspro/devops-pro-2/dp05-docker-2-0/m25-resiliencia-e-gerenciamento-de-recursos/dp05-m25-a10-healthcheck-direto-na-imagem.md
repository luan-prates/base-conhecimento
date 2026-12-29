---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 10
titulo: "Healthcheck - Direto na Imagem"
duracao: "08:34"
status: transcrita
conteudo_id: 585
video_id: "62b01b12-1110-4670-a479-86ad127c6e39"
temas: []
---

# Healthcheck - Direto na Imagem

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Healthcheck - Docker Compose](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a09-healthcheck-docker-compose.md) · [Gerenciamento de Recurso - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a11-gerenciamento-de-recurso-introducao.md) →

## Transcrição

**[00:00]** Para a gente ver como funciona a aplicação com health check utilizando o Dockerfile, eu tenho que pegar o código da aplicação lá no meu repositório e alterar o Dockerfile, criando uma nova imagem. Não tem como fazer isso sem a aplicação e o Dockerfile. Então agora eu vou fazer o seguinte, eu vou pegar aqui o repositório da aplicação Vou fazer aqui um clone no meu repositório atual O link do repositório lá do GitHub vai estar aí embaixo Então eu vou executar aqui git clone Beleza, aqui, beleza Eu vou botar a minha senha E aqui ls simulador do caos e abre aqui eu vou fazer o seguinte eu vou abrir aqui que depois a gente vai puxar o composer lá então vou abrir aqui mesmo com o diretório da aula certo beleza que é o diretório aqui eu tenho do que falhou eu tenho aqui a aplicação como disse ela em time script quem quiser dar uma olhada no código putz manda ver é dar uma olhada tiver sugestão de refatorar por legal também é que eu fiz aqui o objetivo mais demonstrativo aqui pra vocês então aqui no caso eu vou pegar aqui oile. E para habilitar aqui o uso de Health Check direto na imagem, eu adiciono aqui no Dockerfile, na construção da imagem, aqui o recurso de Health Check.

**[01:38]** E aí, eu venho aqui, pode ser aqui embaixo no expose, eu coloco aqui health check. E aí eu tenho como colocar none. Que aí ele não vai utilizar nenhum. Caso a minha imagem aqui. A imagem base. Vamos dizer assim. A imagem base. Ela tem um health check. Eu coloco isso aqui. Ele vai anular esse health check. Ele vai não considerar esse health check. E aqui caso eu coloque isso aqui ele vai anular esse health check ele vai não considerar esse health check né e aqui caso eu coloque ele vai sobrescrever e aqui de novo na com a extensão do docker eu tenho aqui o auto complete e para eu definir um health check eu tenho que passar os parâmetros o intervalo o timeout o period, aqui o retry e depois o comando de execução, o comando que vai ser executado. Então, aqui eu vou botar o intervalo de 10 segundos, o timeout eu vou botar 5 segundos, segundos, certo?

**[02:43]** Como eu fiz antes. O start period, eu vou deixar como 30 segundos, né? Ele vai iniciar antes, não tem problema. Retrace, cara, eu vou diminuir. Vou botar aqui, no caso, 1, certo? E aqui, o cmd vai ser a execução. E aí, mesma coisa. Eu vou botar aqui o curl, certo vou botar aqui o call, certo? Passar aqui o "-f", e aí aqui eu passo o http://localhost 3000-health. Opa, health. Dessa forma aqui, certo? Então, aí, agora, com essa execução, eu vou executar aqui o build da imagem.

**[03:36]** E aí, agora, eu vou fazer o seguinte. Eu vou mudar um pouquinho o comando. Vou mudar aqui o comando de construção. Porque, normalmente, eu entro lá no diretório onde eu tenho aqui o Dockerfile. Eu tenho um diretório com tudo que eu preciso para enviar. Usaria a execução padrão do comando. Mas agora eu vou mudar um pouquinho. Eu vou executar aqui, ó. Dockerbuild, beleza. Menos t. Vou definir o nome. Aí vai ser Fabrício Verones. Não. Fabrício Verones não. Cubedev.io. Barra simulador do caos. Vou botar aqui V2. Vou botar uma outra versão da imagem. E aqui eu vou passar o arquivo do dockerfile que está dentro de simulador do caos src dockerfile então aqui eu tô tirando aqui o o arquivo padrão que é simplesmente dockerfile eu estou colocando path completo aqui do dockerfile e eu preciso também enviar o diretório que vai ser utilizado para criar a imagem diretório de contexto e aí eu ao invés de passar aqui o meu diretório corrente que aí vai dar ruim eu vou utilizar aqui o simulador do caos src executo aí ali ó vai funcionar da mesma forma então sabendo ele é a função de cada parâmetro cara fica muito tranquilo você executar de qualquer formato aí aqui ó ele vai executar a construção

**[05:17]** e aqui no caso não adiciona não o health quê? Porque eu não estou mexendo no file system. Eu não estou mexendo aqui nos arquivos da imagem. Eu estou mexendo nos metadados da minha imagem. Assim como eu faço aqui com o expose e o cmd. Então, a informação do health check vai estar aqui em docker image inspect e vai estar aqui ó deixa eu pegar aqui o nome né vai estar bem aqui cadê vamos lá aqui ó health check aí me dá todo o parâmetro hit rise start period tudo mais certo então beleza executo aqui eu vou fazer um né? Eu vou ver aqui vou subir isso lá pro meu repositório, nem precisava, né? Porque eu vou rodar aqui local, mas vou fazer isso, né? Caso você não queira construir, pode testar aí direto, né? Eu vou agora, deix eu terminar aqui de subir. Falta aqui só mais esse cadinho aqui.

**[06:28]** Né? Beleza. Subiu. E agora vai, meu filho. Tá bom. Foi. Então agora vamos fazer o seguinte. Eu vou pegar aqui o compose e eu vou mudar aqui, ó. Pra V2. E agora eu vou fazer o seguinte. Eu vou comentar esse carinha. Eu não vou aplicar isso aqui. Vem aqui. Docker Compose Up, menos D. Olha lá. Criou. Docker Container RS. Olha lá. Ele está com o health check funcionando, só que eu não defini aqui no meu Compose. No comando seria a mesma coisa. Poderia colocar e ele funcionaria direto. Por quê? Porque eu defini isso na imagem. Ah, Fabrício, mas funcionaria mesmo assim?

**[07:14]** Não. Se eu botar aqui o 1, por exemplo, novamente, onde eu não tenho definido. Opa, o up aqui vai recriar. O carinha aqui pra mim Ele não vai funcionar Porque eu não tenho definido isso direto na imagem Eu teria que definir ali No compose Se eu botar aqui um ls Não tem o help Se eu botar aqui de novo no 2 Aí eu vou ter aqui o help check Deixa eu rodar aqui de novo Ele vai recriar. Cadê? Vou botar aqui. Está recriando. Vamos lá, meu querido. Beleza. LS. Está lá. Starting. Show de bola. Funcionando de boa.

**[08:00]** Agora eu posso também fazer aqui, ó. Aquele teste que eu disse, ó. O health. Se eu posso também fazer aqui ó aquele teste que eu disse ó o health eu botar aqui ó dizer vou é tu na verdadeiro e aplicar aqui ele vai recriar e vai tirar o health check tem na imagem ele vai eliminar e não vai utilizar health check nenhum. Deixa ele terminar aqui. Vai lá. Beleza. RS. Olha lá. Matou o health check. Certo? Então, essas são as três formas de você definir o health check para a sua aplicação utilizando o Docker.

---

← [Healthcheck - Docker Compose](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a09-healthcheck-docker-compose.md) · [Gerenciamento de Recurso - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a11-gerenciamento-de-recurso-introducao.md) →
