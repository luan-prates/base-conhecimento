---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "PRs e Code Review"
aula: 1
titulo: "Protegendo branches"
duracao: "05:10"
status: transcrita
conteudo_id: 6763
video_id: "9354b9e1-ae4d-4985-a268-41d83cf5e0f6"
temas: []
---

# Protegendo branches

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [PRs e Code Review](f303-m04-prs-e-code-review.md)

← [Adicionando outro email na chave](../m03-assinatura-de-commits/f303-m03-a03-adicionando-outro-email-na-chave.md) · [Sobre proteção de branches e organizações](../m04-prs-e-code-review/f303-m04-a02-sobre-protecao-de-branches-e-organizacoes.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Neste capítulo agora a gente vai falar de algumas boas práticas que você tem que ficar ligado na hora que você for configurar o seu repositório Git, para o seu time trabalhar de uma forma mais confortável e com mais segurança em relação a não comitar diretamente no master, não comitar diretamente no develop, sempre trabalhar com pull requests e coisas desse tipo. E por conta disso nós vamos fazer algumas configurações básicas agora aqui no nosso branch para você ficar esperto, vamos dizer assim. Então vamos lá, nesse momento aqui eu só tenho o meu branch main, então o que eu vou fazer, eu vou criar meu branch develop, então vou dar um git checkout-b develop, git push origin develop, somente para ele criar aqui o meu novo branch aqui. Maravilha, subiu, então tá aqui os meus dois branch, main e develop. Agora por incrível que pareça o nosso branch main, ele não vai ser mais nosso branch main, ele vai ser um branch que a gente vai utilizar como base para saber o que está ali, é o que está rodando em produção. E o branch que a gente vai utilizar como base no dia a dia para comitar, botar tudo aquilo, conforme a gente falou ali em relação à parte do GitFlow, a gente vai utilizar o develop. Então o que nós vamos fazer agora aqui?

**[01:32]** A gente vai chegar aqui no branch settings, dentro do seu repositório e você vai ver aqui uma opção chamado branch. Quando clicar aqui em branch, você vai ver que a primeira coisa que nós vamos ter a oportunidade de fazer é falar o seguinte, qual que é o seu branch base aqui no final das contas? E aqui está o main, a gente vai mudar esse cara aqui para develop, eu vou dar um update, então a partir de agora o meu branch padrão vai ser o develop, então para garantir que essas paradas não vão diretamente para o nosso master, legal? Agora uma outra coisa importante é a parte de proteção aqui pra gente, então o que vai acontecer aqui em relação a essa parte de proteção? Eu vou adicionar uma nova regra, e nessa parte de regras eu vou poder colocar o nome dos branches que eu quero trabalhar com determinadas proteções, e aqui a gente consegue trabalhar até mesmo com padrões, então por exemplo, se eu colocar assim feature barra asterisco, ele vai pegar todos os branches que seguem esse padrão e etc, mas nesse caso eu quero colocar aqui o branch main, e eu vou falar que nesse momento, isso inclui para administradores, e eu quero restringir o push para alguns grupos ou pessoas, e somente essas pessoas que eu colocar aqui, vão ter permissão de dar um push diretamente nesse cara, fora isso, esses caras não vão ter permissão, eu não estou colocando ninguém, uma outra

**[03:15]** coisa que eu posso colocar aqui, nesse caso também, é a parte de exigir que os meus comitês sejam assinados, eu não vou selecionar aqui agora isso, mas saiba que a gente pode trabalhar dessa forma aqui, eu exijo que os meus comitês sejam assinados, se não forem assinados a gente não vai receber essas paradas aqui, e por enquanto, a gente vai voltar aqui futuramente, principalmente nessas duas opções aqui, mas por enquanto nós vamos deixar dessa forma, aqui eu quero permitir que qualquer usuário que queira dar um push, mas você vai ter que dar um tipo de push com force, para ele puxar de qualquer forma os dados, no nosso caso não vai ser assim, eu vou fazer esses dois caras aqui, tanto para o nosso branch main, quanto para o nosso branch develop, aqui para a gente, então eu vou colocar esses dois caras aqui, legal?

**[04:28]** Maravilha, então esses meus branches agora eles estão trabalhados de forma, vamos dizer, protegidas, e a nossa ideia aqui é não fazer com que eu tenha que ficar me preocupando com alguém dando um comitê direto no master ou no main, ou um comitê direto no develop, a nossa ideia é sempre trabalhar com pull request, que é o que a gente vai fazer e entender bem no nosso próximo vídeo, então vamos lá!

---

← [Adicionando outro email na chave](../m03-assinatura-de-commits/f303-m03-a03-adicionando-outro-email-na-chave.md) · [Sobre proteção de branches e organizações](../m04-prs-e-code-review/f303-m04-a02-sobre-protecao-de-branches-e-organizacoes.md) →
