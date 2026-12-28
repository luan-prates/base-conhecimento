---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "Assinatura de commits"
aula: 3
titulo: "Adicionando outro email na chave"
duracao: "03:31"
status: transcrita
conteudo_id: 6760
video_id: "f2446dc2-11b1-49a7-ad59-05977be0adbe"
temas: []
---

# Adicionando outro email na chave

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [Assinatura de commits](f303-m03-assinatura-de-commits.md)

← [Gerando chave gpg e assinando commits](../m03-assinatura-de-commits/f303-m03-a02-gerando-chave-gpg-e-assinando-commits.md) · [Protegendo branches](../m04-prs-e-code-review/f303-m04-a01-protegendo-branches.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Agora que você já deve ter aí assinado a sua chave, gerado sua chave para assinar seus commits, existem algumas situações que você pode querer, por exemplo, gerar uma chave e adicionar mais e-mails, mais do que um contato dentro ali da sua chave e isso é totalmente possível você fazer. Como que dá pra fazer isso? Você vai editar ali a sua chave gpg e daí baseado nisso o que você vai fazer? Você vai adicionar mais um cara. Então vamos fazer isso aqui juntos pra você se ligar. Então eu vou pegar aquele meu listkeys para eu pegar o código da minha chave que é esse aqui. E agora eu vou rodar o seguinte comando gpg --edit que eu vou passar o código UID da minha aqui. Vou dar um enter e ele vai abrir um mini terminalzinho aqui se você perceber. E agora o que você vai fazer? Você vai colocar add UID, legal? Então com isso a gente vai poder adicionar mais um cara aqui. Vou dar um enter e ele vai falar qual é o real name que você vai usar. Aqui eu posso escolher um outro real name. Nesse caso aqui eu vou colocar Wesley Williams, por exemplo, novamente. Ele vai falar qual é o e-mail vou colocar Wesley arroba schoolofnet.com, por exemplo. Vou dar um enter comando, vou dar vazio e ele vai falar que é esse cara mesmo é vou colocar um O de ok, igualzinho quando a gente criou pela primeira vez. E ele adicionou aqui

**[01:43]** para mim. Então ele está falando que o primeiro cara aqui, o ID1 da minha chave, é esse cara aqui com esse e-mail. E o meu ID2 é esse cara aqui, mas ainda ele está aqui como desconhecido. E ele não está aqui nesse nosso caso como é confiável. Então o que eu vou fazer? Eu vou colocar aqui o ID2 e você vai perceber agora que eu selecionei esse cara aqui pra mim. E agora que eu selecionei, esse aqui está como padrão, vamos dizer, entre aspas. Eu vou digitar trust para ele confiar e ele vai falar o seguinte, o quanto você confia é que você quer deixar esse cara confiável. Eu vou colocar o número 5 que eu que eu trust ultimately, ou seja, eu super confio.

**[02:39]** E agora eu vou colocar o número 5 e ele vai falar que você realmente quer confiar nessa chave? Eu vou falar sim, sim, vou salvar, vou salvar não, vou colocar um yes. E agora o que eu vou fazer? Eu vou dar um save. E prontinho, quando eu der um save, agora eu tenho esses dois caras aqui por padrão colocados aqui na minha chave. Beleza? Então isso aqui caso você queira, por algum motivo, adicionar mais caras aí pra poder assinar sua chave baseado nesse e-mail. Maravilha! Então era isso que eu queria passar. Pessoal, espero que você tenha gostado e espero que a partir de agora você comece a assinar os seus comércios.

---

← [Gerando chave gpg e assinando commits](../m03-assinatura-de-commits/f303-m03-a02-gerando-chave-gpg-e-assinando-commits.md) · [Protegendo branches](../m04-prs-e-code-review/f303-m04-a01-protegendo-branches.md) →
