---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Integração contínua"
modulo: "Sonarqube"
aula: 8
titulo: "Trocando de Quality Gate"
duracao: "05:18"
status: transcrita
conteudo_id: 6804
video_id: "a7e2e6e4-58db-4e71-b48d-537d9c950658"
temas: []
---

# Trocando de Quality Gate

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Integração contínua](../f304-integracao-continua.md) › [Sonarqube](f304-m05-sonarqube.md)

← [Executando SonarCloud](../m05-sonarqube/f304-m05-a07-executando-sonarcloud.md) · [Questionário](../m06-questionario/f304-m06-a01-questionario.md) →

## Transcrição

**[00:00]** Fala aí pessoal, beleza? Seguinte, eu tô gravando esse vídeo aqui mais como um adendo do vídeo anterior, somente para deixar uma parada muito clara aqui pra você. Quando o seu código passar ou não passar e etc, tudo isso sempre é baseado em relação à parte de quality gate. Legal? Então aqui ele não passou porque é 50%, provavelmente a quality gate padrão é de 80% ou 70% a parte de cobertura. E daí você deve estar pensando, Wesley, mas onde que eu vejo isso? Se você for aqui na administração, na parte de quality gate, você vai ver que tem o sonar way, que é a padrão aqui. Ah Wesley, mas eu quero trocar, aonde que eu crio? Eu não tô achando a opção para criar a quality gate. Lembre-se, principalmente aqui no sonar cloud, você cria profiles, regras e etc, mas não no projeto, você cria em nível de organização. Legal? Então para isso, o que você tem que fazer? Você vai aqui em My Organizations, você clica aqui nesse caso, o meu é Code Education, e aqui você vai ver aquele menu mais parecido com aquele que nós vimos antes, onde a gente administra o sonar cloud em si.

**[01:15]** Então aqui em quality gates, você tem a opção de criar a sua ou copiar uma quality gate existente. Então eu posso dar um copiar, eu vou falar code gate, por exemplo, vou criar uma nova aqui, e nessa code gate aqui eu posso simplesmente falar, olha, não pode ter menos que 45%, legal? Então aqui está baseado a minha cobertura, e eu posso falar qual projeto eu quero que esteja atribuído essa quality gate, e nesse caso eu selecionei aqui o nosso fs2, fc2 sonar cloud, legal? Isso aqui é uma parada importante, mas lembrando que se eu for aqui em projects agora, ou clicar aqui no meu projeto, você indo aqui em quality gates, você vai ver que eu já estou com a code gate selecionada, ou eu posso trocar qual a quality gate que eu estou utilizando. E aqui eu tenho a minha GitHub Actions, etc. Provavelmente para ele refletir o novo código, ele tem que rodar novamente para ele conseguir passar. É isso que eu quero fazer agora aqui, somente para não deixar absolutamente nenhuma dúvida aqui pra você. Eu vou simplesmente, deixa eu ver o que eu posso colocar, vou dar um enter aqui, somente para a gente fazer uma alteração qualquer aqui no nosso código.

**[02:48]** E vou subir essa parada de novo. Quero sempre deixar as coisas mais claras do mundo, porque às vezes a galera não se encontra aqui nessa versão aqui do sonar cloud, não entra na administração e fica procurando a quality gate dentro do próprio projeto. O GitHub Actions já começou rodar novamente aqui pra gente, então nós temos que aguardar ele rodar novamente, vamos entrar aqui, somente mais alguns minutinhos e já vai estar aqui pra gente. Lembrando que agora nós estamos aqui rodando com uma outra quality gate, legal? Então isso é importante você saber, porque agora a quality gate nossa aqui, opa, será que eu troquei? Ah não, né? Espero que não, porque daí, deixa eu olhar aqui, vamos lá, vamos lá, quality gate, ah não, está a code gate ainda aqui, ele vai pegar essa nossa quality gate nova aqui ainda. Vou cair aqui, e ele está aqui na versão antiga ainda aqui do nosso processo de CI, então a gente tem que aguardar esse cara rodar. Então rodou a primeira vez com 20%, segunda vez com 50% e não passou, e a gente tem que esperar ele rodar novamente, mas a nossa quality gate, agora a nossa cobertura, ela vai ser, no final das contas, de 45%, então ele passou. Olha só aqui então, agora aqui eu posso dar um merge, apesar de estar com

**[04:28]** 50% de cobertura, o quality gate passou, tá? Então vamos aqui, está vendo? Passou, e ele fala que eu estou com 50% de cobertura em relação ao meu código. E agora eu estou muito feliz e contente, eu vou clicar aqui em confirma e merge, e o meu código ele foi parar, mergeado agora no meu repositório develop. Posso deletar meu branch e estou muito feliz agora com o Sonar Cloud rodando, modifiquei o meu próprio quality gate e agora tá tudo ok. Maravilha? Espero que eu tenha deixado esse ponto muito claro pra você, somente para evitar qualquer tipo de confusão. Um grande abraço, tudo de bom e até a próxima!

---

← [Executando SonarCloud](../m05-sonarqube/f304-m05-a07-executando-sonarcloud.md) · [Questionário](../m06-questionario/f304-m06-a01-questionario.md) →
