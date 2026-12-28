---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 21
titulo: "Exibindo resultado e considerações"
duracao: "04:20"
status: transcrita
conteudo_id: 7013
video_id: "35a717bc-71d5-420d-8d12-8e3217169888"
temas: []
---

# Exibindo resultado e considerações

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Implementando CLI com Cobra](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a20-implementando-cli-com-cobra.md) · [Criando servidor web](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a22-criando-servidor-web.md) →

## Transcrição

**[00:00]** Bom, pessoal, seguinte, agora a gente vai fazer algo que na realidade é bem simples e eu quero passar algumas considerações super importantes aqui pra você. O negócio é o seguinte, o nosso command line interface, o nosso CLI product, ele retorna um string e um error. Então aqui pra gente imprimir o resultado final, deixa eu fechar esses arquivos aqui, só tá complicando a nossa vida, né? Vamos lá, fechar esses caras, application, esse cara aqui, esse cara aqui, esse cara aqui. Então a gente tem esse cara aqui, e como que a gente pode fazer? Ele retorna pra gente um result e um error, então eu vou colocar aqui o result e o error, esse cara vai aqui, se ele tiver um erro eu vou querer imprimir o erro aqui pra gente mesmo, então eu vou colocar aqui, error.error, e caso ele não dê erro, o que que eu vou fazer?

**[00:55]** Simplesmente eu vou dar um fmt.println e vou colocar o nosso result aqui no final. Agora, por exemplo, se eu quiser trabalhar aqui com o nosso create, eu posso clicar aqui pra criar o nosso produto, vamos lá, e olha só, ele deu aqui, o nosso produto foi criado com sucesso, com o preço aqui e o status disabled. Se eu quiser pegar algum produto, o get, o produto com aquele id, são comandos que a gente tinha rodado naquela hora, olha só, ele vai trazer o product id, o name, o price e o status. Obviamente que o price a gente poderia fazer um gasto aqui pra aparecer só as duas casas desse mais e tudo mais, mas isso aí é detalhe.

**[01:43]** O grande ponto, pessoal, e por isso principalmente que eu estou gravando esse vídeo especificamente, é pra gente lembrar o quão simples está a implementação da nossa aplicação a partir de agora. Isso aqui, esse command line que a gente acabou trabalhando, ele poderia atuar como se fosse uma espécie de um framework, ele chega, a gente monta as nossas dependências, ou seja, eu pego meu banco de dados, pego a minha camada de persistência, junto elas no meu serviço e com os meus serviços eu também pego meu adaptador do CLI para que eu consiga gerar esse tipo de resultado. Perceba, galera, sim, a gente demorou um tempo para desenvolver essa nossa primeira parte, mas agora a gente está totalmente livre para criar adaptadores para trabalhar com essa parte.

**[02:35]** Então se eu precisar, por exemplo, fazer um sistema, um Kafka que fique lendo um tópico e toda vez que chega um tópico, eu consigo criar o produto, só vou criar um adaptador do Kafka. Se eu precisar fazer com o RabbitMQ, eu faço, se eu precisar implementar um servidor web, eu implemento aqui, porque o coração da minha aplicação está protegido e eu consigo ter os mesmos resultados, eu só mostro a forma de como eu vou trabalhar. Pessoal, uma coisa que eu quero deixar muito claro, você não é obrigado a trabalhar com essas partes, você não é obrigado a trabalhar nesse formato. Eu no dia a dia não trabalho exatamente assim, mas o que eu quero fazer nesse caso é deixar isso tão escancarado para você que você não tenha mais dúvidas sobre o que é arquitetura hexagonal no final das contas, portas e adaptadores.

**[03:30]** Maravilha? E para tentar deixar isso mais claro possível ainda para você, o que a gente vai fazer daqui para frente, nós vamos implementar rapidamente um servidor web. É isso mesmo, a gente vai pegar tudo isso e fazer como servidor web. Então dessa forma, a gente vai ter tanto a parte do Common Line Interface como o servidor web, executando os mesmos tipos de ações e a gente poderia estar cambiando, vamos dizer assim, o tipo de banco de dados que a gente queria. Então vai ficar bem bacana a gente implementar mais uma camada, mais um adaptador para a gente trabalhar com banco de dados. Maravilha? Espero que tenha ficado claro para você, espero que você esteja gostando, que você esteja aprendendo a nossa implementação, lembrando que você pode fazer isso com a sua linguagem de programação preferida.

**[04:17]** Maravilha? Basicamente era isso.

---

← [Implementando CLI com Cobra](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a20-implementando-cli-com-cobra.md) · [Criando servidor web](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a22-criando-servidor-web.md) →
