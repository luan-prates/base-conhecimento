---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "Conceitos Básicos"
aula: 5
titulo: "Ferramentas adicionais"
duracao: "07:00"
status: transcrita
conteudo_id: 8571
video_id: "e223a0c4-20e8-4c4a-9c1d-a720afd74e47"
temas: []
---

# Ferramentas adicionais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [Conceitos Básicos](f308-m01-conceitos-basicos.md)

← [Instalando kong](../m01-conceitos-basicos/f308-m01-a04-instalando-kong.md) · [Modificações no repositório](../m01-conceitos-basicos/f308-m01-a06-modificacoes-no-repositorio.md) →

## Transcrição

**[00:00]** Bom, pessoal, com o Conv instalado, está tudo funcionando, agora é o momento de a gente fazer a instalação de algumas ferramentas adicionais ali para funcionar o Conv. Então, por exemplo, eu preciso... a gente vai utilizar uma, por exemplo, implementação para coleta de métricas, então a gente vai usar o Prometheus para fazer essa coleta e a gente precisa instalar o Prometheus agora. Então, como que a gente faz o primeiro passo? O primeiro passo, a gente vai dentro aqui da pasta MISC, infra, Conv, MISC, tem a pastinha Prometheus e tem o SH. O que o SH faz? Esse SH, na real, ele vem aqui, faz a criação do space monitoramento e faz a aplicação de um realm para a instalação do Prometheus.

**[00:53]** Simples assim, como que a gente aplica esse cara? A gente vai lá, deixa eu conectar aqui, deixa eu apontar o cursor na pasta, então eu vou lá, CD, ponho o cursor aqui e agora eu posso fazer a instalação do Prometheus SH. Simples assim, eu vou criar aqui esse cara, está criando o namespace, agora ele vai fazer a configuração do realm, então ele está aplicando agora o realm, então alguns segundinhos aí porque, em geral, ele está provisionando o serviço, ele está provisionando os pods, o Prometheus é um pouquinho mais complicado, então se eu vim aqui buscar, ficar fazendo um watch, tudo funcionando, foi bem rápido, na real.

**[01:41]** Ele subiu o Prometheus NodeExport, o StateMatch, o Grafana, o Prometheus e o AlertManager, então perceba a minha stack de coleta de métricas, ok, está pronto, eu já poderia usar. Então, no segundo momento, a gente vai instalar o QCloak, o que é o QCloak? O QCloak é uma implementação certificada de OpenID Connect, e OpenID Connect é bem importante porque é a especificação que fala ali como você lidar com tokens, credenciais, aplicações, usuários, é a maneira com que você consegue fazer a configuração da sua stack de controle de usuários e aplicações. Então, beleza, o Pong tem esse controle, mas em geral não é recomendado que você faça o controle entre tokens no API Gateway, é legal que você delegue para alguma implementação especifica que lide tokens, que controle o ciclo de vida do usuário, que controla o ciclo de vida da aplicação, especifica para esse fim, então o QCloak, para isso tem um padrão OpenID Connect, então o QCloak é um OpenID Connect Provider e a gente vai utilizar ele, por ser OpenSource e tudo mais.

**[02:59]** Na prática, o que eu estou fazendo aqui, a gente vai instalar ele agora, o que eu estou fazendo aqui? Eu estou fazendo um create do namespace e da mesma maneira eu estou usando o realme da BitName, uma receita lá, esse daqui não é da comunidade do QCloak, é da BitName e eu estou passando aqui as variáveis, eu quero que o usuário seja QCloak e o password seja QCloak. Não faça isso em ambiente produtivo, é só para a gente testar aqui, não use a senha aberta assim, é só para a gente fazer os testes. Da mesma maneira, tem o SH que facilita a minha interação com o SK, então eu vou conectar aqui, vou apontar o cursor na pasta e vou fazer a instalação do QCloak, vou dar o SH.

**[03:46]** Então ele criou o namespace, tudo certinho, vamos dar uma olhada nesses pods para ver se tudo está funcionando, menos N e AM. Os pods estão running, mas não estão ready, porque eu acredito que isso vai ficar ready na real, na hora que o Postgres fica pronto, porque o QCloak vai rodar algumas migrations lá. O Postgres está pronto, então eu acredito, o Postgres é o banco de dados que o QCloak vai utilizar, eu acredito que daqui a pouco o container do QCloak vai ficar ready, porque agora que o Postgres está ready, o QCloak consegue executar as migrations dele lá, toda a configuração de tabelas. Acredito, mais um segundinho, pronto, tudo certo, então o nosso QCloak está instalado, temos aqui o QCloak pronto para usar, daqui a pouco a gente vai mexer com ele para configurar os nossos usuários e tudo, mas por enquanto deixa ele quietinho aí.

**[04:44]** O que a gente precisa agora também é configurar os nossos backends. De novo, um API Gateway só faz sentido quando você tem múltiplos backends, ou backends, então a gente vai usar a mesma stack do módulo anterior, de backends, e aqui tem todos os manifestos, na pastinha misc, apps, tem todos os manifestos para fazer a criação dessa stack. Como que eu posso aplicar isso de uma maneira mais fácil? Eu venho aqui, aqui não tem Helm, eu optei por deixar o manifesto para ficar um pouco mais fácil, para ficar um pouco mais intuitivo. Então tem aqui o apps, então essa pastinha apps, eu vou aplicar isso e ele vai aplicar tudo isso de uma vez.

**[05:30]** Então eu dou um ctrl, apply, "-f", eu vou apontar para aquela pasta e eu uso "--recursive", o que essa "--recursive faz, quando a gente utiliza o ctrl apply, ele vai procurar arquivos de configuração do Kubernetes dentro daquelas pastas. Então, só antes, eu preciso criar o namespace, que eu não criei o namespace aqui, bat, beleza, agora tudo certo, agora eu posso sim fazer o apply, usando o "--recursive", e se eu fizer isso, ele criou ali todos os meus objetos que eu precisava do Kubernetes, então se eu fazer aqui, pods, "-nbat", só o championship aqui não está running, está running, então todo mundo está pronto, então teoricamente aqui eu tenho toda a minha stack pronta, o que eu preciso ali para trabalhar com o code, eu tenho minhas métricas, que eu vou poder coletar, eu tenho o Prometheus ali, para fazer a scrap das métricas, eu tenho o Qcloak para fazer a autenticação, e eu tenho minhas apps para deixar tudo pronto ali, para fazer, para que a gente consiga fazer o roteamento. Então, na próxima aula a gente vai começar a mexer, tudo está pronto agora, tudo está certinho, eu posso fazer minhas configurações usando os índices e objetos do com, então na próxima aula a gente vai ver como fazer isso e como subir essas configurações, até lá pessoal.

---

← [Instalando kong](../m01-conceitos-basicos/f308-m01-a04-instalando-kong.md) · [Modificações no repositório](../m01-conceitos-basicos/f308-m01-a06-modificacoes-no-repositorio.md) →
