---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Introdução"
aula: 10
titulo: "Quando usar e não usar"
duracao: "10:38"
status: transcrita
conteudo_id: 14883
video_id: "c9421276-8cce-47bb-81da-0b9aeeba23e5"
temas: []
---

# Quando usar e não usar

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Introdução](f410-m02-introducao.md)

← [Leis e Padrões](../m02-introducao/f410-m02-a09-leis-e-padroes.md) · [Resumo do capítulo](../m02-introducao/f410-m02-a11-resumo-do-capitulo.md) →

## Transcrição

**[00:00]** pessoal, pra gente concluir essa parte vamos dizer aqui, mais teórica pra falar sobre test driven development aqui eu vou separar em duas partes, eu vou fazer uma venda pra vocês, dizendo o ganho que você tem com o TDD mas por outro lado, eu quero trazer pra você também, quando na minha opinião, você não deve usar TDD, fechou? então, vamos nessa galera seguinte, você não deve usar TDD. Fechou? Então, vamos nessa, galera. Seguinte, refatoração contínua. Isso aí é um ganho real, galera. Raramente você vê um software sendo refatorado o tempo inteiro. E aqui, com o TDD, você refatora o código o tempo todo. Então, o seu código, ele tende a ter ótima qualidade o tempo todo, porque toda hora você tá deixando ele melhor, né? E ainda você não tem medo de refatorar, porque os testes continuam passando, tá?

**[00:53]** Outra coisa, pequenos passos de feedback rápido. Basicamente é isso. Eu fiz aquele pedaço, funcionou, rodou o teste, já era. Vou pro próximo passo. Entendeu? Ou seja, eu tenho, né, quando eu pego o jeito ali, eu tenho uma cadência clara eu vou matar esse teste, vou matar esse teste, vou matar esse teste eu vejo que o pessoal da nossa equipe aqui inclusive é o cara não fica pensando em feature ele fala assim, cara, tem mais quatro testes que eu tenho que implementar e o software vai ficar pronto olha a mentalidade como mudou. O cara não tá pensando no que ele tem que entregar. Ele tá pensando nos testes que ele precisa implementar, porque nos testes tem o quê? A feature que vai ser implementada. Olha só que interessante como é que é uma mudança de mentalidade, inclusive, tá?

**[01:42]** Documentação viva. O que tá no seu teste é o requisito do sistema. Basicamente é isso. Se o teste falhou, não tá passando, tá com bug ou o requisito mudou. Tá? Basicamente é isso. E a gente tem coragem pra mudar. Né? A pior coisa do mundo é você fazer um software, saber que ele tá uma bagunça e você ter medo de mudar porque você vai achar que ele vai aparecer um bug. Se você tá rodando, tem os requisitos claros, criou os testes, você não precisa ter medo de mudar porque se os testes, se você mudar e os testes continuarem passando, você tem ali muita tranquilidade pra botar essa parada em produção. Legal? Agora, vem a grande questão aí e que todo mundo acaba perguntando, tá?

**[02:28]** E eu vou trazer aqui a minha opinião. E, novamente, acredito que muitos compartilham também dessa minha opinião. E aí, vai depender o que você acha, tá? Mas quando, na minha opinião, você não deve usar TDD? Quando você vai fazer um desenvolvimento exploratório. O que que significa? Eu vou desenvolver algo pra eu aprender ou pra testar, sentir um comportamento de algo que eu nem sei se eu vou usar, se eu tô querendo verificar se há uma possibilidade técnica, de tecnologia para eu conseguir realizar uma tarefa.

**[03:14]** Eu vou dar um exemplo para vocês, pessoal. Eu já trabalhei nos projetos muito loucos. E alguns desses projetos, na época, a primeira parte da nossa proposta era ver se era possível tecnicamente entregar aquele projeto. Por quê? Porque aqueles projetos, eles usavam tecnologias que não existiam na época. Então, teríamos que criar uma tecnologia, importar hardware, fazer um monte de coisa. E aí, nesse momento, o que eu vou fazer? Eu vou criar um teste? Cara, eu quero ver se o negócio está funcionando, se é possível esse negócio trabalhar. Eu estou aprendendo, eu não sei nem os métodos que aquela SDK tem para mim. Então, eu não vou sair criando teste para isso, porque esse negócio, inclusive, nem vai para a produção.

**[04:04]** Entendeu? Então, eu acho que aí é um ponto que não tem que ter teste. Eu vou dar um exemplo muito simples, tá? Imagina que você tá aprendendo computação visual, vai usar aquela biblioteca OpenCV, você tá aprendendo ela ainda e etc. E eu vou criar um software pra eu brincar ali. Cara, você vai sair criando teste, cara. Você nem sabe se você vai conseguir desenvolver aquilo você nem sabe se aquela ferramenta vai te atender eu não saio criando testes nesse caso, principalmente TDD, dependendo do desenvolvimento exploratório que eu vou fazer alguns testes eu crio, mas muito mais pra amarrar algumas regras pra eu não ter medo tá, de algumas alterações que eu fiz. Mas criar o teste antes, às vezes não faz nem sentido, porque não tem requisito naquele momento.

**[04:56]** O meu requisito naquele momento é ver se funciona, se o negócio bota, se o negócio funciona, entendeu? Se aquele driver é compatível, sacou? Então, nesses tipos muito exploratórios, eu não trabalho com TDD especificamente. Muitas vezes eu cubro de testes depois, somente para eu conseguir amarrar. Mas eu, Wesley, não uso TDD nesse tipo de coisa. Outra coisa, protótipos e provas de conceitos, tá? Talvez gere um overhead que não se justifique. Vou dar um exemplo pra você. Imagina que o seu chefe, ele chegou e falou assim, cara, eu precisava de um cadastro de usuário, tá? E ele é um crude, simples, que eu só vou utilizar pra uma apresentação amanhã, aquela empresa, só pra pessoa ter uma ideia de como vai ficar.

**[05:51]** Regras de negócio, essas coisas, cara, vai mudar tudo porque a gente não tem nem muita especificação do cara. Mas eu preciso de um negocinho rodando. Ou eu preciso que você faça aquele script ali pra mim, pelo menos pra eu ter algumas noções de alguma coisa. Cara, pensa só, você vai fazer um projeto hoje, às vezes em cima da hora, que o seu chefe ou alguém vai utilizar amanhã e provavelmente vai jogar fora. Você mais queria pra mostrar se era possível fazer alguma coisa. Cara, eu não trabalho com TDD, porque tem um overhead de criar o teste antes e criar o teste antes, querendo ou não você fica parado no trânsito antes de sair programando que vai fazer o que?

**[06:37]** que ao longo do tempo isso se pague mas nesse caso ao longo do tempo não vai se pagar porque o projeto que você escreveu hoje vai morrer dois dias depois tá? então se você tem um projeto, um protótipo algo que tem uma data de validade clara e essa data de validade é muito curta, cara eu não vejo porque fazer TDD conheço pessoas que vêm e respeito, tá? Tenho nenhum problema com isso. Eu, Wesley, eu não faço, tá? E outra coisa também que eu não começo a trabalhar com TDD é quando o desenvolvimento é caótico, empírico, com requisitos altamente voláteis e poucos claros.

**[07:28]** Eu acho que eu já passei por muitos projetos desse tipo. O cliente não sabia mais ou menos o que ele queria, mas o cara estava pagando, ele não se importava de ver algumas provas de conceito, você mostrava um jeito e ele falava, ah, muda isso aqui. Daí você mudava. Daí ele falava assim, olha, tá vendo esse relatório aqui? Não soma mais esses números, bota mais esses dois. Então você sabe que o próprio cliente, a própria empresa, tá mudando aquilo toda hora. O requisito ainda não existe se você perceber. Existe uma ideia daquele requisito. E como isso vai mudar tanto, e provavelmente vai mudar tanto, eu acho que, nesse caso, começar por requisito que muda toda hora não vale a pena.

**[08:24]** Tá? Em algum momento o requisito vai ficar mais claro? Vai. Cara, cobre com teste e continua com TDD a partir dali. Mas, enquanto a coisa estiver muito bagunçada, muito bagunçada mesmo, eu não vejo justificativa em criar um teste agora, fazer toda uma estrutura, aquela checklist de todos os requisitos, tá? Pra quando você estiver na metade dela, nenhum mais daqueles requisitos existem, por exemplo. Então, nesse caso, eu acho que não vale a pena utilizar. Mas, novamente, galera, é bom senso. Depende da empresa que você trabalha, depende do nível de maturidade, depende dos tipos de cliente que você atende, depende da urgência dos projetos que você tem.

**[09:12]** Então, o que eu mais tento trazer aqui, galera, não é colocar uma regra e falar, use TDD que ele vai resolver todos os seus problemas. Não vai, às vezes ele pode trazer problemas. Mas o que eu acho é que num fluxo normal de desenvolvimento onde você tem que saber o que você vai ter que fazer no software, cara, TDD é altamente recomendável. E eu não sei qual é o momento que você tá vivendo a sua carreira agora, eu não sei a empresa que você tá trabalhando, eu não sei se as coisas lá são muito voláteis ou não, tá? Independente disso, aprenda. Faça os testes, crie provas de conceito. Se você não conseguir aprender na empresa ou não conseguir implementar na empresa, crie você um projeto pra fazer. Não deixe a empresa que você trabalha, tá? Moldar o que você vai aprender ou não.

**[10:02]** A responsabilidade de aprender algo novo é sua, não é da empresa, ok? Empresas passam, pessoas ficam. Então, vamos nessa, galera. Então, tá aqui minha opinião. Pode ser a não tão popular do mundo, mas eu não acho que TDD deva ser utilizado pra todas as situações. Fechou? E pessoal, eu acho que é isso. Vamos, acho que TDD deva ser utilizado pra todas as situações, fechou? E pessoal, eu acho que é isso, vamos acho que botar a mão na massa e um pouquinho de prática aí pra ver como é que tudo isso acaba funcionando, vamos nessa? Abraço!

---

← [Leis e Padrões](../m02-introducao/f410-m02-a09-leis-e-padroes.md) · [Resumo do capítulo](../m02-introducao/f410-m02-a11-resumo-do-capitulo.md) →
