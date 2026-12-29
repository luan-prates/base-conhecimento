---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Repositórios Privados"
aula: 4
titulo: "Criação do Deployment com Autenticação"
duracao: "05:19"
status: transcrita
conteudo_id: 725
video_id: "93e9ba61-f753-4ae3-bea3-d8be1b6cd04a"
temas: []
---

# Criação do Deployment com Autenticação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Repositórios Privados](dp06-m09-repositorios-privados.md)

← [Criação das credenciais](../m09-repositorios-privados/dp06-m09-a03-criacao-das-credenciais.md) · [Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a01-introducao.md) →

## Conteúdo

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: fabricioveronez/web-color-priv:green
        ports:
        - name: http
          containerPort: 80
          protocol: TCP
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 80
    nodePort: 30000
  type: NodePort
```

## Transcrição

**[00:00]** Show de bola, então agora a gente tem aqui o Secret criado e vamos fazer agora a configuração do nosso deploy. Eu tenho aqui já o nosso manifesto inicial criado, certo? Eu tenho aqui um arquivo de deploy, certo? Pegando aqui a imagem, ó, Fabrício Veronese, WebColor Blue, certo? E aqui no caso eu vou até fazer o seguinte como eu tô trabalhando aqui com o K3D eu já vou criar aqui um serviço mas esse manifesto aqui inicial ele vai estar aí embaixo junto na plataforma então você não precisa se preocupar aqui em fazer isso aqui né claro eu vou estar fazendo aqui o setup para o K3D com setup que eu tô utilizando utilizando a porta 30 mil mas você vai fazer ali os ajustes para rodar no seu ambiente certo então eu vou colocar aqui porta no caso a 80 o target porte vai ser 80 vou criar aqui o node porte 30 mil certo e vou colocar aqui o type como 30 mil certo agora a que parte 30 mil viajei no de porte por viajei então agora deixa eu ver aqui Não, tá certo Se eu executar aqui, ó, kubectl Apply Menos f Deploy, ele vai rodar Tranquilamente, por quê?

**[01:33]** Porque essa imagem, ela tá Pública, se eu olhar aqui Ele vai rodar porque a minha imagem Tá pública, beleza Ele vai funcionar numa boa Se eu colocar aqui, ó ó local host 30 mil tá lá funcionando de boa porque novamente tá público agora que que vai acontecer se eu pegar aqui ó cubctl delete deixa eu deletar aqui para a gente fazer do zero que que vai acontecer se eu colocar aqui o nosso repositório privado vamos ver o que que vai rolar eu já tenho Secret já especificado aqui criado no meu kubernetes eu pegar aqui ó Secret tá aqui ó o docker alf tá aqui se eu aplicar agora, será que vai funcionar? Será que funciona assim magicamente?

**[02:26]** Vamos ver. Executar aqui, kubectl, get pod. Ah lá, claro que não. Eu preciso fazer mais do que simplesmente colocar o secret. Se eu vir aqui, kubectl, describe pod, ele vai ver lá que teve problema de autenticação ele precisa de autenticação não vai funcionar então pra fazer isso que eu vou ter que fazer eu tenho que definir aqui no meu manifesto do depoite que eu vou utilizar aquele secret docker alpha para fazer a autenticação isso é muito simples é simples mesmo depois. Depois que você cria lá o secret, faz a criação da credencial, é tranquilo. Você vai vir aqui, certo? Junto na definição do container aqui no seu pod, você vai colocar aqui o image pool secret. E aí você coloca aqui simplesmente o nome do secret. Então, é tranquilo, né? Vem aqui, docker hub, tra alf foi docker hub que eu coloquei deixa eu confirmar aqui já nem lembro mais qual foi o nome deixa eu ver aqui pegar aqui um get secret ah não docker alf aqui ó docker alf beleza e aí agora se eu atualizar ele vai funcionar porque porque eu adicionei aqui é a credencial cubctl get pod tá lá já tá até rodando então é simples assim pra você trabalhar com seus repositórios privados com seu docker restohast privado se eu botar aqui green ele

**[04:08]** vai funcionar também vem aqui tá beleza show ctr get pod já tá criando aqui né ele tá no processo de criação e tá baixando a imagem mas mas agora já está funcionando. Então, é tão simples quanto isso, trabalhar com o seu repositório privado. Você vai criar o secret, lógico, do tipo correto, vai ser o docker-register, e vai determinar, vai especificar o image-pull-secret aqui no seu deploy. É é óbvio tem que estar aqui na especificação do pod porque é no pod que eu vou especificar isso e colocando aqui o nome do secret tem outra forma de fazer isso também vinculando no service account mas a gente ainda não falou sobre service account ele vai funcionar de uma forma mais genérica mas a gente vai ver isso mais na frente quando a gente for falar sobre segurança mas por enquanto você pode fazer dessa forma aqui mas você vai aprender também outras opções mais para frente

---

← [Criação das credenciais](../m09-repositorios-privados/dp06-m09-a03-criacao-das-credenciais.md) · [Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a01-introducao.md) →
