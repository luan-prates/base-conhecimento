---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Gerenciamento de tráfego"
aula: 10
titulo: "Dinâmica do consistent hash"
duracao: "05:27"
status: transcrita
conteudo_id: 7070
video_id: "42685085-1a9c-48c0-b408-2c16d3ed5d3f"
temas: []
---

# Dinâmica do consistent hash

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Gerenciamento de tráfego](f306-m04-gerenciamento-de-trafego.md)

← [Stick session e consistent hash](../m04-gerenciamento-de-trafego/f306-m04-a09-stick-session-e-consistent-hash.md) · [Consistent hash na prática](../m04-gerenciamento-de-trafego/f306-m04-a11-consistent-hash-na-pratica.md) →

## Transcrição

**[00:00]** Bom pessoal, agora eu quero mostrar pra você como que funciona esse conceito que o Issue consegue fazer, para que nós possamos mandar o cara sempre para o mesmo deploy, sempre para o mesmo tipo de pod, para que não tenhamos esse tipo de problema. Esse tipo de recurso o Issue chama de Consistent Hash e você vai entender o porquê. Então vamos aqui na tela do meu computador. Seguinte, olha só que interessante aqui. Eu tenho o meu serviço que quando o tráfego chega nesse meu serviço, uma hora ele vai mandar eu para a versão A, outra hora ele vai me mandar para a versão B. Então, como que eu consigo fazer para o Issue se ligar para qual versão ele vai mandar e uma vez que ele manda o usuário X para a versão A, ele sempre vai mandar o usuário para a versão A. Então, a grande sacada aqui é um conceito que o Issue chama de Consistent Hash. Olha só que interessante.

**[01:02]** Vamos imaginar que no usuário, na minha sessão, na hora que eu fiz a minha requisição, eu coloquei um cookie e nesse cookie eu falei que o cookie user é igual o Wesley. Pode ser qualquer cookie, com qualquer significado. Quando eu colocar esse cookie e eu informar ao Issue que o meu Consistent Hash vai ser baseado em cookie chamado de user, o que vai acontecer? Toda vez que o Issue encontrar um user como cookie, o que ele vai fazer? Ele vai gerar um Hash. Não me pergunte necessariamente como ele gera, mas ele vai baseado naquele nome, ele vai gerar um Hash. E aí, baseado nesse Hash, o que ele vai fazer? Ele vai mandar a requisição para cá e vai mandar para a versão 2. Da próxima vez que acontecer de o mesmo user, acessando o user igual o Wesley, ele vai gerar o mesmo Hash e como ele sabe que aquele Hash foi para a versão A, todas as vezes ele vai mandar o cara para a versão A. Então, é basicamente isso que o Consistent Hash acaba fazendo para a gente. Porém, o Issue não trabalha, por exemplo, apenas com cookie.

**[02:23]** Então, olha só que interessante. Imagina que eu estou fazendo isso baseado no IP do usuário. Então, baseado no IP que o usuário acessa, o que vai acontecer? Ele vai gerar um Hash. E baseado nesse Hash, ele vai mandar o cara sempre para a mesma versão. Então, olha só que interessante. Já dá para perceber que, por exemplo, se você está dentro de uma empresa e todo mundo dentro dessa empresa sai para a internet com o mesmo IP, já dá para perceber que todo mundo que estiver acessando determinado sistema da empresa sempre vai bater na mesma versão, porque o Hash vai ser o mesmo. Então, essa que é a ideia principal de como a gente faz para trabalhar com Consistent Hash. Então, esse é um recurso bem legal que o Issue tem, porém eu tenho um disclaimer extremamente importante. Inclusive, eu fiz uns testes agora há pouco. Existe, inclusive, um Issue do GitHub aberto, que é o seguinte.

**[03:20]** Esse esquema de Consistent Hash, ele funciona apenas se você não trabalhar necessariamente com peso. Então, a versão vai para 80% e aí é 20%. Se você trabalhar com aquele peso na hora que você vai utilizar o Virtual Service, isso aí não funciona. É uma feature que o Issue tem que implementar ainda, pelo menos no momento que a gente está trabalhando agora, isso não funciona. Então, nesse momento, quando você for trabalhar com o seu Virtual Service, o Virtual Service vai poder ter apenas um subset que vai mandar para sua Destination Rule e na Destination Rule vai ter apenas um subset também. Então, esse é uma alimentação que realmente é uma limitação bem forte, na minha opinião, mas é o que é.

**[04:15]** Temos que aproveitar o que temos e utilizar se fizer sentido para você. Um ponto importante para você se ligar é que existem alguns tipos de Hash, de formas de você trabalhar com Consistent Hash. Uma forma é utilizando o HTTP Header Name, ou seja, eu passo um header na requisição, que eu vou fazer, e baseado nesse header ele vai gerar o meu Hash e daí vai sempre mandar eu para o mesmo cara. Tem o HTTP Cookie, que é o que eu mostrei para vocês, que eu dei um exemplo. A gente tem com o UseSource IP, que ele vai pegar o IP do cara e a gente tem também com o HTTP Query Parameter Name, basicamente você passa um parâmetro ali na Query do cara, ele vai verificar se existe esse parâmetro, se existe, gera um Hash, baseado no Hash, manda sempre para o mesmo cara.

**[05:11]** Maravilha? Obviamente, eu não vou deixar apenas isso falando, só falando esse conceito, eu quero implementar junto com você, então no próximo vídeo a gente vai fazer isso e vamos ver se essa parada realmente funciona. Vamos lá!

---

← [Stick session e consistent hash](../m04-gerenciamento-de-trafego/f306-m04-a09-stick-session-e-consistent-hash.md) · [Consistent hash na prática](../m04-gerenciamento-de-trafego/f306-m04-a11-consistent-hash-na-pratica.md) →
