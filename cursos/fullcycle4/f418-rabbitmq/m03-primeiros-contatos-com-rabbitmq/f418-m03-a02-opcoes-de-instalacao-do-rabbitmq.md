---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Primeiros contatos com RabbitMQ"
aula: 2
titulo: "Opções de instalação do RabbitMQ"
duracao: "01:53"
status: transcrita
conteudo_id: 15878
video_id: "3b3eaf61-08d7-4276-ad1a-2a2381d9e0da"
temas: []
---

# Opções de instalação do RabbitMQ

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Primeiros contatos com RabbitMQ](f418-m03-primeiros-contatos-com-rabbitmq.md)

← [Configuração do ambiente de desenvolvimento](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a01-configuracao-do-ambiente-de-desenvolvimento.md) · [Primeira execução do RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a03-primeira-execucao-do-rabbitmq.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre o processo de instalação do ReptMQ. Como eu falei na última aula, nós vamos usar o ReptMQ como container Docker, então não é necessário fazer nenhuma instalação. Ele já virá em uma imagem com tudo o que é necessário e o container será a execução da instância do ReptMQ. Mas você pode fazer a instalação dele direto no seu sistema operacional e nessa página aqui da documentação do RaptMQ tem todas as instruções para instalar em todos os sistemas operacionais. Mas logo de cara nós já vemos aqui um comando recomendado para poder rodar esse RaptMQ com o Docker Run. Se eu pegar isso aqui e jogar no meu terminal, ele já vai funcionar. Mas eu quero vir aqui no repositório de imagens da Docker, que é o Docker Hub, e mostrar o readme dessa página com todas as configurações que nós podemos fazer para poder levantar esse container, que vão mudar como esse ReptMQ vão ser executados.

**[00:59]** Mas aqui em cima, nós temos a declaração das últimas imagens disponíveis. Observe essas versões que estão aqui. No momento nós estamos com a versão 4.1 como a última versão disponível. Essas versões que não tem mais nada, às vezes pode ter esse Alpine que é a distribuição Linux Alpine, ela só vem com o WrappedMQ mesmo. Mas nós vamos usar durante o curso uma imagem que tem esse management, porque aí virá o ReptMQ mais a interface web que nos ajudará a gerenciar essa ferramenta. Nós vamos usá-la muito durante o curso, para poder ver as filas, exchanges e outras configurações. Então, a escolha dessa imagem é muito importante.

**[01:47]** Isso aqui já facilita o nosso ambiente de integração e uso do RabbitMQ.

---

← [Configuração do ambiente de desenvolvimento](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a01-configuracao-do-ambiente-de-desenvolvimento.md) · [Primeira execução do RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a03-primeira-execucao-do-rabbitmq.md) →
