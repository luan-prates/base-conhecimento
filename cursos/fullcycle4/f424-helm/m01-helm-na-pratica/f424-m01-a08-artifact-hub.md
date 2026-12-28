---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Helm"
modulo: "Helm na Prática"
aula: 8
titulo: "Artifact Hub"
duracao: "10:44"
status: transcrita
conteudo_id: 19091
video_id: "7dd87681-9f80-45d1-b764-549abb11ac25"
temas: []
---

# Artifact Hub

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Helm](../f424-helm.md) › [Helm na Prática](f424-m01-helm-na-pratica.md)

← [Arquitetura](../m01-helm-na-pratica/f424-m01-a07-arquitetura.md) · [Helmcli Comandos](../m01-helm-na-pratica/f424-m01-a09-helmcli-comandos.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bem? Seja bem-vindo. Hoje a gente vai estar introduzindo o módulo 2 do nosso curso sobre Helm Charts. E hoje eu vou estar apresentando aqui um pouquinho sobre o Artifact Hub. Ele é uma peça central, onde a gente consegue estar buscando novos charts e verificando ali quais são os componentes que a gente pode utilizar de forma pública, auditada, e a gente tem desenvolvedores ali confiáveis. Então, como você pode observar aqui na minha tela, a gente está na página inicial do Artifact Hub. Então, o que a gente vai fazer? Vamos primeiro fazer uma busca aqui e entender o que ele retorna para a gente. Nesse caso, eu vou usar aqui a imagem do Nginx.

**[00:47]** E perceba, na verdade, vamos até voltar aqui antes. Quando a gente digitar aqui Nginx, já percebe que ele já vai retornar diversos... resultados, ele trouxe aqui 5 principalmente, mas num total de 336. E o que é interessante notar são as orgs. As orgs são praticamente as empresas responsáveis e aqui os repositórios delas. Então aqui a Cloud Parts, eles têm aqui o repositório do Cloud Parts Nginx, tem o Joaquinito 2051. Tem o quadro da Bitnami que a gente estava utilizando aqui na nossa aula anterior. Então aqui é uma forma rápida e fácil de você estar procurando.

**[01:33]** Então, se a gente olhar aqui o WordPress, percebe que ele também já traz algumas das principais. Então tem a da Bitnami, tem a da Groundhog, Slybiz e assim por diante. Tem que ir avançando aqui, eu vou voltar para o Nginx e vou dar um Enter. Eu percebo que agora a gente consegue ter uma visão mais ampla. Um ponto interessante é que o Artifact Hub não se limita só a Helm Charts. Ele tem outros componentes, os kinds aqui que eles chamam. A gente pode filtrar por contêineres de imagem. Então, tem aqui o SUSE Linux, tem a versão Tumbleweed, tem o Kubernetes Ingress, tem o Nginx Gate Fabric.

**[02:19]** Se eu quiser aqui o KubeARM, Eu tenho aqui também. Se eu quiser o Crew, que é um plugin do Kubectl, a gente tem aqui. Mas, no caso, a gente quer focar no Helm Charts. Então, a gente pode vir aqui no nosso menu da esquerda e filtrar por Helm Charts. E não só por ele. A gente consegue também por publicadores verificados, com essa marcação aqui do CNCF. As oficiais, então, se a gente colocar aqui oficial, é porque é da própria Nginx essa daqui, não é da Bitnami, por exemplo, a Bitnami, no caso, é um publicador verificado, então é por isso que eles conseguem ter uma imagem deles, então não é oficial, oficial seria aqui da Nginx e a gente consegue também ver aqui que, no caso, dessa, é tanto a oficial quanto a verificada, então, se a gente for colocar só Publisher Verify, aqui no caso da Bitnami.

**[03:28]** Então, a gente consegue ver aqui que ele não é marcado como oficial. Porque ele não é o responsável pelo pacote, mas ele é um publicador oficial. Então ele faz uma série de customizações, otimizações, e ele ganha esse selo aqui de publicador verificado. E assim a gente consegue estar fazendo diversos filtros. Você consegue pegar aqui a categoria, o tipo de licença, Mas o mais interessante é quando a gente abre aqui, né? Então, a gente tem uma espécie de README, né? Um README guide aqui. E, basicamente, a gente consegue ter aqui um passo a passo de instalação, né? Então, se a gente tiver aqui o próprio home install, porque as imagens do Bitnami, elas são seguras, né? Então, eles vão dar o disclaimer, né? Então, eles fazem a triagem aqui de vulnerabilidade. Pouco em compliance.

**[04:25]** E assim por diante. Então aqui eles conseguem ter uma visão aqui do scan que eles fazem. Então toda essa colorização que eles têm de segurança de estar aplicando. Então eles falam também aqui os pontos antes de você começar. Quais as versões que você tem que ter. Então você tem que ter no mínimo aqui. O Kubernetes na versão 1.23. O Realme tem que estar na 3.8. Como você faz a instalação do chart. Primeiro você tem que criar aqui um secret, né? Para você registrar as suas credenciais. Então aqui a gente vai estar registrando. E aí na sequência você consegue fazer aqui o install do repositório, colocando aqui alguns parâmetros, né?

**[05:12]** Então ele vai pegar o secret aqui da imagem através desse secret que a gente criou anteriormente. Alguns detalhes, por exemplo, o Prometheus, a parte de métricas, quais são os requerimentos, a integração com o Prometheus Operator, a parte usando o TLS, como você vai habilitar, qual é o nome do certificado, as diferenças entre Ray e Mutable, usando as diferentes versões do Nginx. Então eu até falo, para modificar a versão da aplicação usada no Chart, especifica a versão da imagem usando o ImageTag, com um parâmetro, ou um repositório diferente usando o Image.Repository.

**[05:58]** Então é outra forma de você conseguir estar utilizando a versão diferente dentro do seu Chart. Pode fazer backup, como você vai fazer o deploy customizado de uma aplicação web, promover aqui uma custom server block. É adicionar configurações de contexto, configurações inline. Então, aqui você consegue ter todo o passo a passo de como você pode construir e personalizar o seu serviço. Então, eu tenho aqui os parâmetros globais, os parâmetros em colim, os do engine next, os de deployment, e assim por diante. Vamos ver se aqui no final tem mais alguma coisa interessante. Aqui você pode especificar os meus painéis por chave e valor, conforme a gente usou lá da quantidade de réplicas que a gente queria.

**[06:54]** Aqui no caso ele está fazendo aqui o pool de policy, não é sempre. Aqui você também pode estar especificando um valor, É uma coisa que a gente vai estar vendo mais pra frente, Como a gente especifica o valor na hora de fazer a instalação. E aqui é mais ou menos uma... Não tinha nenhum log das últimas alterações. E é isso, nessa parte. Aqui a gente consegue ter algumas outras informações interessantes. Então, Por exemplo, a gente tem a versão do chart, Quando as últimas foram lançadas. Então, a gente tem a de 7 de abril, 24 de março, 23 de março. As atividades do último ano que ocorreram.

**[07:44]** Não tem nenhuma vulnerabilidade aqui encontrada. O último scan foi ontem. Qual que é a homepage do serviço. Então, se a gente clicar aqui, Ele vai direcionar a gente para o site da Bitnami. Se eu quiser olhar o código fonte desse chart, Eu consigo estar olhando. Então, A gente consegue aqui entender como foi feita a construção. É algo que a gente vai entender mais pra frente. O mesmo regime que a gente viu lá no... NopCommerce Hub, ele está presente ali. As versões dos containers, então, até mesmo se a gente clicar aqui, A gente consegue ver qual é a versão do container, que, No caso, ele está utilizando a última do Nginx.

**[08:31]** Aqui também estão as dependências, que São as formas que eles acabam utilizando. Deixa eu ver o que mais aqui que seria interessante. Os pacotes relacionados, Mas são próximos do que a gente está vendo no próprio Realm. Mas aqui em cima também, quando a gente fala de Default Values, A gente consegue estar visualizando e comparando com outras versões, Baixando esse arquivo e fazendo algumas modificações. Então, é outra opção também que a gente pode estar visualizando Como um chart é construído e ter ele como um parâmetro. Aqui a parte de template, como ele E ele é construído, e não aqui perceba que ele Tem um conteúdo cruz com Helm, o depoente não Tem todo o tempo que eu tive com que ele foi montado, né? O que é que é, tem aqui a parte Da simples, como que ele tá sendo montado, então, tem Todos os manifestos aqui do Terraform, como eles não Estão lá, e aí para fazer o install, né, como eu Comentei, né, a gente precisa adicionar o repositório e Fazer o install, né, do Helm, vamos especificar a versão, né, no caso aqui, Foi especificada a 22.6.11, Mas a gente poderia pegar a última sem especificar a versão.

**[09:51]** E também a gente pode fazer só o download do pacote sem fazer a instalação. Nesse caso aqui, a gente conseguiu baixar através do comando, o Helm repo. Bom, para essa aula é isso. Espero que você tenha gostado e que tenha aprendido A navegar mais sobre o Helm Hub. Aprenda a ser você com o desafio. Pegue a última aula do modo que a gente aprendeu, Fazer os comandos, instalar um repositório, instalar um pacote, navegar pelo Helm e Fazer a instalação de novos componentes, como ter um MySQL, ter um PostgreSQL. Então procure fazer esse exercício para que reforce os comandos que você aprendeu durante a aula. Certo? Bom, por hoje é isso, te espero na próxima aula.

---

← [Arquitetura](../m01-helm-na-pratica/f424-m01-a07-arquitetura.md) · [Helmcli Comandos](../m01-helm-na-pratica/f424-m01-a09-helmcli-comandos.md) →
