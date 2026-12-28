---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Criando cluster Kubernetes"
aula: 4
titulo: "Criando user admin na AWS"
duracao: "08:10"
status: transcrita
conteudo_id: 7303
video_id: "17dc0cd7-923e-4fa5-94bb-e2e667b7fc82"
temas: []
---

# Criando user admin na AWS

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Criando cluster Kubernetes](f311-m03-criando-cluster-kubernetes.md)

← [Entendendo conceitos no console da AWS](../m03-criando-cluster-kubernetes/f311-m03-a03-entendendo-conceitos-no-console-da-aws.md) · [Configurando AWS CLI](../m03-criando-cluster-kubernetes/f311-m03-a05-configurando-aws-cli.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que você já tá craque com rede, você já sabe tudo de rede Brincadeira, mas espero que você tenha entendido a ideia básica no vídeo anterior A gente vai começar a preparar o nosso ambiente para a gente conseguir trabalhar com o Terraform e a AWS Um ponto importante que você tem que entender é que toda vez que a gente cria uma conta na AWS A AWS tem um conceito de conta root A conta root é que ela tem acesso a 100% tudo, tudo, tudo, tudo E não é bom necessariamente a gente trabalhar com essa conta root Normalmente a gente cria uma outra conta, a gente pode até dar uma permissão de administração Ou acesso a quase que tudo ali, mas pelo menos você não tá deixando a conta root ali exposta Ou qualquer coisa desse tipo Então o que eu vou fazer, e o que eu tô esperando nesse momento aqui de você Que você já tenha criado a sua conta na AWS É bem simples criar, entra ali no aws.amazon.com Pra você conseguir ter acesso ali a conta E agora o que a gente vai fazer?

**[01:15]** Só pra você saber, aws.amazon.com Você vai poder criar a conta aqui, se você não tiver, você clica e ele cria a sua conta E não tem muito segredo não, é entrar com dados cadastrais e etc Pra você conseguir trabalhar, legal? Agora, um ponto importante também é não esqueça Se você tá criando qualquer coisa na AWS e etc Depois que você criou, apaga tudo que você fez Pra não ter chance de você ser cobrado ou cobrada por algo que você deixou ali por acidente Fora que muitos dos recursos que você trabalha ali na AWS são recursos de free tier Ou seja, você pode utilizar gratuitamente até um certo limite pra você experimentar Pra você conseguir trabalhar, legal?

**[02:04]** Então o que eu vou pedir pra você fazer agora? Você fazendo o login aqui no AWS console O que você vai fazer? Você vai digitar aqui em cima na barra IAM Que é o gerenciamento de acessos da AWS E nesse gerenciamento de acessos da AWS O que nós vamos fazer? Nós vamos simplesmente criar o nosso primeiro usuário É aqui que a gente gerencia os nossos usuários E você vai perceber que aqui eu tenho usuários Que é onde a gente cria Eu posso criar grupos de usuários Eu posso criar papéis que esse usuário faz E eu posso criar policies Ou seja, são recursos mais granulares do que algum usuário pode fazer Eu posso colocar esses recursos dentro de uma role E a minha role dentro do meu grupo Então eu consigo ter um range muito grande de administração Chega a ser até complexo Nosso caso, nosso objetivo aqui não é um curso de AWS Mas o que a gente vai fazer?

**[03:13]** Eu vou fazer o seguinte Eu vou clicar aqui em users E aqui no meu user Eu vou clicar aqui em add users E eu vou criar um usuário aqui Eu vou chamar o nome desse meu usuário de admin E aqui que é o grande ponto Nesse momento, quando eu vou criar um usuário admin Eu posso escolher duas coisas aqui Uma coisa é que é programatic access Então basicamente quando eu vou usar a API deles Então eu posso usar o AWS, o command line interface A gente vai poder usar o terraform A gente vai poder usar o SDK Então a gente precisa desse acesso Mas nesse caso aqui Eu também vou liberar o acesso Pra gente navegar no nosso console Legal?

**[03:58]** Então isso aqui é um ponto importante pra gente trabalhar Legal? Então isso aqui é super importante Eu vou deixar ele gerar minha senha automática mesmo Deixa eu colocar uma senha aqui Muito louca Tá? Tô colocando aqui a minha senha Vou avançar E é aqui que você tem que ficar ligado Por que? Aqui eu posso adicionar o meu usuário pra algum grupo Eu posso copiar as permissões de um usuário que existe Ou eu posso atachar alguma política diretamente pra aquele usuário Sem que ele esteja num grupo E no meu caso, eu vou fazer isso O meu caso aqui, eu vou dar um administrator access Então no final das contas eu vou ter acesso a tudo Pra que eu possa criar todos os recursos que eu possa fazer Quando você for colocar qualquer coisa dessas em produção Pro usuário que for fazer isso, você vai dar acesso somente ao que você quer Mas aqui fica mais fácil a gente trabalhar dessa forma Vou aqui, next tags Review Legal?

**[05:08]** E aqui eu vou dar um create user aqui pra gente Legal? Agora você tem que prestar atenção na seguinte coisa O que você tem que prestar atenção? Você vai perceber que ele vai dar uma URL pra você acessar Pra você fazer o login como admin Então o que eu vou fazer aqui nesse momento? Eu vou copiar essa URL pra não ter erro de eu trabalhar Então eu vou chegar aqui no meu VS Code Eu vou criar um arquivo aqui chamado de creden... opa Credenciais.txt Eu vou colocar o URL Eu tenho o meu user, que é admin E eu vou pegar a minha access key Vou colocar aqui embaixo E eu vou pegar a minha secret key E vou colocar aqui embaixo Nem tente usá-las Porque quando você estiver vendo esse vídeo eu já vou ter desabilitado Legal?

**[06:09]** Agora eu vou colocar esse cara aqui, eu vou salvar Se eu quisesse eu poderia também fazer um download de um CSV Onde você baixava com essas credenciais Mas tá de boas aqui pra mim Legal? Então com essas credenciais agora aqui O que eu consigo fazer? Eu consigo utilizar o Terraform trabalhando nesses caras aqui Mas antes da gente chegar em qualquer coisa do Terraform O que eu vou fazer agora aqui? Vou dar um close Vou chegar aqui no full cycle Vou fazer um sign out aqui pra mim Vou acessar esse endereço Legal?

**[06:54]** E aqui na hora que eu for acessar esse endereço Ele vai falar qual que é o seu usuário Vou colocar admin Qual que é a sua senha? Essa senha aqui, que é aquela que eu cadastrei aquela hora Ele vai falar qual que é a sua senha antiga? Qual que é a sua senha nova? Eu vou botar essas minhas senhas Aqui pra eu poder entrar Vou confirmar Opa, digitei alguma coisa errada aqui, vamos lá Vamos lá Vamos lá, confirmar Prontinho Agora galera, eu meio que tenho que ter acesso a tudo aqui Mas eu não sou um root user agora mais E vai ser basicamente com esse usuário Que eu vou fazer toda a minha configuração aqui Legal?

**[07:54]** Agora, o que você vai precisar fazer agora Depois que você criou essa conta A gente vai precisar fazer a configuração do nosso command line interface Mas isso, pra esse vídeo não ficar gigante A gente vai fazer no próximo vídeo Grande abraço e até o nosso próximo vídeo

---

← [Entendendo conceitos no console da AWS](../m03-criando-cluster-kubernetes/f311-m03-a03-entendendo-conceitos-no-console-da-aws.md) · [Configurando AWS CLI](../m03-criando-cluster-kubernetes/f311-m03-a05-configurando-aws-cli.md) →
