---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Integração contínua"
modulo: "Sonarqube"
aula: 1
titulo: "Iniciando com Sonarqube"
duracao: "05:05"
status: transcrita
conteudo_id: 6791
video_id: "dfb0e786-44fa-4239-b5ae-93b53953e425"
temas: []
---

# Iniciando com Sonarqube

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Integração contínua](../f304-integracao-continua.md) › [Sonarqube](f304-m05-sonarqube.md)

← [Dando push na imagem automaticamente](../m04-ci-com-docker/f304-m04-a04-dando-push-na-imagem-automaticamente.md) · [Conceitos principais](../m05-sonarqube/f304-m05-a02-conceitos-principais.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente chegou numa parte bem interessante aqui do nosso curso, porque nós vamos falar de uma ferramenta que eu curto muito e essa ferramenta ela pode ser adicionada no nosso processo de integração contínua para garantir a qualidade do nosso código. É isso mesmo, existe uma ferramenta chamada Sonar Cube e essa ferramenta o que ela faz? Ela faz análise de todas as linhas do seu código, ela consegue verificar bugs de segurança, ela consegue verificar bugs normais, ela consegue verificar débitos técnicos, ela consegue ver o quanto de cobertura o seu código tem em relação à parte de testes e baseado numa série de parâmetros que você pode configurar o que acontece, você vai falar se isso passou ou não passou num teste de qualidade, vamos dizer assim. Esse aqui é o site do Sonar Cube, é uma ferramenta open source, mas ela tem versões pagas, a gente tem uma versão community e uma versão ali enterprise, developer, etc, que você pode pagar. Uma outra parada também é que o Sonar Cube tem também uma versão vamos dizer nas nuvens, que caso você queira utilizar, você não precisa ir gastar com máquina, hospedar toda essa solução, você pode utilizar isso nas nuvens. E eu quero mostrar aqui pra você como que a gente pode iniciar com esse processo e depois como que a gente pode fazer com que o Sonar Cube ele fique integrado ao nosso processo de integração contínua, para garantir que somente código de qualidade entre no nosso repositório.

**[01:39]** Então vamos lá, vamos tentar entender aqui. O site é sonarcube.org, eu vou entrar aqui na parte de documentação e aqui eu vou clicar em try out Sonar Cube e eu tenho uma opção para a gente iniciar com uma imagem docker, é isso mesmo, a gente pode rodar o Sonar Cube local no nosso computador, utilizando o docker, então você não tem mais que se preocupar basicamente como que você vai fazer para testar, instalar e tudo mais. Então é mais simples do que você pode imaginar e obviamente quando a gente for botar no ar, a parada é um pouquinho diferente, mas a gente vai utilizar inclusive a versão na nuvem. Então eu vou pegar isso aqui basicamente, eu criei uma pastinha aqui no meu computador chamado Sonar Cube, vou rodar, deixa eu copiar aqui novamente, vou rodar o meu comando docker aqui e ele vai baixar o Sonar Cube pela primeira vez e depois ele vai botar esse camarada para rodar.

**[02:45]** Uma vez que o Sonar Cube esteja rodando, nós vamos começar a brincar e entender um pouco melhor como tudo isso funciona. Então deixa eu dar um docker ps aqui pra mim, vamos lá, eu tenho o Sonar Cube rodando aqui na minha porta 9000, vamos lá então, localhost 2.9000 e está aqui, o Sonar Cube está iniciando. Agora tem uma parada muito importante que eu quero mostrar pra você e eu quero que você preste muita atenção na hora que a gente for iniciar em relação a essa parte do Sonar Cube, que é como que funcionam os principais conceitos dele. Muita gente acaba utilizando o Sonar Cube apenas para ler alguns pedaços de como as coisas estão, mas não sabem configurar, parametrizar e entender como cada parte dessa ferramenta funciona. Eu não sou o expert do expert com Sonar Cube, mas eu tenho que dizer que até que eu manjo bem em relação a essas partes de parametrização e é isso que eu quero falar pra você.

**[03:53]** O login inicial é admin, depois normalmente ele pede pra você criar uma outra senha, então aqui ele está pedindo meu old password e eu vou criar uma nova senha aqui pra gente, update e maravilha galera, estamos logados aqui no Sonar Cube, se você ver aqui, ele está falando que essa versão aqui é apenas para evaluation, ou seja, apenas pra gente testar e brincar, pra gente não utilizar essa versão em produção, obviamente porque a gente está rodando num docker e etc, e não que o Sonar Cube não consiga rodar no docker, mas aqui eu não tenho banco de dados que está sendo utilizado, se eu matar meu container provavelmente tudo vai morrer e eu vou perder todos os dados.

**[04:40]** Então essa é a nossa carinha inicial do Sonar Cube, e aí no nosso próximo vídeo nós vamos começar a brincar com esse cara e entender esse monte de menu, esse monte de coisa que ele traz aqui pra gente. Um grande abraço e até o nosso próximo vídeo.

---

← [Dando push na imagem automaticamente](../m04-ci-com-docker/f304-m04-a04-dando-push-na-imagem-automaticamente.md) · [Conceitos principais](../m05-sonarqube/f304-m05-a02-conceitos-principais.md) →
