---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Variables"
aula: 7
titulo: "Set"
duracao: "03:31"
status: transcrita
conteudo_id: 251
video_id: "9c596bed-9447-418b-b70e-65eca2a47dd3"
temas: []
---

# Set

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Variables](dp12-m03-variables.md)

← [Map](../m03-variables/dp12-m03-a06-map.md) · [Object](../m03-variables/dp12-m03-a08-object.md) →

## Transcrição

**[00:00]** Agora eu vou te mostrar aqui um outro tipo, que é o tipo set. O tipo set é muito parecido com o tipo list, só que ele tem duas características. Primeiro que ele não tem índice nem chave para você manipular. Então você não vai conseguir pegar um elemento do set e manipular diretamente. Você vai ter que interar todos os elementos dentro do set fazendo for it, utilizando função que eu vou te mostrar vou falar mais sobre função lá na frente mas só dessa forma que você vai conseguir trabalhar, e um outro ponto muito importante é que ele não vai considerar elementos repetidos então se você tiver dois elementos iguais, ele só vai considerar um só, vou mostrar aqui como ele funciona, funciona já botei aquele como set string eu vou transformar esse carinha num set a forma de declarar aqui é bem parecido com lixo e tal vou colocar aqui vírgula vou colocar aqui vírgula também opa colocar aqui vírgula também e aqui no caso eu fecho o colchetes aqui igualzinho eu faço com uma lista aqui no caso eu vou copiar para cá vou colocar aqui o meu terraforms tfvars também e aqui eu vou ter que trabalhar diferente que se eu colocar o índice aqui colocar aqui zero e aplicar na ele vai falar não tem índice não trabalha com índice então aqui eu vou utilizar uma função ou falar mais na frente sobre função calma tenha paciência mas basicamente essa função join aqui ela junta aqui os elementos desse set ou de uma lista e coloca todos eles juntos numa string

**[01:50]** separados aqui pelo parâmetro aqui de separação que no caso vai ser a vírgula e o espaço então vai pegar todos esses carinhas botar numa linha só separados por vírgula. Beleza. Coloco aqui. Agora, eu aplico. Aí, vai botar aqui a mudança. Ok. Se eu vir aqui, olha lá. Ele lista para mim. Novamente, eu também posso colocar aqui o tipo ou não. Poderia colocar aqui number. Enfim, ele aceita isso. E aqui, no caso, eu vou mudar. Eu vou botar aqui 2. Botar aqui separado por vírgula né vai ser a filha certo separado por vírgula aqui também e eu vou aplicar de novo vamos ver o que que vai acontecer lá e considera nenhuma alteração e não considera que isso alterado. Por quê? Porque o set vai ignorar esses valores repetidos. Mas, se eu pegar aqui, opa, se eu pegar aqui e colocar uma outra string de outro valor, deixa eu pegar aqui, vou botar aqui teste, só para ficar diferentão, aplico aqui, aí já muda a parada, porque ele vai lá e considera o teste também e você vê que aqui ó não tem ordem a parada vai bagunçada mesmo e não respeita índice não respeita nada disso aí simplesmente vai lá e vai seguindo numa boa certo então esse tipo aqui é bem legal mas tenha cuidado na hora de usar porque ele não vai aceitar valores repetidos, ele tem esse lance de você não mexer com o índice diretamente, é diferente ali da lista.

---

← [Map](../m03-variables/dp12-m03-a06-map.md) · [Object](../m03-variables/dp12-m03-a08-object.md) →
