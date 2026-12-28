---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Continuos Integration"
aula: 2
titulo: "Sobre o Github Actions"
duracao: "03:40"
status: transcrita
conteudo_id: 16848
video_id: "e7f27a11-21c1-4123-a94b-2d5dcda1e251"
temas: []
---

# Sobre o Github Actions

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Continuos Integration](f405-m09-continuos-integration.md)

← [Introdução a integração contínua](../m09-continuos-integration/f405-m09-a01-introducao-a-integracao-continua.md) · [Entendendo o CI a ser montado](../m09-continuos-integration/f405-m09-a03-entendendo-o-ci-a-ser-montado.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre a ferramenta que será utilizada para a montagem do CI, que é o GitHub Actions. GitHub Actions faz parte do ecossistema do GitHub e é uma ferramenta para ajudar na montagem de CI e CD, ou seja, Continuous Integration, Continuous Deployment. Ela é a ferramenta mais popular no mundo para esse propósito. uma vez que você faz toda essa montagem através de arquivos YAML diretamente no seu próprio repositório. Na verdade, é muito fácil de trabalhar com esse sistema. É o mais utilizado no mundo também. Mas eu não quero que essa integração contínua seja algo voltado para o GitHub Actions. Essa ferramenta é apenas um pretexto. Estou utilizando por conta da sua facilidade de uso. A ideia é que você entenda os pilares para gerar essa imagem em Docker, podendo implementar com Jenkins, SQL CI, qualquer ferramenta que você queira. E também usar o GitHub Action vai facilitar o seu entendimento de toda essa esteira que vai ser criada, mas sinta-se à vontade de solidificar os fundamentos aqui passados, implementando em outra ferramenta do seu desejo. Neste endereço, temos acesso a toda a documentação do GitHub Action. Aqui podemos ver Exemplos como criar fluxos de trabalho. Acesse essa documentação se for do seu interesse. Mas também temos acesso ao tão famoso Marketplace das Actions. A Action vai ser um software que vai rodar no ambiente que você configurou para habilitar alguma coisa.

**[01:59]** Digitando docker, temos várias actions de docker para habilitar um docker para fazer build e push de imagens, para fazer o login no docker hub ou em algum registry, para habilitar o buildx, para extrair metadados do build que está sendo feito. Na verdade, utilizaremos todas essas actions, mas tem Várias outras. A Action vai instalar alguma coisa no seu ambiente. Pode instalar Node.js, o NPM, o Golang, o Java. Instalar alguma ferramenta que você precisa usar nessa esteira que está sendo criada. Por isso que o GitHub Action se tornou tão popular. Na verdade, pelo GitHub ser a principal ferramenta para hospedar repositórios Git, mas porque todas essas actions são abertas e também, normalmente, elas permitem contribuição da comunidade. Então, todo mundo vai criar alguma action para poder ajudar em alguma coisa. Temos actions de tudo quanto é tipo, de backup, chat, qualidade de código, code review, games, aprendizado, IDEs para fazer deployment, continuous integration, enfim.

**[03:16]** é uma infinidade enorme, só que são mais de 50 Actions disponíveis. Com certeza, você vai encontrar algo que você necessita. E se mesmo assim não encontrar, facilmente, com a própria estrutura do GitHub, é possível criar a sua Action, ou privada, ou podendo ser disponibilizada para a comunidade também.

---

← [Introdução a integração contínua](../m09-continuos-integration/f405-m09-a01-introducao-a-integracao-continua.md) · [Entendendo o CI a ser montado](../m09-continuos-integration/f405-m09-a03-entendendo-o-ci-a-ser-montado.md) →
