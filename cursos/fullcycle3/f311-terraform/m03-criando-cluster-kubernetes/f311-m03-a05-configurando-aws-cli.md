---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Criando cluster Kubernetes"
aula: 5
titulo: "Configurando AWS CLI"
duracao: "04:19"
status: transcrita
conteudo_id: 7304
video_id: "5e5fca34-7c5b-4249-a52d-8595faa0ace1"
temas: []
---

# Configurando AWS CLI

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Criando cluster Kubernetes](f311-m03-criando-cluster-kubernetes.md)

← [Criando user admin na AWS](../m03-criando-cluster-kubernetes/f311-m03-a04-criando-user-admin-na-aws.md) · [Criando VPC](../m03-criando-cluster-kubernetes/f311-m03-a06-criando-vpc.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior a gente criou o nosso usuário admin, a gente pegou as credenciais, mas agora a gente vai precisar fazer mais algumas coisinhas aqui para deixar o nosso ambiente super setado aqui na AWS. Legal? O que a gente vai fazer? A gente vai precisar baixar o AWS CLI, que é o Command Line Interface. Então, vou digitar aqui no Google AWS CLI, você vai baixar esse cara aqui e ele vai mostrar como que você faz a instalação. De forma geral, a instalação é bem simples. Ele tem aqui a opção para você baixar para Windows, baixar para Mac, baixar para Linux. Se você baixar tanto para o Mac quanto para o Windows, é instalador. No Linux, se não me engano, você é instalador também. Você consegue clicar aqui para Linux, ele mostra todos os passos certinhos que você vai utilizar para trabalhar. Tem até para Docker, se você não quiser instalar, você usa, provavelmente ele deve rodar ali dentro de um container Docker na sua máquina. Então, basicamente aqui tem as instalações que você vai precisar fazer para seguir. Galera, assim, na boa, é bem simples fazer isso. Se eu não me engano, inclusive para Mac você pode instalar usando o Homebrew, que você pode fazer também para você conseguir trabalhar. Então, assim, instale essa parada, o instalador. Mas Wesley, você só veio falar aqui para eu instalar o instalador, o que mais que você precisa fazer e etc. Seguinte, uma das coisas aqui, quando

**[01:41]** você vai instalar esse camarada, vai ser o seguinte, você vai ter que configurar ele e é nessa parte aqui que você tem que tomar mais a atenção. Então, vamos lá. Eu vou fazer a configuração aqui do zero para você, somente para não ter erro e para dizer que eu estou cumprindo a tabela aqui com vocês. Eu acredito que muitos de vocês já devam ter feito isso em algum momento aí da sua carreira. Então, o que acontece? Quando você digitar AWS aqui no seu terminal, partindo do princípio que você já fez a instalação do instalador, o que vai acontecer? Existe um comando aqui que significa que é AWS configure, legal? Esse AWS configure, ele vai falar, passa suas credenciais e eu vou passar. Então, vou pegar o meu access key, que eu copiei lá aquela hora, vou pegar a minha secret key, que eu peguei aquela hora e maravilha. E aqui ele vai falar qual que é a sua região padrão que você quer trabalhar. Eu coloquei, vou deixar aqui o us-1, vou deixar aqui tudo em branco e prontinho, está feita essa configuração, legal?

**[02:51]** Wesley, aonde que ele guarda essa parada? Se você acessar, ele tem uma pasta oculta aqui, e se você olhar aqui, tem um arquivo config. Nesse config, você vai ver que ele mostra as configuração padrão, que é a minha região e se eu olhar aqui, eu acho que é credentials, ele tem um default aqui pra mim, onde ele guarda essa minha chave. É basicamente isso que o configure, ele acaba fazendo aqui pra gente, legal? E uma vez que eu consegui fazer isso, basicamente o que vai acontecer é que quando nós formos trabalhar com terraform, o terraform vai saber que a gente vai estar trabalhando com AWS, legal? Com a AWS CLI, ele vai conseguir ler essas variáveis e vai conseguir executar no nosso ambiente, lá na AWS, o que a gente passar aqui nos nossos arquivos, nos nossos manifestos aqui, vamos dizer assim, do terraform.

**[03:54]** Então essa que é a grande pegada que você tem que fazer. Então instala aí a AWS CLI, legal? Faz as configurações aí das suas credenciais e manda ver galera, porque a gente já está chegando perto de a gente conseguir trabalhar aí com terraform. Fechou? Então um grande abraço e até o nosso próximo vídeo.

---

← [Criando user admin na AWS](../m03-criando-cluster-kubernetes/f311-m03-a04-criando-user-admin-na-aws.md) · [Criando VPC](../m03-criando-cluster-kubernetes/f311-m03-a06-criando-vpc.md) →
