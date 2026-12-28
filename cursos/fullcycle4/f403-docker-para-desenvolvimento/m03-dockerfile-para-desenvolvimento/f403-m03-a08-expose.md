---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Dockerfile para desenvolvimento"
aula: 8
titulo: "Expose"
duracao: "02:24"
status: transcrita
conteudo_id: 14679
video_id: "069221a6-da90-4b0d-97a3-299590088798"
temas: []
---

# Expose

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Dockerfile para desenvolvimento](f403-m03-dockerfile-para-desenvolvimento.md)

← [Estratégias para melhorar performance em sincronização de arquivos](../m03-dockerfile-para-desenvolvimento/f403-m03-a07-estrategias-para-melhorar-performance-em.md) · [CMD vs ENTRYPOINT](../m03-dockerfile-para-desenvolvimento/f403-m03-a09-cmd-vs-entrypoint.md) →

## Transcrição revisada pela plataforma

A instrução EXPOSE serve apenas para a documentação; ela não tem efeito prático. Isso pode gerar confusão, pois tende-se a pensar que, ao expor mais uma porta, está-se realizando um bind, o que não ocorre. A EXPOSE apenas documenta que, nesta imagem, quando o container iniciar, essa porta será utilizada; entretanto, se não for utilizada, nada acontecerá e nenhum erro será gerado.

Em relação à porta, frequentemente ela é empregada apenas para TCP ou HTTP, mas, por vezes, pode ser usada para outro tipo de protocolo, o que também pode ser especificado. Portanto, é recomendável utilizar a EXPOSE para deixar claro quais portas serão utilizadas, documentando o software e facilitando o entendimento. Assim, inclua todas as portas que serão empregadas; por exemplo, se você utilizar as portas 3001 e 3002, especifique-as.

Em seguida, realize o build. Esse procedimento não causará atraso nem gerará uma camada adicional, mas trará benefícios, como a identificação, por parte de determinadas ferramentas, de que essa porta já está definida na imagem. Embora essas ferramentas possam identificar o bind, elas podem auxiliar ao reconhecer o uso daquela porta. Um exemplo é o dev container do VS Code, que, ao detectar a EXPOSE, pode ativar o autobind caso você esqueça de usar o parâmetro "-p".

Em imagens oficiais, por exemplo, o MySQL tem o Expose na porta 3306 e o Postgres expõe a porta 5432 apenas para documentação. Portanto, ao definir a EXPOSE na porta 3000, fica claro qual porta será utilizada.

Vamos prosseguir, e até a próxima.

## Transcrição

**[00:00]** Salve Daz, beleza? A instrução expose serve apenas para a documentação, ela não faz nada. Isso é muito confuso porque a gente tende a pensar que ao colocar expose mais uma porta, eu estou fazendo um bind porta e não é isso. Ela apenas está documentando dizendo assim, nessa imagem aqui, quando o container iniciar, essa porta será utilizada, Mas se você não utilizar, não vai acontecer, um erro não vai acontecer nada. E a questão da porta, muitas vezes vai ser utilizado somente para um TCP, HTTP da vida. Mas às vezes eu posso estar ocupando a porta com outro tipo de protocolo, isso é especificado aqui também. Então é uma boa prática colocar o expose para deixar claro quais portas serão utilizadas. É aquela história de você estar documentando o software para poder deixar as coisas mais claras. Então coloque todas as portas que serão utilizadas aqui. Se é 3001, 3002 que você vai utilizar, ok.

**[01:07]** Então, você vai lá e faz o build aqui. Inclusive, isso não vai atrasar em nada, não vai gerar nem mais uma camada. Mas isso aqui vai ter benefícios. Por exemplo, vão ter ferramentas que vão identificar a sua imagem em barra container e vão saber que essa porta já está sendo utilizada. Claro que ele poderia ver ali o bind, mas aí ele pode te ajudar de alguma maneira já pegando alguma coisa ali daquela porta. Um caso é esse dev container do próprio VS Code que quando você está fazendo esse expose aqui, o que é legal, na verdade você tem que ativar esse modo, ele já pode fazer o autobind, se você esqueceu de fazer aquele "-p", ele já consegue fazer isso para você, enfim.

**[01:55]** É uma documentação que é importante. Você vai encontrar as imagens oficiais, por exemplo, o MySQL vai ter um expose na porta 3306, apenas documentação. O Postgres também vai ter lá a 5. 3306, apenas documentação. O Postgres também vai ter lá a 5432, apenas documentação também. Então, vamos deixar aqui expose na porta 3000, e já está claro exatamente qual porta que será utilizado. Então, pessoal, vamos continuar nossa saga, é isso aí, e até a próxima.

---

← [Estratégias para melhorar performance em sincronização de arquivos](../m03-dockerfile-para-desenvolvimento/f403-m03-a07-estrategias-para-melhorar-performance-em.md) · [CMD vs ENTRYPOINT](../m03-dockerfile-para-desenvolvimento/f403-m03-a09-cmd-vs-entrypoint.md) →
