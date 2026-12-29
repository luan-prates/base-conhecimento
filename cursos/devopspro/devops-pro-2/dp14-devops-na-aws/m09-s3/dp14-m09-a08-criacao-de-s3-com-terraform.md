---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "S3"
aula: 8
titulo: "Criação de S3 com Terraform"
duracao: "11:50"
status: transcrita
conteudo_id: 1002
video_id: "0023751c-16da-4c1e-ac69-83d3fb21c039"
temas: []
---

# Criação de S3 com Terraform

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [S3](dp14-m09-s3.md)

← [S3 Backend](../m09-s3/dp14-m09-a07-s3-backend.md) · [S3 Terraform Backend Configuration](../m09-s3/dp14-m09-a09-s3-terraform-backend-configuration.md) →

## Transcrição

**[00:00]** Você já viu como criar uma bucket S3 utilizando o ClickOps, você indo lá na tela, clicando no terminal web e tudo mais. Agora, vamos criar de forma profissional utilizando o Terraform, utilizando a infraestrutura como código. De novo, se você ainda não assistiu o módulo de Terraform, não tem conhecimento de Terraform, para aqui um pouquinho, ou então então pula vai para os próximos tópicos mas eu recomendo que você pare aqui e vá assistir o módulo de terraform para poder fazer aqui a aula então aqui eu já tenho esse projeto que eu criei aqui inicialmente para o vídeo anterior mas eu vou fazer o seguinte eu vou matar esse cara aqui esse back-end S3 e vou matar esse ressource aqui eu vou deixar só as configurações iniciais aqui para começar o meu projeto terraform isso aqui eu já falei em alguns vídeos anteriores e também lá no módulo de terraform e aqui eu vou fazer o seguinte também Eu vou abrir aqui o terminal E eu vou limpar aqui O meu plugin e as configurações Do projeto anterior Certo? Então Eu venho aqui em ponto terraform Vou deletar esse cara Deixa eu Executar aqui um ls-a Ainda tem aqui o terraform lock Então deixa eu botar Aqui ó, beleza é s-a, agora eu só tenho de novo aqui o meu arquivo e agora com essas configurações aqui mesmo eu posso executar o terraform init para baixar aqui de novo os plugins

**[01:42]** no provider do terraform e aí para criar aqui o meu projeto eu vou vir aqui na documentação que é importante sempre seguir a documentação e eu vou criar aqui o o meu a minha bucket s3 então para procurar aqui o meu recurso eu vou botar S3 e aqui eu tenho S3 bucket e ele já tem aqui uma estrutura inicial para utilizar Fabrício posso utilizar essa estrutura inicial pode sem problema nenhum vou ver aqui e vou adicionar aqui essa minha bucket no caso aqui eu vou botar FSV é aula vou botar aqui TF para ficar aqui que a nossa aula de terraforme então eu vou colocar aqui uma tag como... É...

**[02:46]** Aune. Vou botar aqui proprietário. Propriedade. Vou botar aqui aula. Certo? Dessa forma aqui. Ok? Então, criei aqui a minha bucket. Agora, eu preciso especificar se eu vou versionar, se eu vou habilitar o versionamento aqui dessa minha bucket. E aí, para isso, eu tenho aqui um outro resource. Se eu procurar aqui, eu tenho o S3, cadê o S3? Versioning, certo? Que é o bloco que configura se eu vou utilizar versionamento ou não, então eu já copio esse cara aqui, no caso colo aqui e aí eu vou só mudar o nome aqui do resource que eu vou vincular a esse recurso aqui, a minha configuração de versionamento vou botar aqui versioning config, e aqui no caso eu vou deixar habilitado, eu quero habilitar aqui o a minha configuração de versionamento. Vou botar aqui versioning config.

**[03:47]** E aqui, no caso, eu vou deixar habilitado. Eu quero habilitar aqui o versionamento. Acabou aqui? Acabou a configuração? Não, não acabou. O que eu preciso adicionar aqui? Eu preciso adicionar o acesso público a essa bucket. Então, eu tenho aqui um outro. Um S3 bucket. Cadê? Public access. Na verdade, cadê? Qual é? É isso mesmo. Public access block. Então, esse cara vai liberar o acesso público à minha bucket. Como se eu estivesse desmarcando na lá o o alau é o alau-bloc-access como é que é mesmo nome deixa eu vir aqui vamos só criar aqui para gente ver direitinho aqui ó como se eu tivesse é desmarcado isso aqui o bloco ao public access como se eu tivesse desmarcando esse cara você vê que aqui ó todos os campos que tem aqui ó os quatro campos eu tenho replicado aqui também então no caso eu vou vir aqui vou copiar e vou colar esse cara aqui beleza E aí eu vou chamar aqui ele de aula underscore public access, certo?

**[05:07]** Dessa forma aqui. E também vou copiar a minha bucket, o bucket id que vai ser esse carinha aqui, certo? Beleza. E aí aqui tudo eu vou botar como false, certo? Vou botar aqui false como se eu tivesse realmente desmarcando tudo aqui ó nessa caixinha como se eu tivesse desmarcando tudo aqui beleza acabou aqui a configuração não eu preciso adicionar aqui o meu bucket policy ó inclusive ele já mostra aqui pra mim a configuração que eu preciso bloquear ou melhor, que eu preciso liberar eu vou colocar aqui na mão e eu vou deixar esse código disponível pra você, então não precisa se preocupar aqui com o que eu tô escrevendo certo? mas eu vou vir aqui, ó no bucket policy cadê, ó? bucket policy e vou adicionar esse cara Está aqui Eu vou adicionar esse carinha Então Agora eu vou vir aqui E vou botar o resource Vou botar aqui AWS underscore S3 bucket Opa Underscore bucket policy Está aqui E vou colocar aqui S3 bucket Opa, underscore Bucket policy, tá aqui E vou colocar aqui Our bucket Bucket Underscore policy Certo?

**[06:36]** Aqui no caso eu vou deixar o autocomplete Certo? Eu vou disponibilizar Aqui pra vocês depois Mas eu tô vinculando aqui A minha bucket Que eu tô utilizando depois mas eu tô vinculando aqui é a minha bucket eu tô utilizando aqui que eu tô criando é tô adicionando aqui a regra né a policy vinculada a esse s3 aqui certo deixa eu só conferir se tá tudo certo aqui no caso a la allow, aqui no caso vai ser mais, aqui eu estou dando acesso só para obter o objeto no caso aqui eu vou passar mais permissões certo? deixa eu fechar esse carinha aqui e aí eu vou adicionar aqui na verdade mais alguns vou botar o put e o delete object como ele gerou aqui para mim.

**[07:26]** O recurso é exatamente esse. Eu estou pegando aqui a minha bucket e estou retornando aqui o ARN, que é o nome, é o full name desse meu objeto na AWS. Como é que eu pego esse cara se eu vir aqui ó AWS s3 bucket eu tenho aqui ó é um dos uma das propriedades um dos atributos eu tenho aqui cadê o arn cadê cadê cadê cadê deixa eu dar um find aqui. ARN. Aqui, ó. Cadê? Vamos lá. Aqui, ó. Eu tenho o ARN, que é o nome completo desse meu objeto. E aí eu estou setando aqui o recurso que eu estou vinculando a essa policy aqui.

**[08:16]** Certo? Então, beleza. Agora é só vir aqui e aplicar esse cara. Vamos lá. De novo, eu vou deixar esse código disponível Para vocês terem como base E vou executar aqui Terraform, apply Vamos executar Ele vai verificar Tudo ali para mim Deixa ele terminar aqui Executar o plano de ação Ele vai mostrar o que ele vai fazer Dão um yes e ele vai fazer aqui todo o processo de criação pra mim, então olha lá, ele tá fazendo o versionamento, beleza agora, eu posso vir aqui na minha conta buckets e vamos lá, deixa eu dar um refresh aqui cadê, olha lá, eu tenho aqui o fV aula TF.

**[09:06]** E aí eu posso subir arquivos tranquilamente aqui. Posso subir aqui o meu arquivo BAD. Beleza. Upload. Ele vai subir aqui. Eu tenho total acesso a esse meu arquivo. Deixa eu ver aqui. Vou botar aqui. Tenho acesso ao meu arquivo. Certo? botar aqui ó lá tenho acesso ao meu arquivo certo não quero mais utilizar beleza terraforme destroy ele vai destruir aqui para mim vamos ver a beleza e ele vai fazer aqui o processo para mim dou um iess e aí vai fazer aqui o processo para mim, dou um yes, e aí vai fazer aqui o processo de exclusão. Ah, aqui, ele não vai excluir porque tem um ponto muito importante, tem um campo que eu posso colocar aqui na bucket, deixa eu ver aqui em cima, que é o force delete, cadê? Force destroy, para ele forçar a exclusão, néão Quando eu tenho objetos Então eu posso colocar aqui O force destroy Para ele excluir mesmo que eu tenha objetos aqui Deixa eu colocar esse cara aqui Force destroy igual a verdadeiro E aí eu executo aqui de novo.

**[10:27]** Vamos lá. Destroy. Ele vai destruir. Deixa ele terminar aqui. Olha lá. Beleza. Yes. E aí ele vai fazer a exclusão para mim. Ah, como eu estou fazendo uma alteração que força a exclusão, ele não vai deixar. Mas aí não tem problema. Deixa eu ver. Ah, não. Eu botei aqui para destruir. Faz certo que dá certo, né? Vamos ver se esse cara vai forçar a exclusão. Eu acho que não. Vamos ver aqui. Ah, beleza. Dão um yes. Ele vai alterar. Ele vai modificar lá para mim. para permitir eu forçar a exclusão, beleza? Agora eu posso vir aqui Terra Form Destroy, e aí ele vai deixar eu destruir.

**[11:16]** Vamos lá. Beleza, deixei terminar aqui. Ok, agora Dom Yes, ele vai destruir para mim e ela destruiu então de novo essa é a forma que você vai fazer para criar a forma mais simples de criar o seu a sua bucket com S3 eu vou deixar o código aí embaixo mas exercite a criação da sua bucket em diversos cenários que nós vamos utilizar mais para frente aqui nos nossos projetos.

---

← [S3 Backend](../m09-s3/dp14-m09-a07-s3-backend.md) · [S3 Terraform Backend Configuration](../m09-s3/dp14-m09-a09-s3-terraform-backend-configuration.md) →
