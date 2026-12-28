---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Fundamentos da arquitetura de software"
modulo: "Resiliência"
aula: 6
titulo: "API Gateway"
duracao: "06:15"
status: transcrita
conteudo_id: 7492
video_id: "b91ef291-8ebf-4186-805a-9d9882dd27f5"
temas: []
---

# API Gateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Fundamentos da arquitetura de software](../f315-fundamentos-da-arquitetura-de-software.md) › [Resiliência](f315-m05-resiliencia.md)

← [Circuit breaker](../m05-resiliencia/f315-m05-a05-circuit-breaker.md) · [Service mesh](../m05-resiliencia/f315-m05-a07-service-mesh.md) →

## Transcrição revisada pela plataforma

Vamos falar sobre o que é uma API Gateway. O API Gateway é quem centraliza o recebimento de todas as requisições que estão acontecendo na sua aplicação, ou seja, todas as requisições passam por ela e ela vai aplicar regras, políticas, plugins, etc, para continuar essa requisição ou negá-la. 

 

O grande ponto é que a API Gateway tem total capacidade, naquele momento, de entender as necessidades individuais de cada sistema, de cada serviço. E, baseado nelas, podem rejeitar e tomar diversas decisões. No nosso caso, quando estamos falando em resiliência, podemos evitar uma série de coisas chatas que possam estar acontecendo. Por exemplo: eu tenho um sistema que precisa ter autenticação, o que acontece? Eu vou falar que só pode acessar aquela URL se estiver autenticado. Vamos imaginar que tentam fazer um robô e esse robô vai ficar batendo no meu servidor o tempo inteiro, no meu serviço, tentando se autenticar ou tentando acessar uma determinada URL. O que o meu sistema faz no final das contas? Se o usuário e a senha forem diferentes, retorna “não”, então o meu sistema tem que ficar processando e isso consome recursos, pois ele está batendo na minha máquina. 

 

O API Gateway tem condição, por exemplo, de validar que se quem está batendo na minha API Gateway está autenticado ou não, ele tem que fornecer um token JWT para eu validar, se ele não estiver validado, não passa nem da portaria. É como se você morasse em um condomínio fechado, se alguém quiser tocar a campainha da sua porta, tem que passar pela portaria antes e a nossa portaria é a API Gateway. Então isso é algo extremamente importante nos dias de hoje. Cada dia mais você vê empresas trabalhando com API Gateway e o legal disso é que, das grandes API Gateways que existem no mercado, têm recursos, plug ins que fazem muita coisa, que vão te ajudar no dia a dia, que é a sua aplicação. 

 

Eu vou dar um exemplo para você de uma API Gateway bem famosa chamada Kong. Essa API Gateway pode ser utilizada tanto stand alone, ou seja, na frente de diversas aplicações, como até o Ingress Controller em um Kubernetes. E o mais bacana é que, por exemplo, essa Kong utiliza por trás dos panos o próprio nginx, olha só que interessante. Com diversos plugins eu consigo, por exemplo, trabalhar com Rate Limit e consigo trabalhar com health check, ou seja, eu consigo falar: olha essa URL, esse sistema, vai receber até 100 requisições por segundo, sendo que o que vier autenticado dessa forma pode fazer 50, os outros podem fazer 50. Assim, consigo trabalhar com prioridade, que foi o que eu acabei falando para você. 

 

Outra coisa interessante: a própria API Gateway pode fazer o health check de forma ativa para a gente. E dessa forma o que acontece? No final das contas, conseguimos perceber claramente que, se aquela aplicação não estiver saudável, o próprio API Gateway para de fazer o apontamento e já retorna um erro para quem está chegando. Se estiver saudável, ele ainda coloca no meio do sistema. Então perceba que recursos como esse acabam nos ajudando. 

 

API Gateway consegue fazer tantas coisas, que às vezes temos que tomar cuidado para ela não aplicar regras de negócio involuntariamente. Vamos imaginar que estou recebendo um XML gigante, mas no meu programa ele só trabalha com JSON, eu posso colocar um plugin no API Gateway que todas as vezes que ele receber um XML, ele o transforma em um JSON ou eventualmente eu tenho uma lambda function e eu quero que quando alguém acesse a XPTO.com.br/produtos, ele execute uma lambda function lá na WS. Portanto a API Gateway consegue fazer esse tipo de coisa. 

 

Perceba, a API Gateway é um mundo muito fantástico, porque você consegue trabalhar desde autenticação, autorização, rate limiting, transformações, consegue adicionar, remover coisas dos headers e consegue trabalhar com log. Dá para fazer muita coisa em cima desses recursos e obviamente você vai ouvir falar mais sobre isso aqui na Full Cycle. Então essa é a nossa grande pegada e como a API Gateway consegue nos ajudar a colocar aquelas estratégias que falamos agora há pouco, para nos ajudar no processo de resiliência nas nossas aplicações. Até o nosso próximo vídeo!

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai falar sobre um assunto muito bacana, tá? E eu quero que você tenha uma ideia bem interessante em relação a isso, tá? Que é sobre API Gateway. O que é uma API Gateway no final das contas? O API Gateway é um camarada que centraliza o recebimento de todas as requisições que estão acontecendo ali na sua aplicação, ou seja, todas as requisições passam por ela, tá? E ela vai fazer o que no final das contas? Aplicar regras políticas, plugins e etc, para continuar essa requisição ou negar a requisição. O grande ponto de tudo isso é que a API Gateway, ela tem total capacidade naquele momento de entender as necessidades individuais de cada sistema, de cada serviço, e baseado nelas, elas podem rejeitar, ela pode tomar diversas decisões, tá? No nosso caso, quando a gente está falando em resiliência, a gente pode evitar uma série de coisas chatas que possam estar acontecendo. Por exemplo, eu tenho um sistema que precisa ter autenticação, legal? Vamos imaginar, eu tenho um sistema que ele precisa ter autenticação, aí o que que acontece? Eu vou falar que só pode acessar aquela URL se o cara tiver autenticado. Aí vamos imaginar que o cara tenta fazer um robô, e esse robô vai ficar batendo no meu servidor o tempo inteiro no meu serviço, tentando se autenticar ou tentando acessar uma determinada URL, e o

**[01:44]** que o meu sistema faz no final das contas é, se o usuário e a senha forem diferentes, retorna não. E o meu sistema, ele tem que ficar processando essa parada chata. Isso consome recurso, o cara está batendo na minha máquina, tá? O API Gateway, ele tem condição, por exemplo, de validar que se o cara que está batendo na minha API Gateway está autenticado ou não, esse cara, sei lá, ele tem que fornecer um token JWT pra eu validar. Se esse cara não tiver validado, ele não possa nem dar portaria, é como se você morasse num condomínio fechado. Se alguém quiser bater a campainha da sua porta, ele tem que passar pela portaria antes, e a nossa portaria é a nossa API Gateway, tá? Então isso aí é algo extremamente importante nos dias de hoje, cada dia mais você vê empresas trabalhando com API Gateway, e o muito legal disso é que grandes, das grandes API Gateway que existem no mercado, elas têm recursos, plugins que fazem muita coisa que vão te ajudar no dia a dia com a sua aplicação, tá? Eu vou dar um exemplo pra você de uma API Gateway bem famosa, que é chamada de Kong. Essa API Gateway, ela pode ser utilizada tanto stand-alone, ou seja, na frente de diversas aplicações, como até um ingress controller num Kubernetes da vida, tá? E o mais bacana é que, por exemplo, essa Kong, ela utiliza por trás dos panos o próprio Nginx, né? Então olha só que interessante, galera. E com diversos plugins, eu consigo

**[03:26]** fazer, por exemplo, trabalhar com rate limiting, consigo trabalhar com health check, ou seja, eu consigo falar, olha, essa URL, esse sistema, vai receber até 100 requisições por segundo, sendo que o cara que vier autenticado dessa forma, pode fazer 50, os outros caras podem fazer 50, eu consigo trabalhar ali com prioridade, que foi o que eu acabei falando ali pra você, legal? Outra coisa interessante, o próprio health check, a própria API Gateway pode fazer, de forma ativa, o health check pra gente, e dessa forma, o que acontece, no final das contas, a gente consegue perceber claramente que, se aquela aplicação, ela não estiver saudável, o próprio API Gateway para de fazer o apontamento pra ela, e já retorna um erro pra quem tá chegando, se tiver saudável, ele bota o cara no meio do sistema ainda, tá? Então perceba que recursos como esse, acabam nos ajudando. API Gateway consegue fazer tanta coisa que, às vezes, a gente tem que tomar até cuidado pra ela não aplicar, né, involuntariamente, vamos dizer ali, regras de negócio. Vamos imaginar que eu tô recebendo um XML gigante, mas o meu programa, ele só trabalha ali com um JSON, o API Gateway, eu posso colocar um plugin, que todas as vezes que ele receber um XML, ele transforma esse XML num JSON. Ou, eventualmente, eu tenho uma Lambda Function, e essa Lambda Function aí, eu quero que quando o cara acesse a xpto.com.br

**[05:12]** barra produtos, ele execute uma Lambda Function lá na AWS. Então a API Gateway consegue fazer esse tipo de coisa, tá? Então perceba, API Gateway é um mundo muito, muito fantástico, porque você consegue trabalhar desde autenticação, autorização, rate limiting, transformações, você consegue adicionar, remover coisas dos headers, você consegue trabalhar com log, dá pra fazer muita coisa em cima desses recursos, tá? E, obviamente, você já vai ouvir falar mais sobre isso ainda aqui na Fullsign. Legal? Então essa que é a nossa grande pegada, e como a API Gateway, ela consegue ajudar a gente a colocar aquelas estratégias que a gente falou agora há pouco, para nos ajudar no processo de resiliência nas nossas aplicações.

**[06:10]** Maravilha? É isso aí galera, um grande abraço e até o nosso próximo vídeo.

---

← [Circuit breaker](../m05-resiliencia/f315-m05-a05-circuit-breaker.md) · [Service mesh](../m05-resiliencia/f315-m05-a07-service-mesh.md) →
