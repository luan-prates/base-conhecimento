---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 6
titulo: "Checkout simplificado"
duracao: "04:05"
status: transcrita
conteudo_id: 15417
video_id: "30045e06-70af-4895-9797-d7ad184ae503"
temas: []
---

# Checkout simplificado

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Booking sem violação](../m03-srp/f413-m03-a05-booking-sem-violacao.md) · [File Upload Service](../m03-srp/f413-m03-a07-file-upload-service.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que vocês já entenderam um pouco mais ou menos a ideia, a gente vai olhar mais um exemplo muito similar aqui. Por exemplo, um serviço de checkout, que inclusive a gente vai desenvolver um depois aqui, pensando nesses aspectos. Serviço de checkout aqui, novamente, ele acaba orquestrando. Então, eu faço a validação do estoque, eu faço o cálculo de imposto e faço o processamento de pagamento. Então, se você perceber, eu ainda tenho um fluxo passando onde eu faço as validações. Novamente, grande problema aqui. Tudo que faz parte de uma orquestração pode mudar. Porém, essas mudanças de como isso é orquestrado, elas são regras de negócio de forma geral, logo, esse fluxo e esse tipo de classe tem que acabar existindo de uma forma ou de outra.

**[00:53]** Ou, obviamente, se você trabalhar com alguns outros padrões, por exemplo, padrões de eventos de domínio, eventos de outras formas, você consegue ir disparando eventos, fazendo com que esse fluxo vá batendo em diversas partes do seu código, tentando deixar a coisa mais desacoplada possível, mas dependendo da situação, o nível de complexidade disso é tão alto que não vale a pena. Então, novamente, o problema aqui está como que essas coisas estão consolidadas. Um cálculo de imposto, uma forma de verificação de estoque de uma forma totalmente granular aqui, vai gerar um problema muito claro de manutenção e, novamente, a minha classe tem muitas razões de mudar, porque a forma de calcular imposto pode ser uma forma aqui, nesse caso, de um jeito, no outro lado de outro.

**[01:47]** Então, eu posso criar diversas estratégias para que, quando mudar o meu cálculo de imposto, isso afetar o meu checkout mais de uma forma modular. Onde, para mim, a responsabilidade do checkout é validar, pegar o cálculo do imposto e processar o pagamento. Mas ele apenas orquestra. Ele não tem essas regras de forma granular. Aqui tem uma possível resolução. Ou seja, eu valido se eu tenho um cara no estoque. Ou seja, um stock validator. Aí eu tenho um calculador de taxa. Ou seja, um taxcalculeiro. E eu tenho um processador de pagamento, que é o meu process payment legal? então na prática como que esse checkout poderia ficar? eu recebo aqui esses componentes através do meu construtor, a gente está falando aqui de dependency inversion, no final das contas inversão de controle que a gente acaba tendo, mas o meu processo de checkout ele acaba validando, calculando a taxa e processando, mas de uma forma mais abstraída.

**[02:50]** Lembrando que esse cara aqui, o correto de forma geral, seria alguma implementação de alguma interface, de alguma outra estratégia para eu gerar esse tipo de serviço. Novamente, se eu preciso de serviços de check-out diferentes de acordo com regras, é melhor eu duplicar o meu check-out e ter estratégias de check-out diferentes do que necessariamente ficar remendando esse aqui, porque aí sim ele vai ter múltiplas razões para mudar. Se esse check-out for, sei lá, check-out B2C para aquela minha loja, esse cara não vai ter outra razão pra mudança se ele trabalhar dessa forma. Agora, se ele é um checkout B2C e B2B, onde o B2B tem regras diferentes da parte B2C, aí a coisa começa a complicar e eu começo a ter outras razões pra mudança, então acaba violando. Beleza?

**[03:42]** Novamente, depende muito do contexto, tá? No contexto que eu estou passando aqui para vocês, começa a ficar mais claro como que eu consigo começar a me organizar. Obviamente que isso tem muito conceito de padrões de projeto, design pattern, orientação a objetos, que no final das contas acaba englobando todos esses princípios do Solid. Beleza? Então, bora nessa no próximo exemplo.

---

← [Booking sem violação](../m03-srp/f413-m03-a05-booking-sem-violacao.md) · [File Upload Service](../m03-srp/f413-m03-a07-file-upload-service.md) →
