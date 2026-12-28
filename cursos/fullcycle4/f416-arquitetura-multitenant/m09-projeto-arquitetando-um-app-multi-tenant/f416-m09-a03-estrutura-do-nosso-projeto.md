---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Projeto: Arquitetando um app multi-tenant"
aula: 3
titulo: "Estrutura do nosso projeto"
duracao: "02:40"
status: transcrita
conteudo_id: 17611
video_id: "c59c2062-fb10-4a82-92e2-c88d0b5ed4a0"
temas: []
---

# Estrutura do nosso projeto

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Projeto: Arquitetando um app multi-tenant](f416-m09-projeto-arquitetando-um-app-multi-tenant.md)

← [Repositório no Github e ferramentas](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a02-repositorio-no-github-e-ferramentas.md) · [Documentação do projeto](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a04-documentacao-do-projeto.md) →

## Transcrição

**[00:00]** Olá, pessoal. Nesta aula, vamos falar do projeto em si. Eu já baixei o Heap aqui na minha máquina, e eu vou comentar com você como é que ele está estruturado, tá bom? Então, nós temos três pastas aqui, onde elas dividem ali. A primeira coisa aqui é o ambiente de desenvolvimento. Então, todo o ambiente que nós vamos subir, através desse Docker Compose aqui, banco de dados, key clock, nós vamos ver key clock lá para gerenciar nossa autenticação. Vamos subir o local stack para simular, é o simulador da cloud da AWS, nós vamos subir ali no top, com a fila. Vamos ter o Nginx, que vai ser nosso API Gateway também. Vamos ter o OpenTelemetry Collector, que vai coletar as métricas ali, nós vamos ver os resultados lá dos traces no Jaeger. E vamos ter também métricas indo para o Prometheus, tá bom?

**[00:52]** Nós também temos a pasta aqui de documentação do projeto. Nós vamos ter um vídeo só para falar desses desenhos aqui. É muito legal. Lembra do nosso curso que nós falamos da importância da documentação? Vamos falar com detalhes neste módulo. E aqui, nesta pastinha Task Flow Service, é o nosso serviço em si. É o nosso back-end, tá bom? Vamos falar aqui de detalhes, o que é cada arquivo desse. Aqui nós temos o Docker Compose, que eu vou dar mais detalhes em outra aula, onde a gente vai falar aqui quais são os serviços que estão subindo aqui, tem bastante coisa, tá? O Dockerfile padrão ali, que vai subir bem tranquilo. E aqui também tem um detalhe bacana, que é o quê? Ah, como é que eu vou subir ali no meu Insomnia as requisições, né? Não, eu já deixei pronto para vocês aqui, então vocês vão importar dentro do seu Insomnia, tá? Quando você instalar na máquina de vocês e entrar e fazer a continha de vocês bonitinho, você vai basicamente importar esses dois em Emmon dentro do teu projeto lá e vai estar tudo bonitinho para vocês lá, a parte de pegar um token, todas as chamadas de nosso back-end. Bom, e o Makefile aqui, que vai te ajudar a dar os comandos lá para você subir o container, buildar imagens, fazer o teste no Nginx. Então, tem bastante coisa aqui legal que já deixamos fácil para você trabalhar, tá bom? E o Readmezinho aqui do projeto, que basicamente explica aqui algumas detalhezinhas de como é que funciona o Cleanse, quais são os usuários de teste que já estão lá dentro do Key Clock. É bem legal. Deixamos o material bem prontinho para vocês ali e como utilizar. Beleza, pessoal? Então, nesta aula, falamos basicamente como está estruturado o REPO. Na próxima aula, vamos falar da documentação em si. Então, nós vamos entender realmente o que é o nosso projeto. Beleza? Obrigado e te vejo lá.

---

← [Repositório no Github e ferramentas](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a02-repositorio-no-github-e-ferramentas.md) · [Documentação do projeto](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a04-documentacao-do-projeto.md) →
