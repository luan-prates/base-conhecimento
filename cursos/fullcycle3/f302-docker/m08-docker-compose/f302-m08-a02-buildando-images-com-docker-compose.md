---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Docker-compose"
aula: 2
titulo: "Buildando images com Docker-compose"
duracao: "05:10"
status: transcrita
conteudo_id: 6743
video_id: "075c5b3f-804b-4d69-ba2d-1ba85885982c"
temas: []
---

# Buildando images com Docker-compose

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Docker-compose](f302-m08-docker-compose.md)

← [Iniciando com Docker-compose](../m08-docker-compose/f302-m08-a01-iniciando-com-docker-compose.md) · [Criando banco de dados MySQL](../m08-docker-compose/f302-m08-a03-criando-banco-de-dados-mysql.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente entendeu a ideia básica do Docker Compose, mas sempre tem coisas a mais que você vai perceber que no dia a dia você vai precisar utilizar. Primeira coisa que a gente pode verificar aqui é que nós estamos aqui trabalhando com imagens fechadas e muitas vezes no dia a dia, num processo de envolvimento, a gente não vai trabalhar com imagens prontas para a produção, nós vamos trabalhar ali com imagens que vão nos ajudar no dia a dia e por isso a nós não vamos fixar a imagem da forma como a gente vai trabalhar. Então nesse nosso caso o que que nós podemos fazer? A gente pode deixar o nome da imagem apenas como referência para quando o Docker Compose subir ele gerar essa imagem com esse nome ou você não é obrigado a passar. Mas a grande sacada aqui que você pode fazer é o seguinte, você pode passar um comando aqui chamado build e dentro do build você pode passar algo que nós chamamos de contexto, legal? E o que o contexto faz no final das contas? Você vai passar em qual é a pasta no final das contas que você tem o seu docker file e nesse nosso caso aqui é a pasta laravel e você vai passar aqui também o nome do arquivo do seu docker file que nesse caso aqui é docker file .prod, legal? E agora é isso aí e agora eu posso fazer a mesma coisa pra minha imagem do nginx, tá? Eu vou colocar build, aqui eu vou chamar de nginx só pra você saber eu renomei essa passinha aqui pra você não ficar com

**[01:44]** esse estranhamento porque eu tinha digitado errado e também estava me deixando louco com esse nome errado. Então com isso o que vai acontecer? Toda vez que eu subir o meu docker compose ele vai olhar nesse build, vai gerar o build dessa imagem com esse nome, tá? Se eu não colocar o nome da imagem ele vai gerar com outro nome interno dele e ponto, tá? Esse que é o grande ponto aqui. Então deixa eu só ver se eu não tenho nenhum docker rodando, não tenho nenhum docker, nenhum container rodando eu vou dar agora que um docker compose app. Agora uma coisa interessante é muitas vezes eu quero dar um docker compose app mas não quero travar o meu terminal então o que eu posso fazer? Apenas dar um "-d". O "-d'' é detected, então ele vai liberar o terminal pra mim de novo e vai desatachar os processos do docker compose da minha máquina, da minha máquina não, do meu terminal. Então vou dar um enter aqui, ele está criando agora aqui esses containers pra mim. Se eu dar um docker compose ps agora eu posso dar um docker compose ps, olha que legal, e der um enter você vai ver aqui que no caso do docker compose, deixa eu rodar novamente aqui somente para ficar melhor para a visualização, eu não preciso mais dar só um docker ps, eu posso dar um docker compose ps e ele vai trazer somente os containers do docker compose que estão rodando aqui pra mim. E agora você vai ver que está tudo bonitão e funcionando. E agora também você vai poder perceber que ele está usando as mesmas imagens, os mesmos docker files que a gente estava

**[03:25]** trabalhando. Ah Wesley, e se eu mexer no meu docker file? Como que ele vai saber que eu mexi? Na realidade ele não sabe, mas você pode fazer algo do tipo que é o seguinte, você pode dar um docker compose, deixa eu dar um docker compose down, somente para ele desligar esse cara, docker compose down ele desce aqui o serviço e agora olha só que interessante, eu posso dar um docker compose app-d e olha só que interessante, menos menos build. Quando eu der um menos menos build aqui, ele vai rebuildar as imagens aqui pra mim, ele vai perceber a imagem que ele tem antes com a imagem agora vai fazer diferença e vai gerar o build pra mim. Então tudo que eu mudei na imagem ele vai gerar atualização aqui pra mim. Então docker compose menos d, menos menos build toda vez que você mudar os seus arquivos do docker file, legal? Então agora o que você aprendeu? Que você não precisa mais deixar a imagem fixa aqui, se eu não quiser deixar eu não deixo, mas cada vez que eu rodar um docker build ele vai subindo um nome bizarro ali na imagem, eu acho que nem coloca nome, não lembro como é que ele faz, mas você pode deixar o nome de uma imagem aqui fixo, pode colocar que deve ou qualquer coisa do tipo pra saber que o docker compose está trabalhando dessa forma aqui com você, legal? Mas tem muito mais coisa que a gente vai aprender ainda sobre docker compose, então fica ligado no nosso próximo vídeo.

---

← [Iniciando com Docker-compose](../m08-docker-compose/f302-m08-a01-iniciando-com-docker-compose.md) · [Criando banco de dados MySQL](../m08-docker-compose/f302-m08-a03-criando-banco-de-dados-mysql.md) →
