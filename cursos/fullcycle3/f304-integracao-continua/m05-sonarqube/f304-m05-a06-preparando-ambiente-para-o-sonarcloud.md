---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Integração contínua"
modulo: "Sonarqube"
aula: 6
titulo: "Preparando ambiente para o SonarCloud"
duracao: "09:08"
status: parcial
conteudo_id: 6802
video_id: "a7f0af32-bbfa-46de-8854-2118de2ae534"
temas: []
---

# Preparando ambiente para o SonarCloud

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Integração contínua](../f304-integracao-continua.md) › [Sonarqube](f304-m05-sonarqube.md)

← [Cobrindo código Javascript](../m05-sonarqube/f304-m05-a05-cobrindo-codigo-javascript.md) · [Executando SonarCloud](../m05-sonarqube/f304-m05-a07-executando-sonarcloud.md) →

## Transcrição

> A legenda da plataforma termina em 06:42 de 09:08. O restante está pendente.

**[00:00]** Olá pessoal, tudo bem? Agora que você entendeu a ideia básica de como trabalhar com o Sonar Cube, a gente vai avançar e nós vamos pegar uma versão online rodando nas nuvens do Sonar Cube, que é um serviço chamado de Sonar Cloud. Lembrando que isso aqui que eu estou mostrando não é nada patrocinado, não estou ganhando nada com isso, mas essa é uma opção de você conseguir rodar nas nuvens do Sonar Cube, integrando o seu processo de integração contínua. Um outro ponto importante aqui também é que você pode fazer isso com o seu próprio servidor. Então a nossa ideia aqui é basicamente pegar esse código que nós temos, que nós estamos trabalhando, e quando nós criarmos uma pull request, ele vai rodar ali a GitHub Actions, vai rodar os testes que nem a gente aprendeu a fazer até o momento, e depois disso ele vai passar pelo Quality Gate do Sonar Cloud. Se tiver tudo ok, ele vai deixar a gente fazer o merge.

**[01:02]** Então eu quero fazer essa configuração do zero aqui, pra gente fechar com chave de ouro essa parte de integração contínua. Maravilha? Então vamos lá. Primeira coisa, antes de eu sair criando o repositório, eu quero, na realidade, fazer o seguinte, eu vou subir essa aplicação Go, então de cara aqui eu vou criar um git ignore aqui pra gente, pra ele não subir nada que é .scannerwork aqui pra gente, e nada também que é covert out aqui também pra gente. Legal? Então eu vou criar aqui a pastinha, eu vou entrar na pasta Go, vou dar um git init aqui pra gente, git status, maravilha, é isso que a gente estava precisando. Uma outra coisa que nesse caso eu vou mudar aqui pra gente é que eu não vou precisar mais passar qual é o rl e qual é o token de login aqui pra gente. Por quê? Porque nós vamos utilizar um serviço na nuvem.

**[02:09]** Então com isso aqui, o que eu vou conseguir fazer? Eu vou conseguir criar um repositório. Então eu vou chegar aqui, novo repositório, eu vou colocar a fullcycle2 a sona-cloud. Vou criar meu repositório, vou deixar ele como público aqui, vou criar esse repositório, vamos lá. E agora que eu estou fazendo isso, eu vou adicionar esse camarada. Vou também adicionar esse cara como branch-man aqui. Ah, ele não está deixando eu fazer isso ainda porque eu não comitei nada. Então vou dar um git add ponto, git commit, menos m, eu vou colocar aqui add some function. Maravilha! E agora sim, ele vai dar um git branch-man, vou dar um git push origin-man, ele vai subir esse cara aqui. Maravilha! E eu também vou dar um git checkout-b develop e eu vou dar um git push origin develop. Maravilha!

**[03:28]** E agora que nós temos esses nossos dois repositórios aqui online, o que eu vou fazer nesse momento? Eu vou criar aquela nossa pastinha do GitHub, fazer o processo do workflow e depois nós vamos entrar aqui com os detalhes do sonar-cloud. Então para isso, eu vou criar a minha pasta .github barra workflows e aqui dentro eu vou criar um arquivo chamado ci.yml e nesse arquivinho meu de ci, eu vou colocar um nome aqui ci-sonar-cloud, somente para deixar mais claro qual o exemplo que a gente vai trabalhar.

**[04:14]** Vou falar que ele vai funcionar baseado em pull request, nos branches que ele vai trabalhar, ele vai trabalhar no branch develop por enquanto e eu vou setar alguns jobs para esse cara. Quais são os jobs aqui? runs on ubuntu-latest, aqui que eu vou pedir para esse cara rodar e finalmente os steps. Os meus primeiros steps é actions barra checkout arroba v2. Lembrando galera que nós estamos fazendo basicamente tudo que a gente já aprendeu nesse nosso capítulo. Uses aqui actions barra setup traço o gol arroba v2. Maravilha! E aqui eu vou falar qual é a versão do gol e aqui eu vou colocar gol traço version 1.15. Show de bola! E agora vem a nossa grande sacada aqui. Nós vamos querer fazer com que ele rode nesse momento aqui um gol test. Então vamos lá, um gol test e na hora que eu vou colocar o gol test eu vou falar o coverage aqui, lembra? gol test cover profile coverage .out. Então vou rodar esse camarada aqui, coverage profile .out nesse cara aqui. Então com isso eu consigo basicamente rodar os meus

**[06:00]** testes. Bom, pra isso nesse momento agora eu quero fazer o meu teste bonitinho pra ver se isso aqui está rolando. Então eu vou criar aqui git checkout .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit .git commit

---

← [Cobrindo código Javascript](../m05-sonarqube/f304-m05-a05-cobrindo-codigo-javascript.md) · [Executando SonarCloud](../m05-sonarqube/f304-m05-a07-executando-sonarcloud.md) →
