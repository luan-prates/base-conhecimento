---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Cert-manager"
aula: 1
titulo: "Instalando cert manager"
duracao: "08:32"
status: transcrita
conteudo_id: 6946
video_id: "0d7216b3-6809-4bfb-86d8-4e6c5cc78ab6"
temas: []
---

# Instalando cert manager

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Cert-manager](f305-m10-cert-manager.md)

← [Configurando Ingress e DNS](../m09-ingress/f305-m09-a04-configurando-ingress-e-dns.md) · [Configurando e emitindo certificado](../m10-cert-manager/f305-m10-a02-configurando-e-emitindo-certificado.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai falar de um cara extremamente importante que nós não podemos deixar, porque no final das contas eu quero que vocês saiam aqui desse curso com um mínimo tendo a oportunidade de conseguir colocar um sistema no ar com o Kubernetes. E a gente sabe que trabalhar com TLS hoje é requisito básico, então não faria nem sentido eu te ensinar a mexer com Ingress e etc, e não ensinar você a fazer a configuração do TLS. Por outro lado, o que acontece? Esse processo é um processo, eu não digo que é chato porque é fácil de forma geral, mas o processo de instalação desse cara olha, vocês sabem comigo que eu não gosto de ficar seguindo documentação e colar e etc, mas cara, não tem muito jeito. Eu tenho que copiar e colar algumas coisas, eu vou mostrar como que faz o processo e depois a gente vai digitar os manifestos, mas o processo de instalação vai ser totalmente necessário a gente fazer pegando da documentação. Agora tem uma coisa muito importante que eu queria falar aqui pra você. Existem duas formas de forma geral, de duas formas de forma geral foi boa, existem duas formas gerais para você fazer a instalação de certificados no Kubernetes. A primeira forma aqui, eu inclusive quero mostrar aqui pra vocês, que o próprio Ingress ele sugere, quando a gente instalou, ele coloca aqui TLS, os hosts que você quer colocar, deixa eu ver se eu acho aqui, se o TLS

**[01:42]** estiver enabled, ele fala aqui, você cria um secret e você passa o CRT do seu certificado e aqui do seu certificado e o que acontece quando você faz isso no final das contas, quando você faz a configuração ali do TLS, ele vai ler o seu CRT, vai ler a sua key e daí está aplicado o seu certificado, então se você for comprar um certificado SSL normal, você pega esses camaradas, cria o secret, bota lá o conteúdo do seu certificado e aí você faz a configuração básica aqui, então se você perceber, ele adiciona essa linha aqui na configuração do Ingress, chamado TLS hosts e você vai passar o secret name e esse secret é baseado nesse cara aqui, então essa é uma opção mas hoje em dia, você já deve saber que nós temos um camarada que é o search manager, naquele projeto let's encrypt e o que esse camarada faz, ele gera os certificados para a gente automaticamente e além de fazer isso, ele toma conta para renovar os nossos certificados, então ultimamente todo mundo que eu conheço está utilizando isso ao invés de ficar gastando dinheiro com certificado e tendo que ficar renovando, tendo que ficar alterando o servidor e tudo mais, hoje eu quero ensinar pra vocês como que você vai fazer o seu processo de configuração de certificado utilizando

**[03:25]** aí o search manager para que fique tudo um pouco mais fácil, porque dessa forma aqui é bem tranquilo, você pega o certificado, coloca mais essas três linhas, cria esse secret com os dados do seu certificado e vai estar tudo ok, legal? Então galera, vamos lá, vamos fazer o processo de instalação aqui do search manager, na própria documentação aqui do search manager, você entra em searchmanager.io //docs installation kubernetes, ele mostra como é que você faz a instalação, e assim, a instalação de forma geral é simples, é muito copia e cola e tudo mais, mas a ideia principal é que você vai instalar um manifesto deles aqui, o searchmanager.yml, se você estiver usando o google, o cloud platform, o gke, ele vai pedir para você rodar um comando, simplesmente para garantir que você vai ter permissão, somente para você saber, o kubernetes ele trabalha com um permissionamento, e esse permissionamento ele vai estar ligado diretamente ao seu usuário, e o seu usuário é um usuário que está cadastrado lá no serviço de identidade da sua cloud, então ele tem que falar que o seu usuário é referente a esse cara no kubernetes, e esse cara no kubernetes tem acesso à instalação desses tipos de role aqui que ele vai trabalhar, ele está fazendo o attachment aqui para mim, eu acredito que o meu já está com essa parada, mas eu posso copiar aqui e colar, opa, posso copiar aqui e colar, ele vai fazer isso automaticamente aqui para mim,

**[05:10]** não estava, então foi até importante a gente criar essa role binding aqui, agora nisso o que acontece, ele tem a opção que você pode instalar usando o helm também, ou você tem a opção que você pode instalar baseado no passo a passo que ele vai mostrar aqui pra gente, só porque a gente instalou usando o helm no ingress, aquela vez, eu não vou instalar o search manager com o helm agora, a gente vai fazer diferente, somente para a gente poder variar um pouquinho, e um ponto importante, normalmente, da mesma forma quando você está trabalhando com o ingress, você cria um namespace para o ingress, eu falei isso anteriormente, você pode fazer, você deve fazer na realidade, criar um namespace específico para o search manager, para não ficar misturando com seus pods, ele vai ter ali basicamente os seus permissionamentos e etc, então aqui o primeiro passo, eu vou seguir esse passo a passo primeiro, não tem como a gente fugir, eu vou criar um namespace, cubectl create namespace, se você dá um cubectl get namespace, ele vai mostrar todos os namespaces que eu tenho, esses aqui são os padrões que tem do kubernetes, o default que é o que a gente está rodando, e o search manager que a gente acabou de criar. Agora que a gente fez isso, o que eu posso fazer? Eu posso fazer a instalação baseada usando o Helm, ou eu posso fazer a instalação manual aqui, legal? Então como que eu posso fazer aqui? Eu posso

**[06:54]** copiar esse camarada, esse cara aqui, deixa eu ver, na realidade eu não queria fazer pela instalação dessa forma, deixa eu só ver uma forma aqui, porque aqui é como ele vai trabalhar com o Helm, eu quero pegar para a instalação por esse cara daqui, que tem as nossas cluster definitions, então eu vou colocar esse cara aqui para a gente instalar, opa, veio com bola aqui, e ele está instalando ali tudo que eu preciso, e vai que vai, show? E agora eu vou dar um kubectl get pods, ok? kubectl get pods menos n, que é de namespace, set-manager, então aqui o meu set-manager rodando agora aqui para mim, beleza? Agora que esse meu cara está instalado aqui bonitão, eu vou ter que fazer o seguinte, eu vou ter que criar um camarada que a gente chama de set-issuer, que é o camarada que vai poder fazer a geração, o issuer do nosso certificado, então no próximo vídeo a gente continua aí e você vai perceber que a parada é mais simples do que muita gente imagina, fechou? Vamos lá!

**[08:32]** E aí

---

← [Configurando Ingress e DNS](../m09-ingress/f305-m09-a04-configurando-ingress-e-dns.md) · [Configurando e emitindo certificado](../m10-cert-manager/f305-m10-a02-configurando-e-emitindo-certificado.md) →
