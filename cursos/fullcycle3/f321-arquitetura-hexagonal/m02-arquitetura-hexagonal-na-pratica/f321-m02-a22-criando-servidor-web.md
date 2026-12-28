---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 22
titulo: "Criando servidor web"
duracao: "07:32"
status: transcrita
conteudo_id: 7015
video_id: "5d0b51a7-ec59-41c6-8240-3580cca39a3d"
temas: []
---

# Criando servidor web

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Exibindo resultado e considerações](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a21-exibindo-resultado-e-consideracoes.md) · [Iniciando implementação dos handlers](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a23-iniciando-implementacao-dos-handlers.md) →

## Transcrição

**[00:00]** Bom pessoal, agora o que a gente vai fazer? A gente está encaminhando aqui para o nosso último experimento aqui na nossa arquitetura hexagonal. A nossa ideia principal é que nós possamos, no final das contas, adicionar mais um serviço no meio dessa história aqui. Adicionar mais um adaptador para a gente conseguir trabalhar. E esse adaptador, no final das contas, vai ser o quê? Vai ser um web server. Então, a gente pode acessar a nossa aplicação, através de um command-line interface, mas da mesma forma a gente pode acessar a nossa aplicação utilizando um command-line interface. Legal? Então, o que eu vou fazer agora aqui? Eu vou criar uma pasta chamada de web aqui. Vou criar uma outra pastinha aqui, chamada de server, para a gente criar o... Opa, vou criar uma pastinha aqui chamada de server.

**[00:53]** Vamos lá. Onde a gente vai guardar as configurações aqui do nosso web server. Essa que é a nossa ideia. A gente vai construir aqui um web server com Go. Você vai perceber que, no final das contas, é bem simples a gente conseguir fazer isso. Basicamente, o que nós vamos fazer? Nós vamos criar um novo tipo aqui, que é um tipo web server. Então, eu vou colocar aqui, type web server, que vai ser uma struct, e essa struct nossa vai receber o nosso service, que vai ser o nosso product, a service interface. Perceba que, aqui mesmo, eu estou colocando a interface, porque eu poderia ter um outro serviço de product diferente daquele que a gente está trabalhando. Legal? Vou aproveitar no meio dessa história, já vou dar um new, um make new web server aqui pra gente. Ele vai retornar aqui o meu ponteiro de web server.

**[01:53]** Vou retornar aqui, então, o meu web server bonitão. Agora que a gente tem esse cara aqui, o que eu vou fazer? Eu vou criar um método chamado aqui de serve. Esse meu método serve vai ser um método que, quando executado, a gente vai começar a servir a requisição HTTP. Então, para isso, eu vou utilizar, no final das contas, aqui, uma biblioteca que o Gol tem por padrão, para a gente trabalhar com web server. Inclusive, aqui, eu fiz alguma besteirinha aqui, mas vai que vai. Então, o que nós vamos fazer aqui? New web server. Agora vai. Então, o que eu vou colocar? Eu vou colocar server dois pontos igual, e eu vou colocar assim, HTTP.server, e aqui eu vou passar algumas configurações para nos ajudar nesse processo. Umas configurações bem básicas, que todo mundo usa, galera, é aqui, o read header timeout, é o tempo que a gente vai ter aqui para pegar esse header, da mesma forma que a gente vai ter para conseguir escrever, que vai ser um timeout, write timeout de 10 segundos também. Então, eu vou colocar write timeout de 10 segundos, time.seconds, aqui também. A DDR, no final das contas, vai ser basicamente o endereço que esse servidor vai rodar. Nesse meu caso, eu vou poder colocar em qualquer endereço, mas eu vou rodar na porta 8080. Handler, a gente vai falar daqui a pouquinho, eu vou colocar como new, você vai entender o porquê que a gente vai falar daqui a pouquinho. E o error log é como que

**[03:34]** ele vai tratar o log. O Go já tem uma parada muito bacana para log, inclusive ele trabalha no formato de interface. Então, a gente consegue colocar interfaces externas, sistemas externos para logs, para a gente conseguir utilizar no Go. Então, aqui eu vou trabalhar com STDR, opa, opa, STDR, aqui, show de bola. O prefixo que eu vou colocar vai ser log, dois pontos. Então, tudo que a gente for trabalhar com log vai ser log, dois pontos. E aqui, eu vou colocar o formato de log, que é bem convenção, não é um log gigante, mas ele traz as informações que a gente precisa. E agora, eu vou subir o meu servidor. Como que eu faço? Eu coloco server.listenandserve. Se teve algum erro, eu vou retornar aqui, eu vou dar um log foto de cara para ele trabalhar esse erro aqui para mim. Show de bola? Com isso aqui, galera, a gente já tem um web server, mas esse web server, ele tem que conseguir tratar as requisições.

**[04:42]** Só para você saber, de forma geral, o Go, ele já tem isso, ele consegue inclusive tratar essas requisições. Mas ele nos permite a gente colocar bibliotecas externas que utilizam a mesma interface, que podem ter alguns recursos um pouco melhores para a gente. E a gente vai utilizar, sim, uma biblioteca que a gente chama de GorillaMux, e uma outra chamada de Negroni. Você vai entender para que esses caras vão fazer. De qualquer forma, eu já vou importá-los aqui para a gente, e a gente vai começar a trabalhar aqui com esses caras a partir de agora. Como que a gente vai fazer aqui no final das contas, pessoal? O Mux, ele vai trabalhar como um roteador. Ele vai ajudar a gente a trabalhar com as rotas. A gente coloca barra ID, a gente consegue buscar por chaves, a gente tem diversos recursos que a biblioteca padrão do Go não nos fornece. Então, o router aqui vai nos ajudar. Então, eu vou colocar rdrouter. Então, http.mux.router. Vou deixar esse cara aqui. Mas é esse cara aqui no final das contas, mux.newrouter. Ei, Wesley, newrouter. Um outro cara que eu vou colocar aqui também é o Negroni. O que esse Negroni, nesse nosso caso, vai fazer? Ele vai trabalhar como se fosse um middleware. Ou seja, tudo que passar pelo nosso roteador, ele vai enfiar nesse nosso caso um middleware. E adivinha do que vai ser esse nosso middleware?

**[06:18]** Vai ser um nosso middleware de logger. Ou seja, qualquer requisição que cair, ele vai ser logada ali para a gente. Então, eu vou dar um negroni new, e aqui eu vou colocar um negroni.newlogger aqui para a gente. Show. Então, a gente já tem agora o router, a parte de como que a gente vai trabalhar aqui com esse camarada aqui. Uma outra coisa que a gente vai ter que fazer agora aqui vai ser o seguinte. Aqui no handler, se você olhar, eu vou mudar agora, eu vou colocar http.defaultservmux, porque a gente vai trabalhar aqui com esse nosso formato de rota. Wesley, mas é só assim que fica? De forma geral, esse arquivo, sim.

**[07:08]** Vai ter alguma alteração em seguida? Vai, porque a gente vai precisar criar os nossos handlers. Ou seja, o camarada que é responsável por criar rota por rota que a gente vai trabalhar a receber a requisição e tratar cada cara dessa forma. Maravilha? Mas isso nós vamos deixar para o nosso próximo vídeo. Então, bora lá!

---

← [Exibindo resultado e considerações](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a21-exibindo-resultado-e-consideracoes.md) · [Iniciando implementação dos handlers](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a23-iniciando-implementacao-dos-handlers.md) →
