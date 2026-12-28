---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "Assinatura de commits"
aula: 1
titulo: "Entendendo sobre assinaturas"
duracao: "06:09"
status: transcrita
conteudo_id: 6762
video_id: "f426a8b1-c98e-4628-9f38-bac4dfc77470"
temas: []
---

# Entendendo sobre assinaturas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [Assinatura de commits](f303-m03-assinatura-de-commits.md)

← [Mão na massa](../m02-iniciando-com-gitflow/f303-m02-a03-mao-na-massa.md) · [Gerando chave gpg e assinando commits](../m03-assinatura-de-commits/f303-m03-a02-gerando-chave-gpg-e-assinando-commits.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? E agora a gente vai entrar em um assunto bem importante, tá? Antes mesmo de a gente fazer qualquer organização no nosso repositório. E isso eu gostaria de te explicar muito bem, porque é referente a parte de segurança em quem está trabalhando no projeto, legal? Como assim segurança, Wesley? A parada é a seguinte, pessoal. Eu acredito que em algum momento você já configurou o seu git, tá? E na hora que você vai configurar seu git, você normalmente dá um comando ali, né? git config --global user.name e você coloca o seu nome, user.email e você coloca o seu email.

**[00:48]** Então, basicamente, ali você coloca um nome que você quiser e o email que você quiser. Então, o que acontece? Vamos imaginar que dentro do seu projeto alguém muda as credenciais dele e coloca as suas credenciais e faz o commit e faz o pull request e todo mundo está pensando que é você que está contribuindo e não essa outra pessoa. Ou até mesmo se você estiver participando de um projeto open source. Vamos imaginar que você está participando de um projeto, alguém muda as credenciais e quer se passar por você. Ou, eventualmente, você estava usando o computador de um amigo seu, esqueceu de configurar e daí, de repente, você mandou os dados do seu commit com os dados de outra pessoa.

**[01:43]** Então, por questões desse tipo, a forma mais segura de você conseguir se prevenir quanto a esses tipos de coisa é conseguir fazer a assinatura digital, vamos dizer, do seu commit. Então, dessa forma, você garante que os commits que você está fazendo, eles são assinados. E é por isso que eu quero te mostrar agora como que você faz para configurar a sua conta, o seu computador, a sua conta do GitHub, para que os seus commits sejam assinados automaticamente, sem dor de cabeça e garantir muito mais a segurança nos projetos. Inclusive, eu recomendo que você fale para a galera que está trabalhando no seu time e também trabalhar apenas com pull requests, com commits, etc, com assinatura.

**[02:43]** Então, se você está trabalhando num projeto mais sério, bora trabalhar com assinatura nesses commits. E como que você faz para assinar? A parada é a seguinte, pessoal. Você vai ter que trabalhar basicamente com uma chave pública e uma chave privada e, baseado nisso, o que vai acontecer todas as vezes que você fizer o commit e você tiver, basicamente, a sua chave, você vai conseguir fazer a assinatura. E todas as vezes que você, basicamente, subir um commit para o seu GitHub, o GitHub vai ter ali uma sua chave, a sua chave pública, e ele vai bater com a chave que foi assinado o commit e, se estiver tudo ok, ele vai permitir.

**[03:35]** Como que funciona isso, Wesley? Basicamente, a parada é a seguinte, existe um projeto chamado OpenGP e esse projeto, a ideia dele foi conseguir, inclusive, fazer assinaturas e criptografia de e-mails, etc. E, basicamente, baseado nesse projeto, foi criada uma ferramenta chamada de GPG, que significa GNU Privacy Guard. E, baseada nessa ferramenta, que é gigantesca, você consegue fazer muita coisa. Uma dessas coisas que você consegue fazer é gerar essas benditas chaves para que você consiga fazer o processo de assinatura.

**[04:23]** Então, o que você tem que fazer? Primeiramente, eu estou partindo do princípio que você está utilizando agora o WSL2 para o Windows. Então, se você estiver fazendo isso, você já tem o Git instalado e, normalmente, você já tem ali o GPG instalado também. Então, se você não tiver, dá aí um apt-get install gpg, ou até mesmo gpg2, mas, de forma geral, você faz isso, você está instalado e trabalha. Maravilha! Se você estiver usando o Mac, normalmente, no Git, isso já vem instalado, mas você pode dar um brew install gpg e ele vai instalar essa parada aí para você.

**[05:10]** Maravilha! Então, essa aqui é a nossa ideia principal para você conseguir trabalhar. Se você estiver usando o Windows, existe um camarada chamado que é gpg4windows. Se eu não me engano, gpg4windows. Coloca gpg4windows, basicamente, o site é gpg4win.org. Então, você instala o gpg para o Windows também, para você conseguir trabalhar com esse camarada. Beleza? Wesley, como que eu trabalho com esse processo? Então, vamos lá e eu vou fazer passo a passo com você, agora, essa parada. Então, bora lá para o nosso próximo vídeo, para esse aqui não ficar muito grande, e a gente vai fazer passo a passo esse processo.

---

← [Mão na massa](../m02-iniciando-com-gitflow/f303-m02-a03-mao-na-massa.md) · [Gerando chave gpg e assinando commits](../m03-assinatura-de-commits/f303-m03-a02-gerando-chave-gpg-e-assinando-commits.md) →
