---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Algumas boas práticas pra construção de imagem"
aula: 1
titulo: "Um processo por container"
duracao: "03:27"
status: transcrita
conteudo_id: 506
video_id: "4389ab49-9297-4eef-9cd6-80727b2ca3f7"
temas: []
---

# Um processo por container

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Algumas boas práticas pra construção de imagem](dp05-m13-algumas-boas-praticas-pra-construcao-de.md)

← [Quiz 05](../m12-quiz-05/dp05-m12-a01-quiz-05.md) · [Usar imagens confiáveis](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a02-usar-imagens-confiaveis.md) →

## Transcrição

**[00:00]** Show de bola! Então você agora já entendeu também como trabalhar com o Docker Registro para distribuir as suas imagens junto com o Docker Hub, que é o principal Docker Registro no mercado. Então agora, nesse capítulo aqui, nesse tópico, nós vamos voltar para a construção da imagem, mas agora eu quero falar com você sobre boas práticas de construção de imagem e a gente vai aqui, aos poucos, melhorar, aperfeiçoar aqui o Dockerfile da aplicação conversão temperatura e também melhorar a construção da imagem, certo? Então, vou falar aqui a regra, a gente vai analisar a construção desse Dockerfile aqui da imagem que a gente criou e a gente vai aperfeiçoando, certo? Bom, a primeira regra é que você só deve colocar para executar um processo por container e, por consequência, na hora de construir a imagem, você só vai colocar um processo para ser executado. Parece meio lógico, né? Quando eu falei lá sobre o isolamento de processo, executar um processo só de forma isolada e tal, mas eu já vi diversos profissionais colocando banco de dados, aplicação, tudo para rodar no mesmo container.

**[01:15]** Dessa forma aqui, eu já vi alguns casos, deixa eu compartilhar aqui a tela, de profissionais que fazem isso aqui. Pega o container e coloca para executar lá no processo dentro do container é o aplicação na bota aqui a peni na e junto com a peni aqui no mesmo cenário colocar para rodar sei lá o mais quer que é também uma dependência do projeto e putz é a dependência do projeto botar para rodar tudo junto e aí internamente fazer essa comunicação tudo dentro aqui de um contêiner único na e por consequência dentro da mesma imagem isso não pode acontecer o contêiner ele é criado para executar aplicações de forma isolada então o que você vai fazer aqui na verdade você vai colocar um container para executar aqui a api e um outro container para executar aqui o MySQL o seu banco de dados ou qualquer outro outro banco de dados que você queira trabalhar.

**[02:29]** E aí você vai falar assim, pô Fabrício, mas aí como é que eu faço para comunicar os dois e tal? Calma, a gente vai falar sobre isso depois, a gente vai falar sobre network, volume, e aí você vai entender melhor como fazer essa comunicação, mas colocar os dois para executar juntos dentro do mesmo container não é a forma correta de fazer, não é a forma que profissionais que se diferenciam no mercado, capazes de trabalhar com containers fazem. Você vai executar um processo por container. Ok? Então, guarda aí. No nosso caso aqui, do conversão temperatura, ele só está executando a aplicação Node.js. Então, não tem muito o que alterar nesse sentido.

**[03:17]** Mas, outros projetos que você for fazer, tenha isso em mente. Só coloca um processo para ser executado dentro de um container. Então, bora lá para o próximo.

---

← [Quiz 05](../m12-quiz-05/dp05-m12-a01-quiz-05.md) · [Usar imagens confiáveis](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a02-usar-imagens-confiaveis.md) →
