---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Repositórios Privados"
aula: 3
titulo: "Criação das credenciais"
duracao: "06:43"
status: transcrita
conteudo_id: 724
video_id: "aa5d5abf-79b1-4ac4-a030-bc0689390dc7"
temas: []
---

# Criação das credenciais

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Repositórios Privados](dp06-m09-repositorios-privados.md)

← [Montando o repositório privado](../m09-repositorios-privados/dp06-m09-a02-montando-o-repositorio-privado.md) · [Criação do Deployment com Autenticação](../m09-repositorios-privados/dp06-m09-a04-criacao-do-deployment-com-autenticacao.md) →

## Transcrição

**[00:00]** Bom, então agora que eu tenho o repositório privado criado, eu tenho agora que configurar o Kubernetes para fazer o acesso. Porque eu, aqui, junto com você, eu fiz aqui o Docker login e autentiquei de boa, funcionou e tal. Mas, pô, eu não vou ficar autenticando ali o tempo todo, até porque eu posso trabalhar com vários outros repositórios no Kubernetes. Então, eu tenho que armazenar as minhas informações de acesso, minhas credenciais, o usuário e a senha, para que o Kubernetes utilize. E a gente tem um objeto para isso no Kubernetes, que é o secret. Inclusive, o secret tem um tipo de secret, que é o de credencial do Docker. Então, eu vou utilizar exatamente esse cara para poder fazer a minha autenticação.

**[00:49]** Então, o primeiro passo aqui para fazer com que eu trabalhe com repositório privado é ter uma Secret para armazenar as minhas credenciais. No caso aqui, você pode fazer a criação de duas formas diferentes você pode utilizar o arquivo em ou você pode utilizar também é no caso o a linha de comando eu recomendo que você utilize a linha de comando porque o manifesto ele vai ter um dado sensível que a sua senha e ele trabalha com base 64 por padrão então não recomendo que você utilize o o secret diretamente com manifesto cria ele via linha de comando que é o que eu vou te mostrar aqui agora se você está trabalhando com o vault ou com outro outra ferramenta de armazenamento de segredos de credenciais aí é outra abordagem você pode estar direto lá na ferramenta mas aqui a gente vai fazer da forma 100% cobernex então vou utilizar a linha de comando certo então eu vou fazer o seguinte eu vou executar aqui o comando a outra importante eu já tenho aqui ó um crochê cobernex certo criado eu estou utilizando aqui o K3D, mas você pode utilizar K, você pode utilizar qualquer tipo de Kubernetes, vai funcionar da mesma forma.

**[02:13]** Então, a gente vai criar aqui o nosso secret. Eu vou executar aqui, ó, kubectl create secret. E aí, eu tenho que especificar o tipo de secret que eu vou utilizar que no caso aqui vai ser o tipo doque registro certo Ah mas aí Fabrício eu não estou utilizando o doque eu tô utilizando o celular o o sr da w você vai utilizar também o tipo docker-register, porque, na verdade, ele vai trabalhar como um registro aqui. Certo? Então, beleza. Então, dessa forma, eu vou colocar aqui docker-auth, vai ser aqui a autenticação, o nome do meu secret, eu vou botar aqui a autenticação do docker, e eu tenho que passar alguns parâmetros aqui.

**[03:04]** eu vou botar aqui autenticação do doc e eu tenho que passar alguns parâmetros aqui. O primeiro é o doc server, é o servidor do meu doc registro. Aqui no caso eu vou utilizar o docker hub, mas você vai utilizar o endereço do seu registro. É aqui que você vai colocar o endereço do seu SR, do seu ACR e por aí vai. No caso aqui, dockerhub, eu vou utilizar o endereço do dockerhub, que é https://index.docker.io.v1/. Opa, v1/. Certo? Então, aqui eu já especifiquei o servidor do docker-register. Agora, eu vou passar aqui o docker-username, certo?

**[03:55]** Que vai ser o meu usuário, que aí vai ser aqui, Fabrício Veronese, que é o meu usuário lá do register. Fabrício Veronese, que é o meu usuário lá do registro. Vou passar aqui o meu docker password, que vai ser aqui a minha senha. E aí, esse cara eu vou botar por último, na verdade. Eu vou botar aqui primeiro o meu docker e-mail, certo? Vai ser Fabrício, é, arroba, cubedev. Ah, não, tem que botar o meu e-mail de cadastro, que é fabricioverones.com É onde eu tenho cadastrado o meu e-mail do Docker Hub. E aí sim, eu vou passar aqui o Docker Password. Certo? No caso aqui, eu vou botar a minha senha.

**[04:43]** A senha que eu tenho lá no meu Docker Hub. Vou botar aqui 1, 2, 3, 4 5, 6, não é essa mas eu vou botar aqui como se fosse depois eu altero aqui quando a gente for trabalhar mas aí eu executo, beleza vai criar aqui o meu secret e aí pra verificar se está tudo certo eu venho aqui docker aqui rubctr get secret ficar se está tudo certo, eu venho aqui aqui docker, aqui kubectl get secret, ah lá eu botei aqui a minha secret e aí só para mostrar para você a estrutura do yaml, eu vou botar aqui docker que docker, que se esmeia com docker trabalhando com docker aqui vem na cabeça o docker, mas não tem problema kubectl get secret, certo? Vou botar aqui o nome do meu secret.

**[05:31]** E aí eu boto aqui o "-o", em YAML. Olha lá, eu vou ver a estrutura para criar aqui de forma, utilizando o manifesto. Eu posso fazer aqui dessa forma, botando aqui o docker config json. Essa aqui é a estrutura para você criar o manifesto utilizando o YAML. Para você criar o secret utilizando o manifesto no formato YAML. Mas como eu disse, eu não recomendo. Eu recomendo que você faça assim com linha de comando, que aí você pode pegar aqui depois também de um do gerenciador de credencial e por aí vai certo então agora que eu tenho a secret criada eu posso agora alterar lá o meu manifesto lembrando eu coloquei ali a minha senha 126456 agora eu vou alter aqui, antes de ir para o próximo vídeo.

**[06:27]** Você tem que colocar a sua senha lá no password. Coloca a sua senha correta, senão não vai funcionar. Beleza? Então, eu vou trocar aqui a minha senha e a gente vai para o próximo vídeo para implementar realmente o manifesto utilizando essa credencial.

---

← [Montando o repositório privado](../m09-repositorios-privados/dp06-m09-a02-montando-o-repositorio-privado.md) · [Criação do Deployment com Autenticação](../m09-repositorios-privados/dp06-m09-a04-criacao-do-deployment-com-autenticacao.md) →
