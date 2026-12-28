---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "Service Discovery e Consul"
aula: 4
titulo: "Visão geral do Consul"
duracao: "05:48"
status: transcrita
conteudo_id: 7255
video_id: "3b2a6468-9373-48c2-b146-180c6e81e8a3"
temas: []
---

# Visão geral do Consul

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [Service Discovery e Consul](f316-m06-service-discovery-e-consul.md)

← [Entendendo o contexto](../m06-service-discovery-e-consul/f316-m06-a03-entendendo-o-contexto.md) · [Service registry](../m06-service-discovery-e-consul/f316-m06-a05-service-registry.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior você conseguiu entender o contexto onde entra a parte de Service Discover. E agora a gente vai começar a falar de uma das ferramentas que conseguem prover esse tipo de solução para a gente, que é o console da HashCorp. Então o que a gente vai fazer agora? A gente vai entender um pouco melhor como que funciona essa ferramenta, em qual contexto que ela entra, quais são as suas funções. A gente vai entender que o console é muito além, inclusive, de Service Discovery, tá? Mas é importante a gente ter uma visão geral. Então vamos dar uma olhada aqui e entender como é que o console funciona. Seguinte, meu povo, HashCorp Console.

**[00:46]** HashCorp é uma empresa que normalmente fornece serviços e aplicações, inclusive open source fantásticas pra essa área de DevOps, pra essa área de infraestrutura, pra essa área aí de SRE. Uma das ferramentas que a HashCorp faz é o console, mas ela tem o Nomad, tem o Waypoint, tem o Vault. Então, assim, tem muita ferramenta interessante. Depois você tem que entrar. Se você não conhece a HashCorp, você precisa conhecer, tá? Não tem como. Terraform é da HashCorp. Então, assim, tem bastante coisa interessante aí pra gente. Então, nesse vídeo especificamente, eu quero dar uma geral para que você consiga entender de forma a mais global assim sobre o cônsul em si tá então normalmente quando a gente fala em cônsul uma das primeiras coisas que vem na cabeça das pessoas são funcionalidades focadas em service Discovery e isso não é errado inclusive porque porque realmente o Consul faz muito bem esse serviço, ele faz isso de uma forma muito leve e realmente simplificada, tá?

**[01:53]** Então, assim, o Consul realmente é uma ferramenta madura que consegue trabalhar em diversos tipos aí de ambiente, sistemas operacionais e é totalmente agnóstico a linguagem de programação, a tipo de aplicação e qualquer coisa desse tipo. Legal? Por outro lado, o console tem outros recursos muito interessantes. Por exemplo, ele tem esse recurso de Service Segmentation, que eu acabei falando um pouco no vídeo anterior, onde eu consigo segmentar e falar que esse serviço não pode acessar aquele. O console tem também um formato que ele consegue atuar também, nesse caso, para nos ajudar no processo de load balancing na borda mesmo, nos ads com layer set da internet, que entra no final das contas, fora da rede para entrar ali para a gente.

**[02:40]** Outra coisa também que o Consul faz, Key Value Storage. O que isso significa? sabe aquelas variáveis de ambiente, aquelas variáveis de configuração configuração de banco de dados gateway de pagamento, key secrets e um monte de coisa a gente tem que trabalhar com milhares de aplicações e a gente tem muitas dessas informações, já pensou se você tivesse um banco de dados próprio pra armazenar essas informações? Quando você fosse passar ali no seu pipeline de CI, CD e etc, a gente conseguisse também injetar essas informações e deixar sua aplicação toda bonitona? Então, o console consegue fazer o gerenciamento dessas chaves barra valor para você conseguir trabalhar. Coisas interessantes também, curiosidade, console tem versão open source, tem versão enterprise também, normalmente versão enterprise da backup automatizado, tem outras ferramentas, dá uma olhada no site ali do console.

**[03:36]** Acho que é console.io, depois a gente acessa para dar uma olhada de forma geral. Outros recursos que o console acaba também trazendo aí pra gente são recursos também focados na parte de segurança. Como assim segurança? Imagina que um serviço tem que falar com outro, eu consigo garantir certificados, ele consegue trabalhar com Mutual TLS, pra isso você consegue trabalhar com Service Mesh, você consegue colocar com o mútuo ao tls para isso você consegue trabalhar com o serviço e mexe você consegue colocar proxies entre a os seus serviços para que você consiga utilizar então assim o consumo realmente tem muita coisa bacana mas agora eu quero dar um disclaimer falar algo aqui que é importantíssimo para você entender e não compreender errado aqui o porquê e qual é o limite que a gente vai aprender e falar um pouquinho sobre console aqui, tá?

**[04:31]** O que que acontece? Esse não é um módulo aprofundado que vai mostrar tudo quanto é recurso do console, tá? O nosso objetivo aqui é utilizar o console como ferramenta pra gente entender um pouco melhor sobre Service Discover. A gente está falando sobre comunicação entre serviços. Para comunicar, a gente precisa entender sobre Service Discover. Somente console daria para você fazer um curso gigante. Fora isso, daria para fazer curso sobre certificação REST Corp para console. Então, assim, não é uma ferramenta que você simplesmente com alguns vídeos consegue mostrar e não é nem o nosso intuito aqui mas o meu objetivo com certeza vai ser fazer o que? Fazer com que você consiga entender um pouquinho mais na prática e quais ferramentas que nesse caso a gente está utilizando o console para você entender na hora que a gente for falar de Service Discovery.

**[05:27]** Inclusive, por exemplo, quando você trabalha com Kubernetes, a gente trabalha com Service Discovery. Então, olha só que interessante. Inclusive, dá para rodar console no Kubernetes. Interessante, né, galera? Então, vamos fazer o seguinte. No próximo vídeo, a gente vai se aprofundar um pouquinho mais sobre esse mundo no console. Então,

---

← [Entendendo o contexto](../m06-service-discovery-e-consul/f316-m06-a03-entendendo-o-contexto.md) · [Service registry](../m06-service-discovery-e-consul/f316-m06-a05-service-registry.md) →
