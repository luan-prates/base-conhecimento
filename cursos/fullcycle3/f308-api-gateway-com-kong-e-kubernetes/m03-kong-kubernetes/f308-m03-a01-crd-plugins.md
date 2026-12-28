---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "Kong & Kubernetes"
aula: 1
titulo: "Crd plugins"
duracao: "07:49"
status: transcrita
conteudo_id: 8684
video_id: "1016d1d4-2c1a-48e5-bb55-8a81841237ba"
temas: []
---

# Crd plugins

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [Kong & Kubernetes](f308-m03-kong-kubernetes.md)

← [Código-fonte](../m02-codigo-fonte/f308-m02-a01-codigo-fonte.md) · [Kong ingress](../m03-kong-kubernetes/f308-m03-a02-kong-ingress.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente viu como fazer a configuração das ferramentas adicionais a gente fez a instalação do kong, agora a gente vai fazer a configuração do kong usando os objetos do kubernetes. E como que o kong faz isso? Como que a gente vai imputar objetos do kong e o kubernetes entender? É através das custom resources definitions. Na prática, são objetos do kong em formato kubernetes, então eu vou lá, então a gente vai ter uma referência para kong plugin, por exemplo, um tipo do kubernetes, um kind kong plugin, que na verdade o kubernetes vai entender, ele vai chamar o ingress controller do kong e esse ingress controller do kong vai fazer a configuração do kong. Então, na prática, para cada entidade do kong, lembra no módulo anterior que a gente tem, a gente vai poder fazer a configuração. Então, por exemplo, a gente tem aqui o kong plugin, que corresponde a entidade plugin. A mesma coisa para o kong ingress, para o kong consumer, para o tcp, para o udp, para o kong kubernetes. Então, para cada entidade, a gente vai ter um objeto do kubernetes correspondente. Então, vamos começar pelo kong plugin. A gente vai fazer a configuração desse kong plugin. A primeira coisa que a gente pode perceber é que tem aqui o api version já não é muito similar ao que a gente estava acostumado nos

**[01:40]** deployments. Se a gente olhar os deployments lá, a gente vê apps v1, e aqui o do rate limit é configuration kong hq. Então, você percebe que já tem uma estratégia de namespace já diferente, já que é do kong ali. O jeito de configurar, a versão da API. O kind é para o plugin, a gente está falando especificamente de plugin. Eu dou um nome qualquer aqui, eu coloquei rate limit in by header. E aqui, na seção config desse objeto, eu vou começar a fazer as configurações do meu rate limit. Então, vamos lá. É bem simples de entender. Aqui a gente tem, eu estou usando rate limit por minuto, então 5 requests por minuto. Eu quero fazer o limit, o rate limit usando o header aqui. Então, isso é importante. Então, o atributo do header lá, para fazer rate limit. A política local. Então, eu não vou usar o rate aqui, eu quero fazer a contagem por cada instância de kong. E o header name, que eu quero fazer o rate limit, é o x-credential identifier. Por que x-credential identifier? A gente vai entender mais em detalhes daqui a pouco. Mas, na verdade, esse cara aqui, quando a gente usa o plugin de OpenID Connect da comunidade do kong, esse plugin, ele cria esse header pra gente, identificando o usuário do token, usando a especificação OpenID Connect. Então, aqui, na real, a gente está usando o valor que vem aqui, é o valor sub do token jwt. Então, isso daqui é uma identificação de usuário, por exemplo. Eu conseguiria identificar, nesse caso aqui, eu estou fazendo rate limit por usuário, usando o sub do token, que o plugin de OpenID transforma em x-credential

**[03:25]** identifier. E o nome do plugin, então aqui, rate limit. Simples assim, você pode ver, é um objeto simples de você configurar. Lembra que isso a gente fazia no módulo anterior, usando o kong, né? E agora a gente não vai usar o kong, né? Então, vamos lá. Lembra que o kong plugin, ele é namespaced, então significa que a gente vai colocar no namespace que a gente gostaria, né? Então, no nosso caso, é o backs. Então, eu vou pegar aqui, vou copiar o caminho aqui do arquivo, né? E vou lá, né? Usando o cubectl apply, né? Então, deixa eu parar esse log aqui. Tá acontecendo um erro, então eu subi aqui. Cubectl, né? Apply, menos f, vou passar o nome do arquivo, rate limit, menos n, backs. Bom, meu namespace backs não estava criado, eu apaguei aqui.

**[04:16]** Eu posso criar o namespace backs. Vou dar um create aqui. Criei. E agora sim, eu vou aplicar esse cara. Então, isso significa que eu fiz a configuração de rate limit por header aqui e eu fiz a configuração do plugin, né? Beleza, então a gente viu o kong plugin. A próxima maneira que a gente tem pra configurar um plugin, né? Lembra que o kong tem a ideia de plugins globais, né? Aqui também você pode fazer isso. Perceba que eu vou usar o promixos, né? Porque eu quero mapear todas as rotas lá, eu quero fazer a mape de todas as rotas minhas, né? Então, eu venho aqui, né? Se a gente olhar, configuration kong-hq-v1-kong-cluster-plugin. Perceba que aqui já não é mais plugin, né?

**[05:06]** É cluster plugin. Qual que é a diferença disso? Esse objeto, ele não é, não tem escopo de namespace, né? Então, ele vale para o cluster todo, né? Então, por isso cluster, por isso kong-cluster-plugin. Eu coloquei aqui, né? O nome do plugin, coloquei que esse plugin vai funcionar pro ingress class kong, né? E coloquei global. Nesse caso, o plugin do promixos, eu não preciso fazer nenhuma configuração específica, eu não quero reescrever nada e eu vou usar o plugin do promixos. E perceba que daí, aqui, essa configuração vale para todos os namespaces, né? Então, a gente vai fazer, vai aplicar a configuração do promixos, né? No nosso cluster e daqui a pouquinho, a gente vai ver tudo isso funcionando. Então, eu vou dar lá o ctl, né?

**[05:52]** Apply, menos F, eu vou passar aqui a minha configuração e vou aplicar no cluster e beleza, eu tenho o feedback lá que essa configuração foi aplicada, muito provavelmente, ela já está refletindo lá no kong, né? Então, veja como é bastante simples, né? Da gente fazer a configuração de plugins, né? Usando o kong, né? Usando o kubernetes. Veja que muda o approach, né? Eu coloco um arquivo declarativo aqui, né? E eu chamo o kubernetes para fazer essa configuração, né? Eu envio esse objeto para o kubernetes, o kubernetes que vai fazer a configuração do meu API Gateway, no caso o kong, né? Então, é bastante simples. Veja que a gente tem alguma característica bem legal aqui, que está no arquivo, então isso eu já posso adicionar, já puxando um pouquinho ali para a ideia de infrastructure as a code, IAC, né? Que você tem arquivos declarativos que fazem como, mostram como criar a sua infraestrutura. Então, perceba que a gente tem alguns detalhes interessantes que mais pra frente a gente vai usar, ali usando, junto com o API Ops, junto com o Git Ops, beleza?

**[07:06]** Então, um arquivo para kong-plugin, para configurar o limit, um arquivo para configurar o kong-cluster-plugin para configurar o kubernetes, porque eu tenho interesse de todos os, de todas as rotas do meu kong, então por isso eu usei o kong-plugin, inclusive tem aqui a label global. Eu fiz a configuração do kong. No próximo, no próximo vídeo, a gente vai, vamos ver o que a gente vai ver, eu acredito que seja o ingress, a gente vai ver a configuração do ingress, então no próximo vídeo a gente vai ver como configurar o ingress do kubernetes, para que essa requisição chegue lá no kong. Então, até lá pessoal!

---

← [Código-fonte](../m02-codigo-fonte/f308-m02-a01-codigo-fonte.md) · [Kong ingress](../m03-kong-kubernetes/f308-m03-a02-kong-ingress.md) →
