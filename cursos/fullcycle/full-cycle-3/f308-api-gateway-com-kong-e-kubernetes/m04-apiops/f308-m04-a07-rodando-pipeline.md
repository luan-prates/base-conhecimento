---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "APIOps"
aula: 7
titulo: "Rodando pipeline"
duracao: "14:25"
status: transcrita
conteudo_id: 8935
video_id: "fc1c13d9-948d-4aef-a604-7d465646f392"
temas: []
---

# Rodando pipeline

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [APIOps](f308-m04-apiops.md)

← [Instalando_argo](../m04-apiops/f308-m04-a06-instalando-argo.md) · [K6 testkube](../m05-iniciando-com-testes-de-carga/f308-m05-a01-k6-testkube.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente fez aqui a configuração do Argo, né? A gente conseguiu lá fazer... A gente instalou o Argo no nosso cluster, né? Agora é o momento de a gente fazer o deployment das nossas aplicações, usar as apps. Só relembrando, as apps são... A gente pode usar essa estratégia de usar GitOps, né? A gente fez umas customizações do Kubernetes. Então, basicamente, tem aqui a application, né? O nome dela, o namespace, os finalizers. O source, né? Lembra a origem, o repositório de origem e nome de tal, os nossos manifestos, né? Destino, né? Então, no nosso Argo aqui, né? A gente vê nenhuma configuração. Está zero aqui, né?

**[00:45]** A gente vai começar a aplicar essas configurações. Para isso, só lembrando aqui, está na pasta infra Argo apps, né? Vamos começar aqui pelo players. A gente vai aplicar no Kubernetes. Só uma parte importante, né? Aqui está no meu repositório, né? Então, lembra de vocês fazerem um fork desse cara, né? Para que vocês... Eu tenho permissão desse repositório. Vocês não têm, né? Lembra de fazer um fork e mudar isso aqui, né? Para apontar para o seu repositório. Porque daí você consegue fazer as modificações e a gente consegue ver o Argo funcionando certinho, né? Então, vamos lá. Vamos criar o players, né?

**[01:30]** Basicamente, o que eu fiz? Eu copiei aqui o endereço. Eu vou fazer um apply dessa configuração, né? Com o ctl, apply-f. Vou passar aqui o players, né? Argo cd, né? Lembra? Aqui a minha configuração básica do Argo cd. Ela escuta custom resources dentro do namespace Argo cd. Mas a custom resource vai ser criada... Os objetos resultantes daquela custom resource vão ser criados no namespace batch, né? E aqui em cima, se vocês olharem, eu estou fazendo um ctl get pods nbatch, né? De cada meio segundo. E perceba que não tem nada no meu cluster. Não tem nada, né? Desculpa, no meu namespace batch. Porque eu ainda não criei, né?

**[02:16]** Então, lembra? O Argo vai tentar... Uma vez que eu criar a custom resource, ele vai tentar sincronizar. Vamos ver se é verdade isso que vai acontecer. Eu vou criar aqui. Eu criei e é verdade o que aconteceu. Perceba que ele pegou toda a minha configuração, o meu realm, e aplicou no cluster, né? Eu criei para o players aqui. Então, vamos dar uma olhada aqui. Olha que legal. Na interface gráfica já apareceu o players aqui com alguns detalhes interessantes aqui, né? Se a gente for olhar, eu sei que ele está health, eu sei que ele está sincronizado. O que ele está sincronizado? Significa que todo o meu realm que está lá no repositório git, né? Que está com aquela configuração desejada, ela está aplicada no cluster.

**[03:06]** Então, o que significa estar aplicada no cluster? O que significa o estado desejado estar aplicado no cluster? Significa que ele aplicou todos os manifestos do realm no meu cluster e que nesse momento ele está sincronizado. O que, na prática, diz que o meu ingress foi criado, as configurações de plugin foram criadas, o deployment foi criado, foram criadas as service account, o service e o config map. Se a gente olhar aqui, por exemplo, eu escolhi para ver o deployment, ele vai mostrar o que está verdinho aqui, né? E ele vai falar, ó, o seu manifesto desejado é esse. O que está no cluster é esse. O dif entre eles é nenhum. Porque ele está no estado desejado. Então, por aqui a gente consegue ver lá, né?

**[03:53]** Que eu quero que tenha uma réplica. No cluster, no live, ele tem uma réplica. Se a gente olhar aqui, tem uma réplica, né? Então, na prática, lembra? Eu instruí o argo ali, né? Através das configurações aqui do players falando, ó, pega tudo que está nesse repositório, no path deployment players e aplica no cluster. E ele aplicou. E ele aplicou e está sincronizado. Então, a gente criou agora o players. Agora, a gente vai criar as nossas outras apps aqui, né? A gente vai criar, por exemplo, o match, né? Eu estou mudando aqui, mas, na verdade, lembra que é só esses que criamos aqui, né? Deixa eu deixar aqui, né? Então, se a gente for ver, ó, criou o match, está sincronizado também.

**[04:39]** Vamos aqui criar o championships, né? Perceba que, imediatamente, ele já sensibiliza, né? O operator trabalha e já sensibiliza o namespace do bets ali, ó. Já, imediatamente, já começou a criar. E, por último, o bets. Bets. Então, se a gente olhar aqui, ó, até está progressing. Daqui a pouco, ele vai ficar verdinho. Health. Ele aplicou tudo, tudo deu certo. Então, as minhas quatro aplicações, elas estão instaladas através do Argo e todas devidamente sincronizadas. Vamos tentar, vamos, então, tudo está funcionando como eu gostaria, né? Vamos fazer um exemplo, né?

**[05:25]** E aumentar o rate limit aqui, né? Lembra, uma parte importante, né? A gente tem um pipeline para garantir essa configuração. Deixa eu voltar aqui na branch. Eu estava testando isso antes. Deixa eu fazer o checkout para a main. Beleza, ele voltou para a main. Eu vou criar aqui uma branch chamada de rl, por exemplo, rate limit. Rate limiting. Limiting. Update.

**[06:10]** Vou criar essa branch, né? E eu vou colocar para 10, né? Estava 1, eu vou colocar para 10. Vou fazer o commit aqui. Update rate limiting. Opa, ficou 2 aqui. Deixa eu fazer o commit e o push aqui, né? Aqui, o nosso trabalho no dia a dia como desenvolvedor, né? Fiz aqui o commit na minha branch. Agora eu vou fazer um request aqui, né? Beleza, eu vou colocar o period. Aqui, eu vou criar o request. Nesse momento, né? Ele... Ele deu problema nisso? Ah, tá. Deixa eu...

**[07:00]** Fazer isso aqui. Beleza. Coloquei para 10 lá. O meu objetivo é colocar para 10. Nesse momento, né? Ele vai começar a disparar o meu pipeline. A prática é bem simples, né? Eu fiz uma modificação do meu artefato e o pipeline vai garantir que eu não fiz nenhuma modificação que quebrasse o meu contrato de OpenAPI, né? Que meu contrato de OpenAPI saísse do padrão da empresa e ele também vai testar o contrato daqui a pouco, né? Então, o pipeline está rodando para ver se a gente vai ser apto a mergear essas configurações, né? Por enquanto, né?

**[07:45]** Deixa esse pipeline rodar. Vamos dar uma olhada no batch e vamos ver lá. Eu fiz uma modificação aqui, né? No rate limit, né? Então, ele estava 1 e eu coloquei para 10. Essa é a minha sugestão. A minha proposição, né? Minha proposição, na real, para o novo rate limit, né? Então, se a gente olhar, ele está 1 por minuto, né? Vamos olhar aqui, é mais fácil. Ele está 1 por minuto. Eu estou propondo para que isso seja 10. Mas por que está 1, Claudio? Você acabou de colocar para 10? Lembra, né? Que eu vim aqui no batch, né? E eu fiz a configuração. Então, se a gente olhar aqui na configuração do app do batch, ele está apontando para a Triggered Revision Head, que no caso meu é a main, né?

**[08:33]** Então, vamos dar uma olhada lá aqui como que está o rate limit na main, né? O rate limit está 1. Então, por isso que ainda não está 10, né? Ele está com o estado desejado. Por isso que nem tem diferença de manifesto, né? Ele está certo. Essa configuração ainda não chegou na branch main, né? A gente está rodando a nossa action aqui, né? Que daqui a pouco já deve terminar. Ela deve estar rodando. Agora terminou, na verdade, né? Então, significa que, cara, o que isso implica para a gente? Implica que, cara, a mudança que a gente fez, ela não quebrou. A minha especificação OpenAPI significa que a minha OpenAPI está em compaix com todas as regras e subsets da empresa, né?

**[09:24]** Significa também, né? Que o meu contrato, né? Aqui, o update rate limit, né? Que o meu contrato também não foi quebrado. Então, perceba que aqui eu garanti que nada na documentação, no meu arquivo OpenAPI está fora do padrão da minha empresa e que eu não vou impactar os meus clientes, né? E é essa a parte importante do fluxo da payoffs, né? Que as APIs estejam de acordo com o processo que você estabeleceu. Que, no nosso caso, foi validar e checar contrato, né? Então, a gente sabe que isso não vai atrapalhar o nosso cliente, né? E também sabe que a gente não criou nenhum desvio de documentação. Então, a gente está apto a fazer o merge desse pull request.

**[10:12]** Então, eu vou confirmar aqui o merge, deixa eu fazer o merge, e fazer o delete dessa branch aqui. Então, o Argo, veja que ele está aqui com o sync ok, né? Eu vou fazer um refresh, eu vou disparar aqui um refresh para o Argo ir lá no Git e ver se está ok. Ele vai, por alguns instantes, é uma coisa muito rápida, ele vai colocar aqui que está auto-sync, porque tem uma diferença. Tem um estado desejado, mudou o estado desejado do que está no cluster. E o Argo precisa sincronizar isso. E é isso que ele vai fazer. Veja aqui, você viu que ele ficou muito rapidamente aqui, ficou auto-sync e deu sincronizado. E na prática ele viu lá que tem uma diferença, que teve uma diferença e que ele aplicou essa diferença. E olha que legal, agora o meu desired manifest está como 10.

**[11:08]** O que isso significa? Significa que a atualização na main branch já aconteceu e o Argo aplicou, se a gente olhar aqui no template, agora vai estar em 10 potencialmente, está em 10, o Argo percebeu essa modificação e aplicou no cluster. Então, perceba, o meu fluxo validou a API, validou o documento OpenAPI, validou o contrato e fez a entrega dessa API com as configurações runtime dela, no nosso caso que foi de rate limit. Ela entrega automaticamente no cluster Kubernetes. Como que eu sei? Se eu clicar aqui no desired manifest, aqui eu estou com 10 e no live está com 10. Se a gente tirar os managed fields aqui, fica mais fácil.

**[11:58]** Está com 10. Então, ele aplicou. Só um detalhe importante, eu tive que clicar aqui no refresh para sincronizar isso. Por que? O Argo vai fazer isso automaticamente para a gente em 3 em 3 minutos. Para diminuir o tempo aqui, eu cliquei aqui para disparar automaticamente. Mas, em ambientes produtivos, você pode colocar um webhook do Argo, do GitHub para o Argo. Isso é bem legal, que daí você consegue ter esse fluxo em real time. E por que a gente não fez ele com o webhook? Porque, lembra, esse cluster está rodando no local. Então, a gente vai ter que fazer muitas configurações de rede para que o GitHub consiga chegar nesse meu endereço, o que iria complicar o curso.

**[12:48]** E esse não é o objetivo. Não é o objetivo a gente entender de rede e tudo mais. Aqui o objetivo é a gente ver o fluxo da payoffs. Que, no nosso caso, foi com sucesso. Porque a gente conseguiu rodar aqui desde a validação, a checagem do contrato e a entrega pelo Argo CD. Esse era o objetivo do nosso módulo. A gente garantia a uniformidade da nossa API através de validações de contrato e validações de documentação, no caso OpenMPI, e fazer a entrega dessa API dentro do cluster Kubernetes através do Argo CD com a ferramenta de CD. Perceba que, com isso, a gente tem uma estratégia bastante bem definida em termos de padronização e uniformização da API.

**[13:36]** Porque nada que chega no cluster não foi validado com o nosso pipeline de CI para garantir que a nossa API esteja em compliance com a nossa empresa. É isso que a gente tinha para falar sobre o módulo de payoffs. A gente viu GitHub Actions para fazer CI, o Argo para fazer CD e tudo isso funcionando no nosso cluster Kubernetes. É isso. No próximo módulo, a gente vai fazer uma introdução sobre como fazer testes de carga usando este cluster e o Cong, e a gente vai rodar algumas cargas para validar o comportamento do nosso pool.

**[14:22]** É isso, pessoal. Até lá.

---

← [Instalando_argo](../m04-apiops/f308-m04-a06-instalando-argo.md) · [K6 testkube](../m05-iniciando-com-testes-de-carga/f308-m05-a01-k6-testkube.md) →
