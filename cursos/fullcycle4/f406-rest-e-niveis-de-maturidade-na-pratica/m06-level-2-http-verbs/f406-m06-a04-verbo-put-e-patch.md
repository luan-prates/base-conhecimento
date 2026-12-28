---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 2 - HTTP Verbs"
aula: 4
titulo: "Verbo PUT e PATCH"
duracao: "09:48"
status: transcrita
conteudo_id: 14796
video_id: "eca5e7e0-9e96-436f-90bb-d7a5563f45aa"
temas: []
---

# Verbo PUT e PATCH

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 2 - HTTP Verbs](f406-m06-level-2-http-verbs.md)

← [Verbo POST](../m06-level-2-http-verbs/f406-m06-a03-verbo-post.md) · [Verbo DELETE](../m06-level-2-http-verbs/f406-m06-a05-verbo-delete.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuando nossa saga aqui no nosso curso de REST, agora nós vamos falar de dois verbos nessa aula, o put e o pet, que são dois verbos que a semântica deles, é muito importante a gente falar da semântica, você usa o verbo conforme você quiser, mas a semântica está ligada à modificação de um recurso existente, então a a gente tem o PUT e tem o PAT. Inclusive, a título de curiosidade, o PUT já tinha sido estabelecido ali no final da década de 90, mas o PAT só foi ser criado numa RFC em 2010 e ele foi proposto pelo próprio Ray Fielding, que é interessante, né? Então, essa ideia aqui do put é atualizar um recurso existente de forma completa.

**[00:55]** O que significa isso? um customers que tem nome, e-mail, endereço, telefone, etc. Ele tem todos esses dados. Então, eu sou obrigado pela semântica. É a semântica, não tem nenhuma obrigação no verbo em si. Você tem que passar todos os dados, os dados daquele recurso ali. E aí, a API que vai proceder com essa atualização. Ok, então esse é o put. Porém, vamos pensar que em muitas situações uma vez que o recurso já existe na API, eu não quero ter que passar todos os dados, porque eu só quero, às vezes a pessoa só mudou lá o nome dela só mudou algumas informações, só quero passar o nome, então foi pra isso que se criou o patch, que ele é uma atualização, atualizar um recurso existente de forma parcial então aqui eu estou totalmente livre para poder passar as informações que eu quiser.

**[02:08]** Então, se eu passar somente o nome, beleza, eu não preciso passar endereço. Ah, se eu quiser passar somente o endereço, se eu quero passar endereço, é telefone. Ok, não tem problema. Então, vamos fazer aqui a mudança. Vamos pegar aqui a nossa API. Vamos começar pelo próprio Customer aqui. Então, esse aqui é o Update. Eu poderia deixar esse Post aqui? Poderia. Mas a gente pode representar com um verbo melhor. A questão é essa. Então, nós poderíamos usar com o put, mas o pet é um verbo melhor justamente por ele ser mais flexível.

**[03:01]** Então, o put vai ser usado por situações mais específicas. A gente vai falar disso daqui a pouco. Então, o put vai ser usado por situações mais específicas. A gente vai falar disso daqui a pouco. Então, é melhor usar o patch. Então, a gente vai usar o patch aqui na categoria também, na atualização da categoria. Na parte de produtos, aqui também é patch, atualização do produto. Aí, no caso do carrinho, não tem nenhuma atualização em si eu adiciono itens, eu pego ou removo então a gente não tem essa questão de, eu estou atualizando ali os dados e aqui também na order eu não tenho, a gente já falou dessa questão de atualização de order, então agora nos nossos arquivos vamos pegar aqui admin, product, na hora de atualizar um recurso, qual que é esse aqui né?

**[03:58]** Então a gente vai usar o patch. Estou colocando aqui primeiro pelo produto né, mas vamos dar uma olhada no serviço como que eu já deixei colocado. Então, quando eu vou atualizar um produto, eu já deixo todos os campos como facultativos. O único que eu preciso passar é apenas o próprio ID porque eu tenho que identificar o recurso que está sendo chamado de qualquer forma. Então, eu faço a consulta ali e depois a gente vai falar dessa questão aqui dele não existir. Mas eu tenho o IF para todo mundo, porque eu não tenho garantia que ele existe. Então, esse comportamento vai ter lá para o customer também da mesma forma. Então, é muito mais flexível, muito melhor que eu possa passar somente as informações que eu quero.

**[04:45]** Inclusive, dependendo do tanto de dados, isso pode até fazer com que a operação seja mais rápida, não tem que enviar muitos dados ali, eu só preciso enviar alguns, enquanto o put, a semântica exigiria que eu enviasse tudo. Então, temos aqui o admin customer para poder fazer essa mudança também. Então, aqui vem o patch. O patch tem sido muito mais utilizado que o put. Faltou a categoria, né? Admin, category. Então, eu venho aqui e está aqui. Esse aqui é a atualização, né? Está ali o update e tal. então pronto, fizemos aqui as modificações, é uma modificação muito simples agora ele salvou ali, vamos brincar com api.http, porque nunca se sabe o que pode acontecer em uma API, ela pode quebrar a qualquer momento vamos criar aqui um customer e agora vou fazer o update, deu certo.

**[05:51]** Vou criar uma categoria e agora vou atualizar uma categoria. E restou agora o produto, né? Então eu faço aqui a primeira criação do produto e depois o path, tá? Então no caso, por exemplo, aqui do express a gente já tem os nomezinhos aqui, dependendo do framework que você tiver tem frameworks até que permitem que você às vezes coloque um decorator em cima, né? Ou algo desse tipo, que você aponte put e patch ao mesmo tempo. E aí você escolhe o que você vai fazer para não criar outro método, que os dois são para atualizar, aí vem a forma de trabalhar.

**[06:40]** Isso aqui seria uma outra discussão. Mas eu queria falar em relação ao put, né? A gente pode ficar pensando assim, poxa, mas então, onde que eu vou usar o put? Nessa situação justamente que você vê ali que o recurso que você vai utilizar você está querendo fazer uma atualização, então você vai passar todos os dados. Todos os dados. Tá? Isso aqui pode acontecer. Mas tem um cenário que é interessante. Que o put não serve somente para atualizar. Ele é o irmãozinho do post. Estou querendo menosprezar ele não serve somente para atualizar, ele é o irmãozinho do post.

**[07:26]** Estou querendo menosprezar ele não, mas ele é o irmão do post para poder auxiliar ele. Então, eu posso tanto criar ou atualizar. Quer ver um cenário que pode acontecer? Você tem lá um recurso XPTO da vida em que o usuário acaba podendo ter controle sobre o ID. Isso é possível, né? Isso é perfeitamente possível. Mas aí você quer expor uma situação que ele possa determinar isso e na sua regra de negócio pode acontecer de eu fazer a chamada e ver se o recurso já existe, ele atualiza, senão ele cria.

**[08:13]** Então, eu posso fazer um put passando o ID, e nesse caso eu seria obrigado a passar todos os dados, porque eu estou querendo criar ou atualizar, então tem que passar tudo pra tudo dar certo então passei todos os dados lá aí a questão do retorno, se ele criou ou se ele atualizou, aí vai ser outra história com status code que a gente vai ver depois mas aí o put pode ser usado pra esse cenário como também o post pode, entende? Tem muitas pessoas que vão querer deixar, não, quero deixar o post mesmo só para alguns cenários específicos e para poder criar. E o put...

**[09:00]** Posso criar ou atualizar você vai encontrar essas variações porque agora a gente tem uma linguagem com vários componentes e eles podem ser combinados de várias maneiras eu combino o resource com o verbo então a gente acaba tendo esses vários entendimentos mas a questão justamente é você já entrar nesse curso, já abrir a cabeça para não ficar preso somente à semântica padrão dos verbos put e pet. Não, olha, só pode atualizar e etc, não posso mudar nada, vai muito mais além do que isso. Mas a nossa atualização aqui foi bem simples, né? Então, pronto, vamos continuar nossa saga, é isso aí e até a próxima.

---

← [Verbo POST](../m06-level-2-http-verbs/f406-m06-a03-verbo-post.md) · [Verbo DELETE](../m06-level-2-http-verbs/f406-m06-a05-verbo-delete.md) →
