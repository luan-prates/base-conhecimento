---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Objetos de configuração"
aula: 5
titulo: "Secrets e variáveis de ambiente"
duracao: "09:14"
status: transcrita
conteudo_id: 6864
video_id: "7b4fd544-5372-47db-9110-90e539d4101e"
temas: []
---

# Secrets e variáveis de ambiente

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Objetos de configuração](f305-m05-objetos-de-configuracao.md)

← [Injetando ConfigMap na aplicação](../m05-objetos-de-configuracao/f305-m05-a04-injetando-configmap-na-aplicacao.md) · [Entendendo health check](../m06-probes/f305-m06-a01-entendendo-health-check.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que você já ficou craque e entendeu os conceitos básicos para você trabalhar com config map, nós vamos falar como fazer e mexer com outro tipo de objeto do kubernetes que é chamado de secrets. Para que serve um secret? Adivinha? Para guardar dados mais sensíveis. Qual é a diferença de um secret para um config map? É porque o config map tudo é um pouco mais explícito, o secret ele fica o dado um pouco mais ofuscado, isso não significa que a maior segurança do mundo, porque você vai entender o porquê que não é, mas existem inclusive diversas integrações do kubernetes com vault, com kms ou qualquer coisa desse tipo para ninguém conseguir ter acesso inclusive esse secret. Mas de uma forma ou de outra você vai perceber que existem alguns tipos de secret, secret para docker, secret para isso, para aquilo, mas na prática, no dia a dia, o que você vai mais usar é um secret do tipo opaco, esse tipo de secret o que ele faz é não deixar visível os dados desse secret ali facilmente à vista pra você, mas de uma forma ou de outra você vai perceber que essa visibilidade é uma pseudo visibilidade.

**[01:19]** Vamos lá, vamos brincar um pouquinho com secret, vamos imaginar que na minha aplicação go, vamos imaginar que na minha aplicação go, eu vou criar um outro endpoint aqui chamado de secret, quando acessar aqui barra secret o que vai acontecer, esse cara que vai falar aqui, secret, a minha ideia nesse meu secret vai ser o seguinte, eu vou criar um user, vou criar aqui um password e aqui eu vou falar que vem de uma variável de ambiente que é password e uma variável de ambiente que é user. Um outro ponto importante, a gente tem secret até de autenticação básica, depois você dá uma olhada na documentação do Kubernetes se você quiser saber mais, eu não vou me aprofundar por questões de foco mesmo, você vai perceber que é muito raro você utilizar um outro tipo de secret, mas lembre-se, o importante é você saber que eles existem. Agora que a gente já trabalhou, a gente já pegou o user e o password aqui no formato pra gente trabalhar com secret, eu vou fazer o seguinte, user é user e o password é o password, então vou colocar user aqui password aqui pra gente. Maravilha, então está feito aqui secret vamos gerar uma outra versão, então eu vou dar aqui um build, a nossa versão 5.2

**[03:13]** vamos lá, vou dar um push na nossa versão 5.2, então a partir de agora o nosso programa ele já consegue pegar duas variáveis de ambiente, user e password, muitas vezes essas variáveis podem ser senha do banco de dados ou qualquer coisa desse tipo, então é muito comum a gente trabalhar dessa forma. Agora que a gente já tem isso, eu vou criar um arquivo aqui chamado de secret.txt Nesse arquivo aqui secret.txt eu vou fazer a definição, então vou colocar API, mesmo esquema de sempre né, version, não é secret.txt, eu estou viajando, é secret.yaml, API version v1, kind, secret, metadata eu vou colocar um name, eu vou chamar de go-server-secret e aqui eu vou colocar o tipo, e se você não especificar tipo ainda assim é opaco data e aqui eu vou colocar assim, user dois pontos e password dois pontos, aqui que vem a grande questão, vamos imaginar que o user é o Wesley e o password é 123456, está muito visível isso, então como que o secret trabalha por padrão? Base64, é isso mesmo, então todos os secrets eles devem estar dentro desse arquivo no formato de Base64, então vamos

**[04:58]** transformar o Wesley para Base64, vamos, é com Wesley, Base64, gerei meu Base64 aqui, e está na boa, vamos fazer a mesma coisa com 123456, está aqui 123456 prontinho, então agora eu tenho o meu secret feitinho, todo bonitinho, lindinho e com Base64, então agora está seguro, não está seguro, Base64 não é criptografia, você consegue descriptografar muito rápido, só dá um menos menos decode, de uma forma ou de outra, o importante é que você bate o olho, você não tem de forma visual, o que significa o que está aí por trás, não significa que, como que eu posso dizer, é seguro, mas de uma forma ou de outra, está um pouquinho mais seguro, bom, é padrão do Kubernetes, beleza galera?

**[06:12]** Existem formas para você deixar isso mais seguro, com integrações com sistemas externos de segurança e tal, para ele proteger isso, ele gera um token, é um pouco mais complicado em relação a isso, porque ele usa serviços de outros sistemas, sistemas de terceiros, então vou fazer o seguinte, cubectl apply-f k8s secret, aqui para mim, acabei de criar meu secret, agora como que eu faço para minha variável, para o meu goal aqui, utilizar esse meu secret? Como é que funciona essa parada? Como que eu faço para ele usar realmente esse cara? Então basicamente, se eu quiser transformar esse secret em variável de ambiente, basicamente eu vou aqui do env from normal, e agora ao invés de eu colocar config map ref, eu vou colocar secret ref, e aqui eu vou colocar o nome do meu secret, que é goal server secret, aqui para mim, salvei essa parada, tenho que mudar a versão para 5.2, vamos lá, cubectl apply-f k8s deployment, vamos botar esse cara aqui para rodar, vamos dar aqui um port forward não montou o pod ainda, agora sim, vamos aqui, então nosso config map ainda continua funcionando, e agora vamos ver se o nosso secret funciona, vamos lá

**[07:53]** Wesley123456, então basicamente, mesmo eu tendo botado em base 64, o kubernetes ele desfaz esse base 64 para conseguir informar essa opção ali para a gente no nosso sistema, então isso aqui é um ponto importante, e lembre-se galera, isso aqui acabou virando variável de ambiente, não se esqueça, tudo isso é variável de ambiente, então se eu chegar aqui, cubectl get pod, eu vou entrar nesse cara, cubectl exec-it, menos menos bash, echo user, você vai ver aqui que eu tenho Wesley, legal? Então isso aqui é importante você saber, normalmente quando você for trabalhar com kubernetes, você sempre vai se deparar com secret e é basicamente isso galera, não tem mais muito o que falar, a não ser que você queira utilizar operações mais avançadas, integrando com outros sistemas para tentar proteger essa parada um pouco mais. Maravilha? Basicamente era isso que eu queria passar para vocês pessoal, um grande abraço e até o nosso próximo vídeo.

---

← [Injetando ConfigMap na aplicação](../m05-objetos-de-configuracao/f305-m05-a04-injetando-configmap-na-aplicacao.md) · [Entendendo health check](../m06-probes/f305-m06-a01-entendendo-health-check.md) →
