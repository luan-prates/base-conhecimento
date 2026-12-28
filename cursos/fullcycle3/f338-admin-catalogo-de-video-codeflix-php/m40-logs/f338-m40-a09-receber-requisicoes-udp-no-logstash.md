---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 9
titulo: "Receber requisições udp no logstash"
duracao: "06:25"
status: transcrita
conteudo_id: 10371
video_id: "bb63ef78-a923-426b-b7c5-573bcdf4dafd"
temas: []
---

# Receber requisições udp no logstash

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Receber requisições http no logstash e exibir no stdout](../m40-logs/f338-m40-a08-receber-requisicoes-http-no-logstash-e-exibir-no.md) · [Enviar logs do logstash para o elasticsearch](../m40-logs/f338-m40-a10-enviar-logs-do-logstash-para-o-elasticsearch.md) →

## Transcrição

**[00:00]** E agora, o que a gente vai fazer? Nós vamos receber agora regressões, entrada de dados no log cache, não só a partir da porta 80, ou seja, uma regressão GAPTP. Posso até tirar essa configuração aqui, só queria mostrar que realmente funciona. Porém, agora a gente vai receber regressão do tipo UDP, que vai ser justamente essa tipo de conexão UDP, para não trabalhar com TCP, vamos trabalhar somente com UDP, para receber essa regressão do próprio Largo. Então, toda vez que ele gerar um log, utilizando o protocolo UDP, eu não vou entrar em detalhes aqui, mas basicamente, a diferença, resumidamente, o sujeito que você pesquisa mais, a diferença do TCP para o UDP, é que o UDP não precisa estabelecer uma conexão, então não precisa verificar a conexão entre o ponto A e o ponto B que está comunicando, ela está ativa? Não, não precisa verificar, ele simplesmente manda os dados através desse fluxo com o UDP, e simples assim, isso inclusive é mais rápido o processo. Imagina que o Largo, quando for gerar um log ali, trabalhando no TCP, teria uma estrutura bloqueante, o que seria inimaginável, agora com o UDP não, ele manda os dados através do streaming e fez sua parte. Então, é isso que a gente vai trabalhar.

**[01:04]** Então, o primeiro ponto, aqui no Logstash, eu vou deixar isso daqui como exemplo, vou criar agora uma nova entrada, que vai ser do tipo UDP, que é o nome do protocolo, o Logstash permite, veja que eu já quase coloquei os dois pontos aqui, que é algo intuitivo, então UDP, e eu posso especificar qual porta, exatamente como a gente fez aqui, então porte, e eu falo que eu vou receber na porta 4718. Beleza, que é a porta de fluxo para o protocolo UDP. Qual saída? Essa é a de out também, por enquanto essa é a de out, está linda pra gente. Pronto, mudei essas configurações, o que eu tenho que fazer? Iniciar aqui o nosso container do Logstash, mas antes disso, veja que agora eu estou escutando a nova porta, se o serviço, que no caso o Largo, o container dele, que está rodando o Largo, tivesse na mesma rede do ELK, ou seja, tivesse nessa rede aqui também, eu não precisaria expor essa porta 4718, porque a comunicação poderia ser interna entre os nossos containers, porém não é assim que o mundo funciona. Então, como são serviços separados, eu preciso sim expor essa porta aqui também. Então você vai vir no seu Logstash e vamos expor essa porta, que é a 4718. Eu vou escutar na porta 4718, que é a que a gente acabou de expor lá. Legal? Porém, se eu expor dessa forma, o formato defaults, o docker, vai expor a porta TCP, porém aqui a gente está trabalhando com o protocolo UDP, então eu preciso especificar e aqui é uma reação do tipo UDP, então eu preciso mudar dessa forma. Então o que

**[02:46]** que a gente faz agora? Eu vou vir aqui no nosso bash, vou derrubar todos os nossos containers, vou fechar aqui para começar a ver, docker compose down, poderia só reiniciar o nosso container do Logstash, recriar ele, mas acho mais interessante fazer todos. Vou em docker compose, apenas ver. Vou já pegar as novas configurações e, legal, um docker fs, vamos ver que isso agora expôs no nosso Logstash. Então veja que o nosso Logstash está expondo a porta UDP, veja que se eu não tivesse colocado, ele expõe sempre a porta TCP, que no caso a gente agora está trabalhando com um protocolo diferente. E como que eu faço para testar isso daqui? Se você estiver no Windows, você pode testar com o Telnet, no caso do Linux e do Mac, a gente tem outras formas de testar. Como eu vou fazer esse teste agora, vou abrir aqui o nosso log só para ver os dados chegando, na reação TCP, vou deixar o nosso log aqui rodando, eu posso pegar o terminal, deixa eu pegar aqui o terminal, eu vou trabalhar diretamente com o Linux, aqui para vocês verem, aqui eu vou dar um echo, mandar qualquer mensagem, vou mandar por exemplo, teste o Cypher, vou mandar esse aqui para outra saída e aqui eu utilizo o serviço do NC, NC-W0, aqui eu passo o IP, então já vou mandar essa nossa regressão do tipo, que no caso é uma regressão do tipo TCP, então 127.0.0.1, que é a minha própria máquina, e qual porta que a gente expôs lá? A gente expôs a porta

**[04:30]** 4718, se eu não me engano foi isso, vou esperar terminar de subir aqui que senão não vai dar certo. Basicamente eu estou pegando aqui o echo, pegando essa saída do echo, que é esse teste full cycle, e mandando a regressão do tipo UDP, utilizando o NC, passando aqui para este IP, que é o IP da minha própria máquina, que é o local roxo, na porta 4718 que é a porta que a gente expôs. Vou terminar aqui os logs, acho que já dá para mandar, e vamos mandar aqui e vamos ver o que acontece. Mandou, veja que o UDP não está na verificação se deu certo ou não, diferente do TCP ali, ele validaria se recebeu ou não. E veja que ainda não está pronto para receber, mas, embora não estava pronto para receber, ele não deu nenhum erro. Vou mandar aqui de novo, vamos ficar nos logs aqui olhando.

**[05:19]** Vou ver aqui no meu postman também, para ver se ele continua respondendo. Talvez o serviço não subiu, aqui está ok. Chegou aqui, veja que o HTTP chegou, vamos ver por que isso aqui não chegou. O UDP ainda não chegou. Vou passar um parâmetro, um "-u", o NC, "-u", "-w0", e o IP e a porta. Mandei de novo, opa, veja que chegou, está aqui o nosso message, com o teste full cycle, perfeito. Vou mandar agora a nova mensagem com o UDP, test2, veja que está chegando aqui, test2, message com test2, está falando qual host que mandou, perfeito. Então veja que a gente conseguiu agora testar o nosso protocolo UDP e o nosso Logstash está recebendo essa entrada do UDP e simplesmente pegando esses dados, jogando em STD out, e a gente consegue ver os logs aqui. Então é isso aí, e bora para a nossa próxima aula.

---

← [Receber requisições http no logstash e exibir no stdout](../m40-logs/f338-m40-a08-receber-requisicoes-http-no-logstash-e-exibir-no.md) · [Enviar logs do logstash para o elasticsearch](../m40-logs/f338-m40-a10-enviar-logs-do-logstash-para-o-elasticsearch.md) →
