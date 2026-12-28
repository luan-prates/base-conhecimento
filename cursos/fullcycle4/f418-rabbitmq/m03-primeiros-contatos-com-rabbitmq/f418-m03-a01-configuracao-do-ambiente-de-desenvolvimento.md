---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Primeiros contatos com RabbitMQ"
aula: 1
titulo: "Configuração do ambiente de desenvolvimento"
duracao: "02:42"
status: transcrita
conteudo_id: 15877
video_id: "5e510a6c-c199-4c2c-83b7-92aeca117f2c"
temas: []
---

# Configuração do ambiente de desenvolvimento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Primeiros contatos com RabbitMQ](f418-m03-primeiros-contatos-com-rabbitmq.md)

← [Modelo de comunicação do protocolo AMQP](../m02-introducao-ao-rabbitmq/f418-m02-a08-modelo-de-comunicacao-do-protocolo-amqp.md) · [Opções de instalação do RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a02-opcoes-de-instalacao-do-rabbitmq.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre a stack que é necessária instalar, configurar na máquina para que você possa acompanhar o curso. Nós vamos usar como base TypeScript mais Node.js para linguagem de programação, então é necessário ter o Node.js instalado na máquina. Você pode vir aqui na página do Node.js.org, clicar em descarregar ou download e seguir as instruções para o seu sistema operacional. Tem aqui as instruções para o seu sistema operacional. Tem aqui as instruções para o Windows, para Mac e para Linux. Dê preferência para esse FNM, porque ele permite que você gerencie várias versões do Node na máquina de forma bem eficiente. Outra ferramenta necessária é o Docker, que nós vamos rodar o App Team Kill dentro de um container Docker sem instalar nada na nossa máquina.

**[00:48]** Isso se torna muito mais eficiente e seguro, porque nós podemos rodar essa ferramenta sem ter que instalar nenhuma nova configuração, correr nenhum risco, e também nós podemos destruir a instância ali que está rodando a qualquer momento, criar novas, mudar configurações, sem afetar em nada a nossa máquina. Para desenvolvimento, é recomendado que você use o Docker Desktop, ele tem suporte para todos os sistemas operacionais Mac, Windows e Linux. Se por algum acaso você vê que essa ferramenta está pesando muito na sua máquina, é possível usar a versão nativa do Docker sem a UI, que é o Docker Engine, mas ela só tem suporte para Windows, no modo WSL e Linux.

**[01:34]** E aproveitando a questão do WSL, eu recomendo muito para você que está no Windows, use o WSL como a sua instância principal para desenvolvimento. É um Linux que roda dentro do Windows, feito pela Microsoft, com muita performance. E aí, no caso, esse Docker vai rodar em conjunto com ele. Você pode jogar todo o seu ambiente de desenvolvimento e etc. Aqui nesse tutorial, nós temos todas as informações para você poder instalar esse WSL, como que ele funciona, quais configurações você precisa fazer e também essa integração com o Docker. A ideia que eu vou utilizar durante o curso vai ser o VS Code. Na verdade, eu estou utilizando ultimamente o VS Code Insiders para poder pegar as últimas atualizações do Code Pilot, do GitHub Code Pilot da Microsoft.

**[02:22]** do GitHub Copilot da Microsoft. Mas você pode usar qualquer ideia que você quiser, desde que tenha o devido suporte para a TypeScript. No caso do próprio VS Code, não é necessário instalar nada de adicional. Então, se quiser usar o VS Code, já está devidamente preparado para poder mandar ver aqui no curso.

---

← [Modelo de comunicação do protocolo AMQP](../m02-introducao-ao-rabbitmq/f418-m02-a08-modelo-de-comunicacao-do-protocolo-amqp.md) · [Opções de instalação do RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a02-opcoes-de-instalacao-do-rabbitmq.md) →
