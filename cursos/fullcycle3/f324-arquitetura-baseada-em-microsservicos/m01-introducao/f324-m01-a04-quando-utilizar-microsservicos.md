---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Introdução"
aula: 4
titulo: "Quando utilizar microsserviços"
duracao: "10:57"
status: transcrita
conteudo_id: 9018
video_id: "735c383c-6c4b-41a2-bff6-3c6840e5a1d5"
temas: []
---

# Quando utilizar microsserviços

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Introdução](f324-m01-introducao.md)

← [Microsserviços vs Monolíticos](../m01-introducao/f324-m01-a03-microsservicos-vs-monoliticos.md) · [Quando utilizar sistemas monolíticos](../m01-introducao/f324-m01-a05-quando-utilizar-sistemas-monoliticos.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai falar um pouquinho quando a gente deve utilizar sistemas monolíticos e quando que a gente deve utilizar micro-serviços. Então isso aí é um ponto interessante quando a gente vai colocar. Agora sim, vamos dizer assim, a gente vai falar sobre pontos, contextos que vale a pena utilizar um ou outro. Isso também, tudo que eu estou falando aqui também não é uma verdade absoluta, toda regra tem sua exceção, mas de forma geral a gente vai falar sobre isso. Então vamos lá galera, vamos pensar um pouco aqui. Quando utilizar um ou outro.

**[00:47]** Então aqui a gente tem um ponto assim bem interessante, quando eu devo utilizar micro-serviços ou sistemas monolíticos, vamos pensar o seguinte, quando eu estou iniciando um projeto, quando inicio um projeto, normalmente trabalhar com sistemas monolíticos é muito mais claro, normalmente vale muito mais a pena. Por que eu estou dizendo isso? Porque quando você está iniciando um projeto, raramente você vai fazer o que? Você já sabe tudo que tem nele, as coisas mudam, o cliente troca de ideia, às vezes o mercado muda rapidamente.

**[01:42]** Então se você estiver trabalhando, tentar começar com micro-serviços é muito complicado, você tem que ter um domínio muito claro daquilo que você vai fazer, você tem que ter uma certeza muito grande do mercado. Então isso aí é muito comum a gente iniciar com micro-serviços, obviamente tem empresas que já tem uma ideia de como o mercado está, como as coisas vão funcionar, tem muito dinheiro, então nesse caso esses caras podem começar com micro-serviços. Vou dar um exemplo aqui, vou dar um exemplo, Newbank, se eu não me engano o Newbank já começou com uma arquitetura baseada em micro-serviços, mas provavelmente a galera ali já dominava bem o que eles iam fazer, eles já escalaram times desde pequenininho, vamos dizer assim, então nesse nosso ponto eles começaram, eles já foram nessa pegada.

**[02:42]** Então novamente toda regra tem sua exceção, mas tome muito cuidado você que está começando a sua startup já iniciar com micro-serviços, toma cuidado, dá vontade, eu sei que nós desenvolvedores a gente tem aquela vontade de utilizar e fazer um monte de coisa, mas fique esperto. Outra coisa interessante, quando você quer escalar times, normalmente você vai trabalhar com micro-serviços, porque quanto mais times você tiver, com micro-serviços você vai poder separar esses times por micro-serviços ou coisas desse tipo. E eu vou dizer uma coisa para vocês galera, muitas vezes, em muitos lugares, em muitas empresas, elas vão realmente trabalhar com micro-serviços simplesmente pelo fato de que escalar o pessoal, escalar os times é mais simples do que você ter, imagina que você tem uma empresa com 1.200 programadores, a gente pega um mercado livre da vida, os caras tem 7 mil desenvolvedores e crescendo, eu acho que é difícil botar todo mundo no mesmo codebase, num sistema monolítico.

**[04:04]** Então nesse caso, é quase que inviável eventualmente, você trabalhar ali, então você separando em micro-serviços, você consegue pulverizar um pouco mais essas equipes e você consegue trabalhar ali de forma geral, legal? Outra coisa aqui interessante, quando você tem contextos bem definidos, ou áreas de negócio, eventualmente você pode trabalhar com micro-serviços, por que eu estou dizendo isso? Porque se você tem contextos bem definidos, esses contextos normalmente tem a sua própria linguagem ubíqua, tem as próprias necessidades, tem as próprias necessidades eventualmente tecnológicas, então nesse caso aí, eventualmente trabalhar com micro-serviços pode valer a pena sim.

**[05:04]** Agora, tem um ponto importante, quando você tem maturidade nos processos de entrega, como assim? Se você tem maturidade no processo de entrega, eu acho que sim, você está preparado para trabalhar com micro-serviços, mas o que acontece? A gente encontra hoje muitas e muitas empresas fazendo o que? No final das contas, elas não têm maturidade de criar uma esteira de CI, passar por um processo de teste, criar uma esteira de CD, configurar cluster, tem uma galera ali de plataforma que vai ajudar os próprios devs a trabalharem no dia a dia.

**[05:56]** Então, se a empresa não tiver essa preparação, ela definitivamente não deve trabalhar com micro-serviços, somente se você tiver. Se você tem um sistema monolítico e você tem dificuldades ainda para fazer deploy, se você tem dificuldades de rodar testes, se você tem dificuldades ali de ver vulnerabilidades de segurança, se você tem dificuldades de escalar, criar novas máquinas, tirar novas máquinas, fazer o processo de auto-scaling e coisas desse tipo, não chega nem perto de micro-serviços, porque você só vai multiplicar os seus problemas. Agora, se você tem isso aí, você pode sim trabalhar com arquitetura baseada em micro-serviços.

**[06:48]** Então, isso aí é um ponto importante, quando você tem maturidade nos processos de entrega. Outra coisa que é super importante aqui também, quando você tem maturidade técnica dos times, como assim Wesley? Aí você pode, obviamente, trabalhar com micro-serviços, e você deve estar falando assim Wesley, mas só quando eu vou iniciar um projeto, eu devo trabalhar com sistemas monolíticos, você vai ver que eu vou fazer uma separação aqui para a gente, vou até mudar aqui galera, vai ficar até mais fácil, senão vocês vão falar que eu estou puxando a corda aqui para os micro-serviços, então vou tirar aqui, vamos focar aqui só em micro-serviços, depois a gente foca somente aqui em sistemas monolíticos.

**[07:59]** E galera, se acostume, se você não tiver, entre aspas, essa teoria, sem dúvidas você vai fazer besteira na hora que você for trabalhar no dia a dia, sem dúvidas vai faltar fundamento. Micro-serviços, como eu disse, não é só sair criando um sisteminha ou outro. Outra coisa que quando eu devo, por exemplo, trabalhar com micro-serviços, quando eu tenho a necessidade de escala de apenas uma parte do meu sistema. Então aqui eu posso sim utilizar micro-serviços, como assim, todo mundo só vê o meu catálogo de produtos, o meu checkout, meu suporte, a minha área de busca está tranquila e se eu escalar essa parte, eu não preciso escalar todo o resto.

**[08:59]** Então sim, nesse caso, trabalhar com micro-serviços vai facilitar e além disso diminui o risco caso eu tenha que fazer o deploy, tudo pode cair aqui para mim. Então quando eu tenho a necessidade de escalar somente uma parte do meu sistema, sim, micro-serviços eles vão cair muito bem. Outra coisa interessante aqui para os micro-serviços que a gente pode trabalhar, quando eu preciso de tecnologias específicas em partes do meu sistema.

**[09:56]** A gente já falou disso, basicamente, nessa parte eu preciso de Gol, nessa parte é melhor para mim eu trabalhar com Kotlin, nessa parte é melhor eu trabalhar com .NET e coisas desse tipo e isso aí sim vai me ajudar bastante nessa parte com micro-serviços. Então perceba galera, trabalhar com micro-serviços tem diversas vantagens, dá para a gente ver aqui claramente, mas, obviamente, quanto maior o poder, maior a responsabilidade. Então quando você está trabalhando com micro-serviços, ao mesmo tempo, para você ter essas vantagens, você vai ter um preço que você vai ter que pagar e conforme a banda vai tocando você vai percebendo que não é tão simples utilizar toda essa arquitetura.

**[10:53]** Próximo vídeo vamos falar um pouquinho sobre os sistemas monolíticos.

---

← [Microsserviços vs Monolíticos](../m01-introducao/f324-m01-a03-microsservicos-vs-monoliticos.md) · [Quando utilizar sistemas monolíticos](../m01-introducao/f324-m01-a05-quando-utilizar-sistemas-monoliticos.md) →
