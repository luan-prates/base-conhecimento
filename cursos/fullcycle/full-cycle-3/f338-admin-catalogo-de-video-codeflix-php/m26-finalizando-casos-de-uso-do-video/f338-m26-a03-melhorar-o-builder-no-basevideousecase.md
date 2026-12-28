---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 3
titulo: "Melhorar o builder no basevideousecase"
duracao: "04:21"
status: transcrita
conteudo_id: 8732
video_id: "26564960-f486-42da-b2bb-b2b043046ab4"
temas: []
---

# Melhorar o builder no basevideousecase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Criar o caso de uso para atualizar um vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a02-criar-o-caso-de-uso-para-atualizar-um-video.md) · [Criar os dto de entrada de saída de atualização de vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a04-criar-os-dto-de-entrada-de-saida-de-atualizacao.md) →

## Transcrição

**[00:00]** Então, continuando, agora o que a gente quer fazer? É algo que eu já tinha adiantado antes, que é justamente uma correção, não uma correção, mas algo pensando no reaproveitamento, que é do nosso Base Video User Case. Por quê? Veja que aqui, a gente está utilizando, jogando diretamente, ou seja, eu acoplei diretamente no construtor do nosso Base, eu vou utilizar um Builder específico. Mas, perceba que eu posso utilizar, não só posso ter uma estratégia desse padrão, é que eu posso ter vários Builders para construir aquele objeto. Ou seja, eu posso ter um Builder para construir de uma forma que eu vou editar, outro Builder para construir para cadastrar, outro Builder de outra forma, enfim. Então, eu posso ter vários Builders. Então, se eu acoplar aqui, não fica interessante. Então, o que a gente pode fazer? Primeira coisa, aqui eu estou pegando justamente o nosso Builder de vídeo.

**[00:46]** Eu vou pegar a interface, vou pegar aqui a própria interface, que eu acho que eu deixei o nome de Builder mesmo, vou deixar esse nome mesmo. Então, eu jogo a interface, trabalho sempre com interface, um ponto bem importante. Agora eu jogo para o tipo interface, perfeito. E como que eu vou pegar um Builder? Lembrando que eu posso ter um Builder. Poderia até utilizar o mesmo Builder, mas para cadastrar e edição, eu vou ter Builder diferente, por conta da nossa estratégia. Então, eu posso vir nesse cara aqui, como ele já é uma classe abstrata, é um ponto bem importante. Eu posso vir aqui, vou criar um abstract, protected, function, chamado aqui, getBuilder, ou simplesmente Builder. Esse getBuilder pode retornar a instância, ou poderia falar assim, retorna, aí a instância, se eu quiser falar, retorna a instância para mim.

**[01:36]** Então, retorna a class Builder, interface Builder, algo que implementa a interface Builder. Assim, eu estou obrigando que retorne a instância. Se eu colocar string, aí eu poderia retornar o próprio Builder. Eu faço return Builder 2.2.class, mas eu prefiro retornar a interface. Beleza. Então, eu já estou obrigando quem estender o nosso Base, automaticamente definir qual é o Builder dele. Então, agora eu simplesmente, aqui no nosso getBuilder, eu simplesmente faço um getBuilder. Só isso. Perfeito. Vamos olhar agora o nosso update. Olha aqui. Tanto o nosso update, quanto o nosso próprio create, já vai estar errado.

**[02:21]** Está dando erro, porque não tem o nosso método abstrato. Vamos criar esse método abstrato. E vai ser obrigatório criar. Aqui eu retorno um new, e aqui eu retorno o próprio Builder. Um new BuilderVideo. Perfeito. Aqui já está feito. Porque está dando erro. Vou salvar esse code que está lento. Pegou o Builder certinho. Ele é um próprio Builder, está aqui. Está certinho. Perfeito. E eu acho que é porque eu não importei o Builder.

**[03:10]** Agora sim. Beleza? Já implementei aqui. E no nosso de update, esse nosso useCodeUpdate, também está dando erro, porque eu não implementei o Builder. Aqui eu vou retornar um Builder diferente. Importo nosso interface Builder. E aqui eu vou importar um BuilderUpdate. Vou colocar o nome que eu coloquei o Builder aqui. Coloquei o nome de UpdateVideoBuilder. Perfeito. Aqui eu retorno um new UpdateVideoBuilder. Pronto. Então com isso agora, eu deixei dinâmico. A questão do Builder específico para cada use case, que faz mais sentido. Especialmente nesse caso aqui, porque cada Builder vai ter um comportamento extremamente diferente um do outro.

**[03:58]** Beleza? Nosso Base está ok. Deixei aqui protegido. É importante ficar protegido. Se eu colocasse essa propriedade privada, eu não teria acesso a esse Builder. Embora seja protestado. Ok. Só para desencargo de consciência, deixa eu vir aqui no nosso de create. Roda o teste de novo. Apenas nesse arquivo. Porque se eu rodar no de update, vai dar erros. Roda aqui de novo. Está passando bonitinho. É exatamente o que a gente precisa.

---

← [Criar o caso de uso para atualizar um vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a02-criar-o-caso-de-uso-para-atualizar-um-video.md) · [Criar os dto de entrada de saída de atualização de vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a04-criar-os-dto-de-entrada-de-saida-de-atualizacao.md) →
