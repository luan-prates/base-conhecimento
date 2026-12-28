---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Padrões criacionais"
aula: 3
titulo: "Problemas e controversias do Singleton"
duracao: "05:54"
status: transcrita
conteudo_id: 15571
video_id: "3766a591-eafb-425b-ab1b-5bf8bfc2dd72"
temas: []
---

# Problemas e controversias do Singleton

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Padrões criacionais](f414-m02-padroes-criacionais.md)

← [Desenvolvendo sistema de Cache](../m02-padroes-criacionais/f414-m02-a02-desenvolvendo-sistema-de-cache.md) · [Trabalhando com Singleton e ServiceLocator](../m02-padroes-criacionais/f414-m02-a04-trabalhando-com-singleton-e-servicelocator.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente mostrou, a gente codificou rapidamente um simples sisteminha básico de cache apenas pra gente ver o comportamento do singleton. Mas a grande questão aqui é a seguinte. Qual que é o ponto mais controverso, na minha opinião, em relação ao singleton? E é o que a maioria das pessoas acabam sempre alegando em tese que você não deve usar esse padrão. Se você perceber, esse padrão força a gente a ter duas coisas. Uma coisa aqui é nós temos a implementação das regras de negócio da minha classe, que é o meu cash no final das contas. O segundo ponto que esse camarada faz, ele também controla, através dessa nossa função, desse nosso método, o estado, o processo de criação desse objeto.

**[00:58]** Então, se você perceber, se eu tenho dois objetivos diferentes dentro da mesma classe ela tá quebrando o princípio da responsabilidade única porque a gente muda essa classe por razões diferentes, por exemplo se eu tiver uma necessidade de fazer alteração nessa classe por conta das minhas regras do cache, eu estou fazendo isso ok, beleza? Mas, essa mudança, dependendo da situação, pode afetar outra classe ou outra coisa que está utilizando o singleton pra algo, né? Então, se eu fizer uma mudança nesse cache, nesse objeto, isso pode vir a afetar algo em outro ponto.

**[01:44]** Mas, o ao contrário é o ponto principal aqui, né? se eu mudo esse singleton e que todo mundo tá implementando esse camarada no projeto inteiro eu acabo, né? afetando o restante da minha classe aqui pra mim então o ponto aqui é o seguinte eu tenho dois motivos diferentes pra mudança. Um motivo pra mudança é a mudança das lógicas do meu cache. O segundo razão de mudança é pra controlar o estado da criação desse objeto. Tenho duas responsabilidades conflitantes e, pra muita gente, em diversos aspectos isso é muito ruim. Minha opinião, dependendo do tamanho do sistema que você vai trabalhar, tá?

**[02:30]** Dependendo do que você quer fazer, eu não vejo um problema assim super grave de você utilizar o singleton. Mas o ponto aqui, o importante que você tem que se ligar é, você sabe e você tem que ter consciência que nós temos esse problema, e ele é um problema aqui pra fazer esse controle de instância, de instanciação de objetos, por quê? Porque uma vez que você tá utilizando o singleton, eu vou dar um exemplo muito claro aqui pra você se eu quiser testar essa minha classe ela é muito mais difícil de eu conseguir testar, porque cada vez que eu for precisar testá-la de forma individual, eu sempre vou estar pegando a mesma instância. Então, pra eu testar e conseguir sempre partir ela do zero, pra eu conseguir sempre ter essa parte de reprodução dos meus erros, eu sempre vou ter problema.

**[03:24]** A regra que normalmente eu sempre coloco, principalmente em relação à testabilidade, é o seguinte. Normalmente, e tudo nessa vida tem uma exceção, sempre quando nós formos criar um objeto dentro de uma classe, normalmente você vai ter um problema grave ali de testabilidade. E eu acho que, na realidade, pessoal, o ponto que mais me incomoda do singleton mesmo é esse processo de testabilidade. Deixa mais difícil, ele não acaba utilizando conceitos, por exemplo, de inversão de controle, a parte do solid também. Então, a gente acaba tendo a parte de dependency inversion. Então, no final das contas a gente começa a quebrar princípios solid que um vai desencadeando a quebra do outro e aí nesses casos a gente acaba seguindo quebrando um guia que é o solid que em tese são boas práticas que a gente deveria seguir, mas novamente não é porque eu estou quebrando o solid que em tese são boas práticas que a gente deveria seguir.

**[04:28]** Mas, novamente, não é porque eu estou quebrando o Solid que eu estou fazendo o maior crime do mundo no processo de design e desenvolvimento de software, porque, dependendo do tamanho, dependendo do contexto, eu não estou tão preocupado e tão estrito assim na hora de desenhar o meu software. Obviamente, eu sempre vou tentar desenhar da melhor maneira possível, mas da forma como está aqui hoje, o Singleton, ele está resolvendo esse problema nosso de manter o estado do objeto. Eu sei que a gente tem um elefante na sala, aqui, que são essas duas responsabilidades que nós temos. A testabilidade, ela é um pouco mais chata, aqui nesse caso. Então, eu tenho ciência do que está acontecendo. Posso utilizar dessa forma? Posso. Eu já utilizei singleton pra caramba. Isso é recomendado? Depende do contexto.

**[05:17]** Agora, você deve estar se perguntando, Wesley, qual seria uma outra forma de abordagem que eu poderia resolver o mesmo problema que o singleton resolve, mas sem ter essa quebra tão forte assim do SRP, do Single Responsibility Principle. Então, no próximo vídeo, eu vou fazer uma implementaçãozinha bem simples para a gente tentar resolver esse problema e, obviamente obviamente nós não vamos usar o singleton, mas nós vamos ter o mesmo resultado, e aí você compara o nível de complexidade desses dois camaradas, então vamos nessa

---

← [Desenvolvendo sistema de Cache](../m02-padroes-criacionais/f414-m02-a02-desenvolvendo-sistema-de-cache.md) · [Trabalhando com Singleton e ServiceLocator](../m02-padroes-criacionais/f414-m02-a04-trabalhando-com-singleton-e-servicelocator.md) →
