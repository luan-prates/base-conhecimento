---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Springboot e Configurações"
aula: 3
titulo: "Configurando os profiles do springboot"
duracao: "10:04"
status: transcrita
conteudo_id: 8409
video_id: "2f568217-fd20-4b44-87f5-e8b42d5c535c"
temas: []
---

# Configurando os profiles do springboot

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Springboot e Configurações](f330-m05-springboot-e-configuracoes.md)

← [Adicionando o springboot na camada de infrastructure](../m05-springboot-e-configuracoes/f330-m05-a02-adicionando-o-springboot-na-camada-de.md) · [Rodando mysql local com docker](../m05-springboot-e-configuracoes/f330-m05-a04-rodando-mysql-local-com-docker.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula passada, a gente adicionou o Spring Boot aqui no nosso pacote de infraestrutura, né, porque é o framework que vamos utilizar. E agora a gente vai configurá-lo, né, pelo menos configurar o básico dele, incrementando a configuração conforme a gente vai adicionando a funcionalidade, tá? Mas qual é a configuração básica que a gente vai colocar? Bom, vamos lá. Vamos vir aqui dentro de infraestrutura, tá vendo? Dentro de src, mem, tem o pacotezinho de resources, né, que é onde a gente vai criar um novo arquivo chamado application.yml. Também é comum você ver por aí o application.properties.

**[00:45]** São duas maneiras de configurar, né, são dois tipos de arquivos diferentes, mas o conteúdo vai ser o mesmo, né, só muda a forma como você declara. Eu particularmente prefiro um pouco do .yml, eu acho ele um pouco mais claro para entender as configurações e vamos utilizar o .yml por aqui, mas fique à vontade para utilizar o .properties se você tiver familiaridade, ok? Bom, dentro desse application.yml, o que que é importante vocês entenderam? Que esse é o primeiro arquivo que o Spring vai ler para buscar as configurações, né, de qualquer biblioteca que a gente tenha. E o que que a gente vai colocar por hora de configuração aqui? Eu vou copiar aqui do meu snippet e vou explicar a propriedade por propriedade. A gente vai colocar isso aqui, deixa eu abrir, estender aqui, né, para que eu explique para vocês.

**[01:35]** Primeiro de tudo, dentro do contexto de server, a gente vai configurar algumas coisinhas. O primeiro deles é o port, né, que é basicamente em qual porta o nosso servidor vai tocar, vai rodar, né, por padrão ele roda no 8080, mas eu vou deixar aqui por deixar um pouco mais explícito. Se você quiser que ele rode no 8081, é só vir aqui e alterar, e executar a sua aplicação, e aí o servidor vai começar a fazer um bind na porta 8081. Entendendo? Então, eu vou deixar 8080, não tem problema. O segundo passo é o compression. O que que é esse compression? É basicamente dizer para o nosso servidor, no caso o undertow, para que ele comprima toda a resposta que ele devolver que for nesse content-type e que no mínimo tenha 1024 bytes de resposta.

**[02:30]** Se passar de 1024, ele vai começar a comprimir esse cara para que a gente responda no protocolo, no content-type gzip, e que ele entregue mais rápido o nosso conteúdo. Então isso aqui é uma pequena performance, principalmente quando estão trafegando JSON muito grande. É bem interessante. E agora a última configuração básica que a gente vai fazer é essa aqui do undertow. Essa aqui do undertow é basicamente configurar as threads, a quantidade de threads que o nosso servidor vai ter. Então, por padrão, a gente configura dois. O worker e o IO. As threads de IO são as threads que vão ficar escutando as novas conexões e jogando elas para serem processadas em uma fila.

**[03:16]** Então esse aqui é interessante você manter baixo. O ideal é que você tenha uma thread por CPU. No caso eu deixei 4, mas você pode configurar depois. Eu deixei até aqui um explicativo do que ela é e de onde você vai encontrar na documentação. Então isso aqui é importante. Eu vou deixar aqui comentado no código final, você não precisa colocar esse comentário. Eu vou deixar para que vocês possam encontrar depois no repositório. E a segunda configuração é a de worker. Lembra que eu falei que a primeira thread é que escuta os sockets de entrada e joga para uma fila? Quem consome essa fila para de fato processar as requisições são essas threads que a gente chama de worker. E aí a gente cria bastante. Estamos criando 64, que é para que ele possa processar várias de uma vez. Eles até falam aqui que esse cara normalmente é alto.

**[04:03]** E o recomendado é ter pelo menos 10 por CPU, mas você pode ter mais. Então eu vou deixar 64 aqui. Mas dependendo de quanto throughput a sua aplicação vai ter, você pode aumentar. É só tomar cuidado porque thread do Java é pesado. Então não extrapole. Uma thread normalmente pesa entre 2 a 3 MB. Então se você colocar, sei lá, 100 aqui, já vai estar ocupando 2 a 3 GB. Então toma cuidado. Eu vou deixar 64. Se o seu computador tiver pouca memória RAM, você pode abaixar. Aqui no âmbito de teste, no âmbito do aprendizado, você pode deixar 10 ou menos. Mas o ideal é que deixe 64. Bom, por hora é só. Se você executar aqui a aplicação, você vai ver que ele já vai estar funcionando.

**[04:53]** Então ele não está usando o profile ainda. Isso aqui é uma das coisas que a gente vai começar a configurar daqui pra frente. Mas, se você quiser, a gente pode até configurar um profile junto. Então, o que são os profiles? Vou configurar aqui. Development. Os profiles é uma maneira de você sobrescrever algo de um outro perfil. Então, por exemplo, o perfil padrão tem essa configuração aqui que a gente viu. Agora, se eu subir com o perfil development, eu estou dizendo por Spring que é pra ler primeiro essa configuração e depois ele sobrescrever essas configurações com a deste arquivo aqui.

**[05:39]** Então, por exemplo, se a gente vier aqui no nosso arquivo main e configurar uma propriedade, e a gente vai configurar Tanto o active profile quanto o default, vamos usar o default. O que eu estou fazendo aqui? Eu estou dizendo por Spring, eu estou setando uma variável de ambiente. O Spring vai ler que é essa aqui. Ou seja, se não setar nenhuma versão do Spring, nenhum profile do Spring, que seria esta outra propriedade aqui, Spring profiles active.

**[06:38]** Se eu não setar nenhuma propriedade ativa do Spring, eu vou cair pro default e a default vai ser developed. E não mais essa daqui que é default. Quer ver? Vou comentar esse do ativo e a gente vai resubir o servidor. E agora ele vai falar, nenhum profile ativo vou cair pro default e o default vai ser development. Nenhum profile setado caindo pro default que é o development. E aí no development ele vai ler as propriedades principais aqui e depois ele vai sobrescrever com os valores que a gente setar aqui. Então, por exemplo, está vendo que ele subiu na porta 8080? Agora se eu setar aqui no development que eu quero a porta 8081 e de worker eu quero apenas 10 e de IO2, por exemplo.

**[07:27]** Na hora que eu subir a minha aplicação de novo, ele vai sobrescrever o que foi configurado aqui no application com o que eu configurei no application development. E aí se a gente for ver aqui, agora ele está na porta 81 e aqui não loga, mas agora ele está usando bem menos threads. Então, no ambiente local, na máquina de vocês, isso aqui já é o suficiente e está muito bom. Então vou até tirar esse comentário porque já está lá no começo. E a gente pode começar assim. Agora e se eu quiser setar já o Spring e não setar como um default? A gente pode utilizar esse cara aqui que ele vai setar o Spring para a gente. Então se eu executar agora, ele não vai falar mais aquela mensagem de não encontrou nenhum profile setado.

**[08:12]** Ele vai encontrar, está vendo? The following one profile is active. Então ele está falando que o profile development está ativo e não mais aquela história de profile default. Só que por padrão a gente usa aqui o defaultzinho mesmo. E se você quiser setar, você pode vir aqui na hora de executar a aplicação e mudar aqui as variáveis de ambiente. Então o Spring ele interpreta essas variáveis de ambiente de maneira tudo maiúsculo. Então, por exemplo, essa aqui é que a gente seta um profile de ambiente, o profile padrão. Só que convertendo ele para variável de ambiente ele vai ser Spring, em maiúsculo, Spring, underline, profiles, underline, active.

**[08:59]** E aí eu coloco algum profile aqui. Então, sei lá, production. Essa variável de ambiente aqui vai ser lida pelo Spring. E aí quando eu executar a minha aplicaçãozinha aqui, ele vai entender que precisa subir com o profile production, está vendo? Porque ele leu aquela variável de ambiente. Preciso setar essa variável de ambiente a todo momento? Não, você não precisa setar. Inclusive vou até mudar o nome e vou salvar aqui. A gente pode deixar sem. E está tudo bem, porque quando estiver sem ele vai ler o profile padrão development. Bacana? Bom, espero que vocês tenham gostado. É assim que a gente começa a ter configurações com base em profiles, com base em perfis da aplicação. E a gente configurou aqui o nosso profile padrão, que seria o development.

**[09:47]** Usando a porta, vamos voltar aqui por 1080. E ele sobrescreve algumas configurações do profile aqui, que é o primeiro profile acelido, que é o application. Combinado? Então, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Adicionando o springboot na camada de infrastructure](../m05-springboot-e-configuracoes/f330-m05-a02-adicionando-o-springboot-na-camada-de.md) · [Rodando mysql local com docker](../m05-springboot-e-configuracoes/f330-m05-a04-rodando-mysql-local-com-docker.md) →
