---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "Service Discovery e Consul"
aula: 11
titulo: "Registrando serviço"
duracao: "11:33"
status: transcrita
conteudo_id: 7274
video_id: "903c5394-6027-45e4-b22e-c996ac41487d"
temas: []
---

# Registrando serviço

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [Service Discovery e Consul](f316-m06-service-discovery-e-consul.md)

← [Criando primeiro client](../m06-service-discovery-e-consul/f316-m06-a10-criando-primeiro-client.md) · [Registrando segundo serviço com retry join](../m06-service-discovery-e-consul/f316-m06-a12-registrando-segundo-servico-com-retry-join.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente subiu o nosso primeiro client, a gente registrou o nosso client no nosso cluster e está tudo bonito, está perfeito. Mas não adianta nada subir um monte de client, server, etc, se a gente não tem nenhum serviço. Então nesse vídeo o que a gente vai fazer? Nós vamos registrar o nosso primeiro serviço ali no console. Legal? Então vamos nessa. Seguinte meu povo, o que eu vou fazer agora aqui é o seguinte, nós vamos querer subir o nosso primeiro serviço, mas para eu registrar algum serviço eu tenho que criar, eu tenho que registrar esse serviço. Então o que eu vou fazer aqui? Eu vou fazer o seguinte, eu vou chegar aqui naquela nossa pastinha e eu vou pegar o nosso, eu vou criar um arquivo aqui chamado de services.

**[00:53]** Esse nome pode ser o nome que você quiser, só para você saber. Vou chamar aqui de services.json, pode ser o nome que você quiser, somente para você saber. E aqui eu vou registrar meu primeiro serviço. Então vou colocar aqui, service. Aqui dentro desse serviço eu vou ter que colocar o nome dele e eu vou ter que passar o id dele. Eu vou chamar esse serviço de nginx, vou passar que o id dele também se chama nginx e eu vou falar o seguinte, eu vou falar que esse cara tem tags. O que é tag galera? É uma outra forma para ajudar a gente buscar os nossos serviços. Então eu posso colocar por exemplo, que é uma tag de nginx, uma tag production, uma tag dev, uma tag de web, eu posso escolher e é um conjunto de tags que eu posso aplicar.

**[01:50]** Eu vou chamar isso aqui de tag de web. Vamos dizer que é um web server, somente para a gente saber. E eu tenho que falar também qual que é a porta que esse cara rola. O autopilot já estava nos ajudando aqui, falando que é a porta 80. Então aqui galera, dessa forma você registra um serviço. Tem um trilhão de parâmetros que você pode passar. A gente vai passar por alguns desses parâmetros, mas você está percebendo agora aqui que a gente já tem um serviço que a gente vai registrar. Wesley, mas você nem instalou o nginx. Galera, preste bem atenção, isso aqui é super importante você entender. Uma coisa é o registrar o serviço. Outra coisa é eu subir o serviço.

**[02:42]** Eu estou registrando um nginx e depois eu vou subir um nginx. São coisas independentes. O importante é você sempre subir um agente na mesma máquina que está o seu serviço rodando. Então se eu subir um serviço em node em uma máquina, eu vou subir um agente registrando esse serviço em node. É basicamente essa a pegada. Então eu não tenho nginx ainda. Isso aí é o suficiente para eu botar o meu serviço para rodar? Não é o suficiente. E o porquê que eu vou dizer isso? Porque na hora que eu for trabalhar com os meus serviços, eu tenho que pedir para o console, nesse caso aqui, dar um reload pra gente. Eu vou dar um console reload e o console reload vai fazer com que os serviços sejam atualizados.

**[03:37]** Então se você olhar aqui, ele já deu pra gente. Já tem um novo serviço sincronizado que é o serviço nginx. Agora a parada está diferente. Por que? Se eu chegar aqui, por exemplo, e der um console members, a gente está aqui. Mas olha só que interessante galera. Presta bem atenção. Todos os meus servers agora já sabem que eu tenho um serviço de nginx. Eu estou aqui no meu client. E se eu fizer uma busca, agora aqui, lembra que a gente deu um apk-u add-bindtools. Vamos lá.

**[04:28]** E agora eu posso dar um digi arroba localhost-p8600. E agora eu posso fazer o seguinte, eu acho que se eu colocar srv Ah, eu coloquei a porta errada. É 8600. Ele não está trazendo nada e agora eu tenho que colocar o meu nginx.srv.console. Olha só agora que maneiro galera. Deixa eu empatear e rodar de novo. Olha só que maneiro galera. Agora ele já está trazendo o meu serviço. Legal? Isso aqui é muito louco, porque a partir de agora eu tenho um serviço chamado nginx.srv.console. Todos os meus servers já sabem disso. Então olha só que maneiro. Eu vou voltar aqui no nosso visual estúdio. Vou naquela abinha que a gente tem os nossos services. Vou deixar esses caras pequenininhos e eu vou dar aqui um digi que eu tenho que instalar, apk-u add-bindtools, ele vai instalar. Agora se eu dar um digi localhost-p8600 e eu colocar nginx.srv.console, você vai ver que ele

**[06:12]** está trazendo aqui para mim o serviço do nginx também. Agora não importa, em qualquer máquina que eu consultar, ele vai conseguir trazer essa informação para mim, porque o meu serviço já está registrado. O mais louco de tudo é que eu posso, por exemplo, subir um outro serviço de nginx e não tem problema nenhum, porque na hora que eu subir esse serviço ele vai identificar que eu tenho dois IPs para esse serviço. Então isso aqui é super importante para a gente conseguir trabalhar. Uma outra coisa importante também, quando a gente vai falar sobre isso, é que a gente consegue no final das contas fazer busca no nosso, como que eu posso dizer, catálogo aqui do consul.

**[07:04]** Lembra que a gente tem API? Então eu consigo dar um api localhost localhost-8300-v1-catalog-services localhost-8500, toda hora eu confundo. Olha aqui, ele achou um serviço chamado aqui do nginx. Agora olha só que muito louco, eu também posso usar um consul-catalog e eu posso colocar o seguinte, nodes-service-nginx e ele vai trazer para mim em qual node que o serviço do nginx está registrado aqui pra mim. E eu consigo talvez fazer o seguinte, nodes-detailed Opa, nodes-detailed, onde ele vai trazer todos os nodes do meu cluster e vai falar aqui tudo bonitinho pra mim, em relação a o IP, o IP que ele está registrado, porque eu posso ter o IP do node e o IP que ele vai trabalhar para fora, eu posso ter uma conexão UAN trabalhando aqui também.

**[08:41]** Então se você olhar depois na documentação tem as buscas no catálogo e eu posso fazer diversos tipos de busca, vamos até bater o olho aqui na documentação. Se você chegar aqui, eu tenho o agente, cadê onde que eu acho aqui, agente-configuration Vou ver se ele cai na API, catalog, eu posso registrar serviço, eu não preciso fazer da forma como eu fiz, eu posso passar um JSON, dando um put e eu posso começar, aqui ele está dando um exemplo de serviço que eu posso cadastrar, está usando o Redis aqui pra gente, depois você vai entender aquela parada do LAN e UAN aqui, não tem nenhum erro, eu posso desregistrar um serviço e eu posso listar também os meus data centers, eu posso listar os nodes que foi que eu mostrei pra você e também eu posso conseguir fazer os filtros para listar os serviços aqui pra gente, que foi o que a gente fez também.

**[10:02]** Então essa que é a grande pegada aqui pra gente, ele trouxe essa listagem aqui pra gente. Galera, essa é uma pegada assim muito mais muito importante quando nós vamos trabalhar com qualquer tipo de serviço no console, basicamente o que você vai fazer é registrar esse cara e agora qualquer consulta de DNS que for feita em relação ao nosso serviço, você vai conseguir buscar. E uma coisa bem interessante também aqui, é que eu consigo buscar também pela tag, então na hora que eu for fazer por exemplo, uma própria consulta DNS, eu posso buscar .web.indinex.service ele vai trazer esse cara aqui. Esse web poderia ser production, poderia ser development, então eu tenho serviços com o mesmo nome, mas um está numa tag production, o outro está numa tag development, então eu consigo fazer essas consultas, inclusive DNS, pra ele me retornar os IPs desses outros caras.

**[11:16]** No nosso próximo vídeo, pra esse aqui não ficar muito longo, o que eu vou fazer? Eu vou também registrar um outro serviço com o nome de indinex pra ver esse cara e sincronizar aí na lista pra gente. Maravilha? Um grande abraço pra você e até o nosso próximo vídeo.

---

← [Criando primeiro client](../m06-service-discovery-e-consul/f316-m06-a10-criando-primeiro-client.md) · [Registrando segundo serviço com retry join](../m06-service-discovery-e-consul/f316-m06-a12-registrando-segundo-servico-com-retry-join.md) →
