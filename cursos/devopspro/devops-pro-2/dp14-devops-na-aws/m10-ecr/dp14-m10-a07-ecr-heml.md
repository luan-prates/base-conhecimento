---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "ECR"
aula: 7
titulo: "ECR Heml"
duracao: "03:55"
status: transcrita
conteudo_id: 1000
video_id: "1c629eff-6a53-4e10-b789-9418c9555227"
temas: []
---

# ECR Heml

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [ECR](dp14-m10-ecr.md)

← [ECR Docker](../m10-ecr/dp14-m10-a06-ecr-docker.md) · [Introdução](../m11-elastic-container-service/dp14-m11-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, vamos lá. Então agora que você já aprendeu como subir uma imagem em Docker, vamos subir o Helm Chart. Primeiro ponto é ter ali o nosso chart criado. Eu não vou entrar aqui no detalhe de criação de chart. Eu vou criar um chart básico e a gente vai subir ele, certo? Então eu vou vir aqui, eu vou abrir o meu VS Code e eu vou criar aqui um package, um chart package para a gente trabalhar como base. É importante criar o nosso chart com o mesmo nome do repositório. Então, aqui na nossa página da AWS, eu vou pegar aqui o nome do repositório, que vai ser aqui, ó, o aula.sr.helm.

**[00:49]** Então, eu vou pegar aqui esse nome, e eu vou executar, preciso ter o Helm aqui instalado e tudo mais, eu não vou entrar aqui nesse ponto, né, assiste as aulas de Helm do curso de Kubernetes, e aí eu vou vir aqui, ó, Helm, Create, Aula, SR, Helm, Executo, ele vai criar aqui o chat para mim. Se eu olhar aqui no VS Code, eu tenho aqui já o chat criado. Então, no caso aqui, eu tenho o meu chat criado com a versão, no caso aqui, 1.0.1 ou melhor 0.1.0 e eu vou fazer o seguinte eu vou executar aqui o comando helm package certo? criando aqui com o nome correto o aul.sr helm, ele vai empacotar aqui para mim, utilizando a versão declarada lá no chart.

**[01:47]** E agora eu vou fazer a autenticação no Helm Registry. Para isso eu vou utilizar como base o mesmo comando aqui. Opa. O mesmo comando aqui que ele me mostra para o dock. Só que eu vou copiar só essa parte aqui inicial, e aí deixa eu botar aqui no notepad, pra poder ficar melhor de montar aqui o comando, eu vou pegar aqui esse comando e eu vou juntar aqui com o comando helm registry, certo login, pra poder autenticar, E aí eu vou passar aqui o username, vai ser AWS, e aqui o password, eu vou botar password stdin, e aí eu vou colocar aqui o meu repositório aqui do registry. pegar aqui cadê que certo beleza e aí eu pego aqui o comando e eu vou executar esse cara do um criar aqui beleza e aí ele vai autenticar lá beleza autenticou E aí aqui eu posso subir o meu chart executando o real me push pegando aqui o endereço certo?

**[03:26]** botando aqui no caso o CI dos pontos barra a barra, colocando aqui ele vai enviar para mim, beleza? Foi se a gente olhar aqui o repositório está aqui o meu chart, inclusive ele me mostra aqui, o tipo do artefato é o Helm Chart, a gente vai ver melhor como trabalhar com o Helm Chart nos projetos práticos. Mas aqui você já viu como subir aqui para o SCR.

---

← [ECR Docker](../m10-ecr/dp14-m10-a06-ecr-docker.md) · [Introdução](../m11-elastic-container-service/dp14-m11-a01-introducao.md) →
