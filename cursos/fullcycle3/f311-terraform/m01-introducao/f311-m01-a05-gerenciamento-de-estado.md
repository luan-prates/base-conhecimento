---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Introdução"
aula: 5
titulo: "Gerenciamento de estado"
duracao: "04:41"
status: transcrita
conteudo_id: 7289
video_id: "f6767644-ca15-4045-b7c6-26c82e224a22"
temas: []
---

# Gerenciamento de estado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Introdução](f311-m01-introducao.md)

← [Terraform vs Ansible](../m01-introducao/f311-m01-a04-terraform-vs-ansible.md) · [Tour pelo Terraform.io](../m02-conceitos-basicos-na-pratica/f311-m02-a01-tour-pelo-terraform-io.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, agora eu quero falar, antes de a gente começar a ver as coisas de uma forma mais prática, sobre como o Terraform consegue entender todo esse processo e consegue garantir toda essa indepotência. Isso é super importante e a melhor forma para você entender isso é sobre o gerenciamento de estado. Vamos imaginar o seguinte, quando eu vou provisionar uma infraestrutura utilizando o Terraform, o que vai acontecer aí no final das contas? Tudo que ele fizer, ele vai anotar passo a passo. Eu fiz isso, o resultado foi isso, o IP final daquela máquina que eu gerei é essa, com essa configuração, com essa chave que ela está usando e tudo mais. E não tem nada de errado com isso, ele anota todo esse estado e quando você precisa fazer alguma alteração em todo esse sistema, ele vai comparar o que ele tem com o que você quer fazer. E o mais interessante é que, eventualmente, nem tudo que você quer fazer, vai fazer com que ele consiga alterar. Às vezes, para ele alterar o estado de algo, ele tem que destruir aquele elemento e criar novamente. Então, por isso que é tão importante quando você está trabalhando com o Terraform, você vai ver o plano de ação que ele vai realizar.

**[01:18]** Wesley, mas como é que funciona essa história de estado? Vamos fazer o seguinte, vamos imaginar que eu estou assumindo uma máquina EC2, por exemplo. Na hora que eu suba essa máquina, o Terraform vai anotar tudo no arquivo. Esse arquivo tem o estado de tudo que aconteceu. Quando você pede para fazer uma alteração em qualquer coisa desse tipo, ele vai fazer essa comparação. Mas uma coisa que é importante você saber, se você não tem o estado atual do que o Terraform tem, do que o Terraform vai fazer, o Terraform não sabe da existência da sua infra naquele momento. Ele não consegue adivinhar, então ele não vai conseguir trabalhar da melhor forma, ele vai querer começar a criar tudo do zero. Então já deu pra você perceber que esse arquivo, vamos dizer assim, que contém o estado de tudo que o Terraform já fez, ele é uma das coisas mais importantes para você conseguir trabalhar. Esse arquivo de state, se o Terraform não tiver, é como se ele estivesse em um voo cego, você pediu pra ele fazer, ele vai começar a fazer tudo do zero. E é por isso que esse arquivo é um dos arquivos principais de quando você está trabalhando com o Terraform.

**[02:30]** Você não pode perder por nada esse arquivo, porque esse arquivo é o arquivo que no final das contas descreve tudo que aconteceu e qual o estado atual da sua infraestrutura. E daí você já deve estar torcendo o nariz, poxa vida Wesley, ok, mas e se eu quiser trabalhar com o Terraform em equipe? Aquele cara fazer uma alteração, outro cara fazer uma alteração, todo mundo tem que ter a cópia desse arquivo? Sim! Mas e se os arquivos não tiverem atualizados? Vai dar ruim! E é por isso que o Terraform permite que você trabalhe com esse arquivo de forma online. Vamos imaginar que eu pego esse arquivo e coloco num bucket S3 e toda vez que eu precisar fazer alguma modificação ali na minha infraestrutura, o Terraform vai consultar esse arquivo no bucket, vai ver o que ele tem, vai fazer as alterações e vai alterar o que ele fez nesse bucket da S3.

**[03:29]** Então a todo momento não tem como você perder esse arquivo e esse arquivo ele sempre vai manter a última versão das coisas que a gente está fazendo. Então saiba que uma das coisas que você já vai ter que ficar de olho quando a gente começar a trabalhar aqui com o Terraform vai ser esse state. Sem o state basicamente você não consegue fazer nada, é como se cada vez você tivesse recriando tudo do zero. O resumo da ópera é, se eu criar uma infraestrutura absurda de um banco com Terraform e eu perder o state, é como se eu não soubesse mais nada como está o estado atual da minha infraestrutura. Então isso aí é um ponto super, mais super importante. Maravilha? Mas Wesley eu tô cansado, eu quero ver algo mais prático, você só está falando aí por cinco vídeos. Galera é importante eu falar esses assuntos que eu queria trazer aqui pra você, mas o que eu vou te dizer agora é o seguinte, no nosso próximo vídeo a gente vai começar a ver coisas mais práticas, você vai começar a entender melhor sobre como que funciona toda essa dinâmica do Terraform.

**[04:36]** Fechou? Então um grande abraço pra você e até o nosso próximo vídeo.

---

← [Terraform vs Ansible](../m01-introducao/f311-m01-a04-terraform-vs-ansible.md) · [Tour pelo Terraform.io](../m02-conceitos-basicos-na-pratica/f311-m02-a01-tour-pelo-terraform-io.md) →
