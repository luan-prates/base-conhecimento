---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Introdução"
aula: 5
titulo: "Quando utilizar sistemas monolíticos"
duracao: "06:55"
status: transcrita
conteudo_id: 9019
video_id: "372d738a-545a-4191-a3dc-5c361564f47d"
temas: []
---

# Quando utilizar sistemas monolíticos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Introdução](f324-m01-introducao.md)

← [Quando utilizar microsserviços](../m01-introducao/f324-m01-a04-quando-utilizar-microsservicos.md) · [Migração de monolitos para microsserviços](../m01-introducao/f324-m01-a06-migracao-de-monolitos-para-microsservicos.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou quando a gente pode, quando vale a pena a gente trabalhar com sistemas baseados em microserviços. Provavelmente a gente tem diversas, diversas outras razões, mas eu acho que essas aqui são razões bem claras e que normalmente todo mundo fala, vamos dizer assim, tá? Agora, quando a gente vai falar aqui quando devemos trabalhar com sistemas monolíticos e agora sim a gente vai naquela parada, né? POC, provas de conceito, né? Então aqui vai, é legal, né? Provas de conceito. Certo?

**[00:50]** projetos onde não conheço, não conhecemos todo o domínio, tá? E quando eu falo domínio aqui, eu falo, vamos dizer, em todas as áreas do sistema, todos os contextos, as coisas podem mudar rapidamente ali para mim, né? Isso eu não quero perder, né? Quero garantir uma governança clara sobre tecnologias, né? Por que eu estou dizendo isso se eu for trabalhar com um sistema monolítico que fala que aquela parada vai rodar em .NET, tudo em .NET e quando eu faço isso a minha parte de governança é muito mais tranquila, né?

**[01:42]** É muito mais tranquila, né? Governança, garantir não, vou colocar assim, governança mais, governança simplificada sobre as tecnologias que vão ser utilizadas. Eu tenho mais facilidade na contratação, eu tenho mais facilidade no treinamento dos devs. E o porquê que eu estou dizendo isso? Porque vamos imaginar, galera, eu tenho um dev júnior, o cara está começando agora, tem dois anos de experiência, tem um ano e meio de experiência, o que é mais fácil?

**[02:34]** O cara entrar num sistema monolítico onde ele tem aquele módulo e ele vai trabalhar em cima daquilo ou ele entrar num lugar onde a gente tem diversos sistemas e ele vai trabalhar em um deles e esse sistema ele vai ter que mandar mensagens assíncronas, ele vai ter que mandar mensagens síncronas, essas mensagens eventualmente podem vir via REST, via gRPC, via GraphQL. Então perceba a complicação que é você treinar um profissional, você trabalhando com sistemas monolíticos é mais simples, não adianta porque tudo está no mesmo código. Se você precisa de algo, você chama aquele objeto, você chama aquele serviço dentro do próprio sistema.

**[03:21]** Agora quando você vai trabalhar com sistemas baseados em microserviços, até para quem já tem anos e anos de experiência, às vezes acaba rebolando, então para quem está começando é mais complexo e para a empresa, quando você vai começar com um desenvolvedor e já tem que expor esse cara em todos esses conceitos, as coisas ficam ainda mais complicadas. Então nesse caso aqui, trabalhar com sistemas monolíticos é mais fácil até para o processo de contratação e no processo de treinamento desses DEVs, esses DEVs não precisam saber tanta coisa ao mesmo tempo para que ele consiga sair entregando o valor. Obviamente cada empresa tem, tem muita gente aqui que pode não concordar comigo, que trabalha em empresas grandes, que fala, olha, mas a gente vai de pouquinho em pouquinho, esse cara primeiro ele refatora, ele não precisa saber tudo isso, mas de uma forma ou de outra, tudo estando no mesmo lugar, fica muito mais simples.

**[04:27]** E novamente, sistemas monolíticos, tudo está no mesmo lugar. Tudo estando no mesmo lugar, tudo é mais simples. Então o sistema monolítico, nesse caso aqui, nos ajuda, não adianta dizer aqui para gente. Uma outra coisa aqui nos sistemas monolíticos, é que você vai ter o compartilhamento claro de LIBS, de bibliotecas, ou seja, você tem um Shared Kernel, vamos dizer assim, eu posso colocar Shared Kernel, e isso aqui, ele vai ser mantido dentro do mesmo Codebase.

**[05:26]** Se você quiser compartilhar LIBS quando você está trabalhando com micro serviços, o que que vai acontecer? É um pouco mais complexo, por quê? Porque você vai ter um repositório, onde você vai ter essa LIB, e daí, todos os micro serviços, a galera vai fazer o clone dessa parada. Aí se você alterar essa biblioteca, manter a compatibilidade dessa parada vai ser muito complicada, porque você pode sair quebrando os outros micro serviços. Agora, se você está dentro do mesmo sistema monolítico, é mais maleável você fazer essas modificações, porque você já vê claramente aonde quebra, porque você começa a ter uma visão geral ali do sistema. Já no caso de sistemas de micro serviços, isso acaba sendo extremamente complexo, então quando você vai compartilhar claramente LIBS, você compartilhando dentro do mesmo sistema, isso aí fica muito mais claro.

**[06:21]** Legal? Então, galera, o grande ponto é trabalhar com os dois caras ali, tanto com sistemas monolíticos quanto com micro serviços. Na real, tudo tem sua vantagem, tudo tem sua desvantagem, não existe, eu não gosto nem de falar, porque já está até manjado, mas a história da bala de prata, não existe bala de prata, mas o grande ponto é você ter clareza sobre quando usar uma coisa, quando você utilizar outra coisa. Beleza? Um grande abraço e até o nosso próximo vídeo.

---

← [Quando utilizar microsserviços](../m01-introducao/f324-m01-a04-quando-utilizar-microsservicos.md) · [Migração de monolitos para microsserviços](../m01-introducao/f324-m01-a06-migracao-de-monolitos-para-microsservicos.md) →
