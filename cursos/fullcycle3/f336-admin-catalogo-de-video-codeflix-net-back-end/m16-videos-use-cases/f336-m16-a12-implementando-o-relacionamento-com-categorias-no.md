---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 12
titulo: "Implementando o relacionamento com categorias no useCase"
duracao: "06:52"
status: parcial
conteudo_id: 9830
video_id: "8491fbfd-0eaa-4c03-8f39-009521f8fc1a"
temas: []
---

# Implementando o relacionamento com categorias no useCase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testes do relacionamento com categorias no useCase CreateVideo](../m16-videos-use-cases/f336-m16-a11-testes-do-relacionamento-com-categorias-no.md) · [Teste em da validação se as categorias existem](../m16-videos-use-cases/f336-m16-a13-teste-em-da-validacao-se-as-categorias-existem.md) →

## Transcrição

> A legenda da plataforma termina em 06:00 de 06:52. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Na última aula, a gente fez o teste referente aos relacionamentos ali do View, Decate, Create, Video como categoria. Nesta aula, a gente vai de fato implementar. Os testes não estão aí passando, se a gente for aqui nos nossos testes e tentar rodar. Vou só pegar um teste específico. Esse cara aqui. Se eu tentar rodar ele, vai quebrar. E de fato, tem algumas coisas ali que não existem ainda. Se eu vier aqui. Category IDs. Na verdade, Categories. Categories IDs não existem lá no nosso Output. E muito menos no nosso Input. Então, é isso aí que a gente vai estar implementando agora.

**[00:45]** Então, vamos lá. Vou só salvar esse carinha aqui. Vamos lá no nosso. Service. Application. Ali nos nossos Use Cases. Use Case Video. Create Video. Ok. E aí, temos aqui. Create Video. Create Video Input. Create Video Output. Então, a gente sabe que no Output, a gente vai ter uma lista de categorias. Então, vou vir aqui. Esse record. E vou criar aqui um I. Video Only Collection. De Video. Video. Que vai ser os nossos Categories IDs. Ok. E aqui, a gente vai precisar deles. Ou também, a gente pode deixar por DPU sendo NULL.

**[01:30]** Ou até por DPU sendo vazio. Por ele, eu acho. Vamos ver aqui se daria certo. Eu acho que esse cara não pega o Empty. Vamos ver. Outro. É, ele não pega o Empty. A gente vai passar aqui. Por quê? Porque vai vindo o vídeo. E aí, aqui no vídeo. A gente dá uma vírgula aqui. Vídeo. E aqui eu tenho Categories. Vamos ver se ele já vai aceitar. É, ele já consegue fazer. Eu poderia dar um As Read Only. Também. Na verdade, eu precisaria fazer um To List. E aí, To List. As Read Only. Mas, ele já vai conseguir parciar. Então, ele precisa. Ok. Bom, perfeito.

**[02:15]** Já estou retornando em Categories IDs. Que vem do Vídeo Categories. Belezinha. Aqui no nosso Create Vídeo Test. Eu vou rolar um pouquinho para baixo. Na verdade, Minuto. Perdão. Voltando lá no nosso Create Vídeo Input. Esse cara também vai receber uma lista de vídeos. Que vai ser o meu Input. Vamos ver aqui. Pode ser um Read Only também. Read Only Collection. Então, tanto faz. Pode ser uma lista. Vídeo aqui. Input. E Categories IDs. Esse cara por depo. Ele vai ser novo. E por depo. Ele vai ser novo. Ok. Que bom. Se não passar. Ok também. Perfeito. Então, vamos lá no nosso Easy Case. No Create Vídeo. Perfeito.

**[03:02]** Aqui a gente fez a validação. Após a validação. A gente pode fazer uma verificação aqui. Que é o If. E aí a gente pega o nosso Input. Input. Categories IDs. Count. Maior que zero. E aí, esse cara pode ser nu. Então, a gente pode fazer isso aqui. E já colocar que vai ser zero. Caso seja nu. Se for mais zero. Mas, se for maior que zero. Eu entro nesse carinha aqui debaixo. O que é? Eu vou adicionar essas categorias ao meu vídeo. Vai ser vídeo. Count. Na verdade, eu posso fazer. O nosso Input Categories.

**[03:51]** Vamos ver se ele já vai ter o fridge. Não vai ter. Mas eu posso dar um toList. E pegar o fridge aqui. E para casa. Item. Ele vai rodar. Opa. E aí, eu faço um vídeo.add. Vídeo.addCategory. Ele vai rodar. Chamando o AddCategory para casa vídeo. Ele está reclamando que pode ser nu. Mas ele só entrou aqui. Se for maior que zero. Então, eu posso falar aqui. Que é certo. Que vai ter alguém. Vai ter algo. Porque senão ele não teria entrado aqui. E perfeito. Então, em tese. Ele vai adicionar no Category. Vai passar no Insert. E o nosso teste. É para dar certo. A gente já fez ali.

**[04:37]** O mapeamento. Do from vídeo. Vamos ver aqui. Então, é para o nosso teste passar. Vamos voltar aqui no nosso teste. E vamos chamar esse cara. Para ver se está passando. Opa. Algo deu errado. Vamos ver o que foi. Kinergy. Não vai ter o be. Equivalente to. Ah. Escrevi errado também. Be. Equivalent to. Agora sim. Vamos levar todos esses caras. Para garantir. Que continuam passando.

**[05:22]** Que já estavam passando. E que a gente não quebrou nada. Vamos lá. E tudo passando. O nosso. Vídeo. E o Category. Da edição. Também passou. Só corrigir aqui. O nomezinho dele. Que ficou errado. Vídeo. Category. Da edição. Ok. Perfeito. E passando. Essa aula. Era para a gente implementar. De fato. Fazer com que ele passasse aqui. E está. Está passando certinho. Essa aula ficou um pouco menor. Uns seis minutos. Então. Vamos lá.

---

← [Testes do relacionamento com categorias no useCase CreateVideo](../m16-videos-use-cases/f336-m16-a11-testes-do-relacionamento-com-categorias-no.md) · [Teste em da validação se as categorias existem](../m16-videos-use-cases/f336-m16-a13-teste-em-da-validacao-se-as-categorias-existem.md) →
