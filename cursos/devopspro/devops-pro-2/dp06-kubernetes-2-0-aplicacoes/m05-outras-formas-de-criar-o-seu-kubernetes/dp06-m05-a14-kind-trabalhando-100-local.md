---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 14
titulo: "KIND - Trabalhando 100% Local"
duracao: "06:51"
status: transcrita
conteudo_id: 673
video_id: "dd40e06d-66c0-4396-9e10-b1e6cdb856b0"
temas: []
---

# KIND - Trabalhando 100% Local

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [KIND - Configuração avançada](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a13-kind-configuracao-avancada.md) · [Kubernetes na Digital Ocean](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a15-kubernetes-na-digital-ocean.md) →

## Conteúdo

```text
    Link do KIND:
    https://kind.sigs.k8s.io/
    Link com as releases:
    https://github.com/kubernetes-sigs/kind/releases
```

## Transcrição

**[00:00]** Agora, o último recurso aqui do Kind, que vai te ajudar muito, principalmente quando você estiver desenvolvendo ali aplicações e quiser debugar alguma coisa, trabalhar 100% local aqui com o Kind, trabalhando com o Kubernetes. Quando a gente trabalha com containers, normalmente o que a gente tem que fazer? Desenvolver a aplicação, criar uma imagem, criar a imagem ali com a nossa aplicação, enviar isso para o registry para poder rodar dentro do Kubernetes. E aí o Kubernetes vai lá, pega do registry e roda a aplicação. Esse é o fluxo normal da gente trabalhar. Mas eu consigo, com o KIND, pegar uma imagem que tá local aqui na minha máquina e rodar direto dentro do meu ambiente fazendo com que ele pegue a imagem da minha máquina e pega a imagem da minha máquina e coloca dentro dos nós e aí consegue trabalhar tranquilamente vamos fazer isso aqui vou botar isso aqui na prática para isso eu tenho aqui o meu projeto conversão temperatura então vou entrar aqui conversão temperatura vou abrir aqui o meu vs code certo e aqui ó eu já tenho a minha aplicação com o dockerfile e a gente vai fazer aqui o seguinte eu vou criar aqui a imagem da minha aplicação eu vou fazer aqui com o comando doque build a tem que entrar aqui na cd src certo doc build menos termo e eu vou botar fabrício veronês barra

**[01:41]** conversão temperatura e aí pra não ficar igual que normalmente tenho lá no meu repositório vou botar aqui no final o kind v1 dessa forma aqui e aí eu posso construir aqui a imagem e ver aqui o que vai acontecer eu vou ver aqui vou executar certo e aí vai fazer todo o processo de criação eu não vou subir essa imagem e eu já quero te mostrar aqui que essa imagem ela não existe deixa eu ver aqui em rubi ponto doc pegar aqui a minha tela autenticada seja pegar, beleza E eu vou procurar aqui, conversão temperatura Tá aqui, ó, conversão temperatura Eu não tenho nenhum aqui conversão temperatura com o nome conversão temperatura kind, certo?

**[02:34]** Então eu vou rodar ele, deixa ele tá aqui rodando E isso é legal que funciona com qualquer cluster Kubernetes criado com kind Seja com vários nós seja aquele simples todos eles vão funcionar inclusive eu já vou até ver se eu matei aqui ou não meu meu cluster deixa eu ver aqui ó tá rodando então vou utilizar esse cluster aqui mesmo e eu vou fazer o seguinte, eu vou pegar aqui a nossa aplicação, deixa eu abrir aqui, abrir o VS Code, eu já tenho inclusive aqui o arquivo YAML, eu vou pegar o arquivo YAML que a gente estava utilizando aqui na aula. arquivo aqui ó o depoi.iamo certo e aqui no caso eu vou botar o nome da imagem realmente que eu acabei de criar deixa eu primeiro pegar aqui né docker imgls tá aqui ó o conversão temperatura kind e aí eu vou trocar ele aqui vou manter o só o v1 beleza e vamos aplicar aqui esse cara kubectl apply menos f deploy dessa forma, ok don't clear, kubectl get pods, olha lá ele começa a dar erro na imagem, o erro de image pool, por que?

**[04:01]** porque essa imagem não existe, ele não está conseguindo pegar, mas deixa eu executar aqui kubectl delete erro de e mais de pulo porque porque essa imagem não existe aí não tá conseguindo pegar mas né deixa eu executar aqui cubicetl delete menos f deploy para teletar esse depois aqui eu vou agora fazer o seguinte eu vou executar o comando kind kind load docker image certo e aí eu vou pegar essa imagem o nome da imagem aqui que eu criei certo vou colocar aqui e vou executar deixa eu ver aqui kind load docker image ah putz faltou de... Ah! Putz! Faltou aqui. É claro. Eu quero carregar no meu cluster.

**[04:50]** Que vai ser o meu cluster. Executo. Agora sim. Ele vai pegar ali e vai carregar essa imagem em todos os nós que fazem parte do meu cluster Kubernetes criado com o Kind que tem esse nome meu cluster ele vai fazer e vai carregar ali ou melhor vai enviar né para todos esses nós e aí quando eu executar de novo a criação ali do meu deploy com essa imagem ele vai funcionar porque já vai ter lá no ambiente e eu vou conseguir trabalhar tranquilamente. Certo? Deixei ele terminar aqui. Aqui, ele terminou o processo de enviar. Demora um pouquinho, dependendo da quantidade de nós que você tem. E agora, se eu vir aqui, kubectl apply-f deploy.yaml.

**[05:40]** Beleza. Vamos ver aqui o resultado. Olha lá. Olha a diferença. Por quê? Porque eu carreguei as imagens lá direto no cluster inclusive posso ver aqui ele vai e funciona de boa inclusive estava com código lá com a versão 3 alterei ali mas está de boa então esse recurso vai fazer com que você consiga trabalhar 100% offline, porque você vai conseguir rodar ali a construção não precisa enviar pro Docker REST, é claro, se você não tiver a imagem em base ali, você vai precisar da imagem, mas você não precisa ter ali o overhead de enviar pra um REST pra depois rodar aqui localmente, você consegue trabalhar com o fluxo de construção da imagem, execução no seu cluster local, tudo aqui sem precisar de algo remoto, certo?

**[06:31]** Bom, tem outros recursos que o Kind oferece, mas eu vou mostrar eles conforme a gente vai evoluindo aqui no nosso curso, certo? Porque não é o momento ainda de falar, certo? Mas com esse conhecimento, você já consegue trabalhar com o Kind aqui nas nossas aulas.

---

← [KIND - Configuração avançada](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a13-kind-configuracao-avancada.md) · [Kubernetes na Digital Ocean](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a15-kubernetes-na-digital-ocean.md) →
