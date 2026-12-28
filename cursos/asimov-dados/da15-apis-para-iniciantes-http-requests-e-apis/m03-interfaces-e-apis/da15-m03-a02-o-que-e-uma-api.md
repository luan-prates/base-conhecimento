---
tipo: aula
curso: "Analista de Dados"
disciplina: "APIs para iniciantes - HTTP, Requests e APIs com Python"
modulo: "Interfaces e APIs"
aula: 2
titulo: "O que é uma API"
duracao: "05:36"
status: transcrita
conteudo_id: 58651
video_id: "3b9899b1-e70b-401f-8a02-3fc79e706d50"
temas: []
---

# O que é uma API

[Analista de Dados](../../00-analista-de-dados.md) › [APIs para iniciantes - HTTP, Requests e APIs com Python](../da15-apis-para-iniciantes-http-requests-e-apis.md) › [Interfaces e APIs](da15-m03-interfaces-e-apis.md)

← [O que é uma interface](../m03-interfaces-e-apis/da15-m03-a01-o-que-e-uma-interface.md) · [O surgimento da API REST](../m03-interfaces-e-apis/da15-m03-a03-o-surgimento-da-api-rest.md) →

Material: <https://drive.google.com/file/d/1742ZMi6IhDZ1o8Tiayh37IAyZK8B3N0Y/view?usp=sharing>

## Transcrição

**[00:00]** Beleza, galera! Agora que a gente já entendeu o que são interfaces, vai ficar um pouco mais fácil a gente entender o que são as APIs. Essencialmente, uma API é uma interface padronizada que vai conectar algum sistema, um site, um aplicativo, um serviço na web ao meu código. E da mesma forma como a gente falou anteriormente, essa interface vai esconder a complexidade daquele sistema, daquele site, daquele aplicativo e disponibilizar alguns pontos de acesso onde meu código consegue encostar e interagir com aquele sistema. Uma distinção importante para fazer aqui, e é o que eu quero abordar nessa aula, é a ideia de API sempre tem que funcionar na internet? E a resposta para isso é não. Por mais que a gente esteja acostumado a pensar API e falar em APIs de sites, de coisas assim, existem outros tipos de API que não funcionam na internet.

**[00:52]** O nome técnico para as APIs que funcionam na internet são Web APIs, APIs da web, e especificamente o modelo mais famoso, que vai ser o modelo que a gente vai abordar aqui no curso, são as APIs Web REST. As APIs REST seguem um padrão de design que faz com que elas tenham alguns aspectos específicos que a gente vai discutir um pouquinho mais pra frente. Mas nessa aula aqui eu quero mostrar pra vocês a ideia de que existem outras APIs que não estão na internet e que fazem parte do mundo da programação mesmo assim. Eu tenho alguns sites aqui abertos que eu vou mostrar pra vocês, os links estão todos lá na apostila também, mas é mais aqui só pra apresentar e pra vocês entenderem esse conceito. Por exemplo, eu estou aqui aberto na API do Windows. Então, o Windows como sistema operacional possui uma API onde eu posso criar um código que vai se conectar com elementos específicos do ambiente Windows.

**[01:45]** Então, pra eu não ter que descer lá num nível muito profundo e entender exatamente todas as coisas que a Microsoft fez pra montar o Windows, eles fornecem uma API pra que eu conecte com um ponto específico. Sei lá, criar uma janela, desenhar alguma coisa na tela, pegar algum tipo de valor, esse tipo de coisa eu posso fazer na API do Windows. Da mesma forma, existe uma API do Linux. Então, existem algumas funções mais ou menos padrão pra fazer algumas atividades, algumas consultas internas do ambiente do Linux que estão aqui listadas. Obviamente eu não entendo muito bem, não é nem de perto a minha especialidade, mas existem aqui mais ou menos tudo pronto pras pessoas que querem interagir com o sistema do Linux de uma forma um pouquinho mais fácil do que ter que ir diretamente lá e saber muito por dentro do sistema.

**[02:33]** De novo, sempre tocando nessa tecla que as APIs estão escondendo a complexidade do sistema e permitindo que o meu código acesse alguns pontos daquele sistema sem que eu precise conhecer profundamente toda a complexidade. Aqui tem uma API que eu tô um pouquinho mais familiarizado que a API do Python. Então, a própria biblioteca padrão do Python, ela pode ser considerada uma API, e vocês podem ver que eles mencionam até aqui APIs, então alguns módulos são desenhados especificamente pra encorajar a portabilidade de Python, fazendo uma camada de abstração de detalhes de plataforma em APIs neutras. Então eles realmente consideram que a biblioteca de Python é uma API. E obviamente, não tem como ser diferente, se eu entrar aqui assim dentro da biblioteca padrão e ler um artigo, a sessão sobre listas, por exemplo, as listas são uma abstração que são criadas em Python pra esconder algum tipo de complexidade acontecendo lá na memória do meu computador, por exemplo.

**[03:30]** Então, desse ponto de vista, claramente a biblioteca padrão de Python é uma API. Existe uma abstração que o Python exibe e fala, cara, se tu quer criar uma coisa que tem uma sequência de elementos, cria uma lista. E a forma como isso vai funcionar lá dentro do meu computador, isso pra mim não tanto faz, né? Eu só vou querer usar lista, seja em qualquer computador que eu estiver trabalhando, em qualquer versão de Python, eu espero que a lista vai funcionar da mesma forma. Por isso que ela faz parte, digamos, da API padrão de Python. Uma biblioteca de Python aqui, Matplotlib, que é usada pra plotar gráficos, ela também considera como tendo duas APIs diferentes. Então, eles têm uma API que eles chamam de Axis, que é pra construir figuras de uma forma mais explícita, botando cada um dos elementos, e eles têm uma API que eles chamam de PyPlot, que é uma API mais de alto nível, onde eu só vou criando plots e eles vão botando tudo dentro da mesma figura.

**[04:21]** Não vem tanto aqui ao caso detalhes, se vocês estiverem interessados, a gente tem cursos também de Matplotlib na plataforma, mas eu só estou mostrando aqui pra vocês a ideia de que existem APIs em diversos lugares relacionados com programação, sempre que existe algum tipo de abstração, algum tipo de sistema cuja complexidade está sendo escondida. E pra finalizar, um exemplo mais distante ainda, aqui é a API do Vulkan, pra quem não conhece Vulkan, é como se fosse uma API gráfica com a qual a gente pode desenvolver jogos, coisas assim. Eu não conheço também muito profundamente, não é nem perto da minha área de especialização, mas se vocês verem aqui o que eles mesmos comentam no site deles, Vulkan é um padrão da indústria que permite que os desenvolvedores consigam desenvolver pra diversos dispositivos usando a mesma API de gráficos.

**[05:10]** Então eles podem desenvolver jogos, desenvolver coisas desse tipo, usando sempre essa API do Vulkan, e esse Vulkan vai se preocupar se isso vai acabar no Linux, se isso vai acabar no Windows, se isso vai acabar num videogame. Então beleza galera, espero que tenham entendido mais ou menos esses conceitos que eu estou falando, porque agora a gente vai passar de fato pras APIs web no estilo REST. Eu vou explicar pra vocês o que isso significa na próxima aula.

---

← [O que é uma interface](../m03-interfaces-e-apis/da15-m03-a01-o-que-e-uma-interface.md) · [O surgimento da API REST](../m03-interfaces-e-apis/da15-m03-a03-o-surgimento-da-api-rest.md) →
