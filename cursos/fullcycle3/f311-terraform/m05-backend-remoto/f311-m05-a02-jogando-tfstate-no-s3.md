---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Backend remoto"
aula: 2
titulo: "Jogando tfstate no S3"
duracao: "05:07"
status: transcrita
conteudo_id: 7325
video_id: "5f0cc592-ad54-45a1-b706-a8326713312e"
temas: []
---

# Jogando tfstate no S3

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Backend remoto](f311-m05-backend-remoto.md)

← [Falando sobre o tfstate](../m05-backend-remoto/f311-m05-a01-falando-sobre-o-tfstate.md) · [Palavras finais](../m05-backend-remoto/f311-m05-a03-palavras-finais.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente falou um pouquinho sobre o TF-State e a importância desse cara ser centralizado para que não tenha nenhum problema quando alguém for mexer. E também para garantir que esse camarada não vai ser perdido. Então é por conta disso que a gente vai aprender a salvar remotamente o nosso terraform.tf-state. Como é que funciona essa parada aqui? Qual, na sua opinião, é um dos lugares mais seguros para você ter um arquivo guardado? Ainda mais quando a gente está falando sobre AWS. Um dos lugares preferidos que a gente pode trabalhar no final das contas é o S3. É isso mesmo. Já pensou se todas as alterações que eu fizesse fossem mudadas realmente lá no AWS S3? E isso é totalmente possível. Olha só como é que você faz e na realidade acaba sendo bem mais simples do que muita gente acaba imaginando. Então aqui no meu arquivo onde eu defino as informações do terraform, eu vou colocar uma opção chamada de back-end. E no back-end eu vou colocar que esse meu back-end é do tipo S3. E aqui eu vou falar qual é o meu bucket que eu estou rodando e nesse meu bucket eu vou colocar MyFullCycleBucket. Eu vou falar aqui que esse cara vai trabalhar, eu vou chamar de terraform.tf-state e a região padrão que é US-East-1. Quando eu faço isso, o que vai acontecer? Ele vai pegar todas as informações do nosso tf-state e vai jogar lá na nuvem no nosso bucket S3.

**[01:46]** Então vamos ver como é que essa parada funciona aqui. Eu vou chegar aqui, vou digitar S3 no meu serviço. Vamos lá. Não tenho nenhum bucket no momento. Deixa eu até aumentar o zoom aqui para ficar melhor para todo mundo ver. Eu sou meio neurótico com essa parada de zoom. Eu vou criar um novo bucket aqui para mim e aqui qual o nome que eu tinha colocado? Vamos garantir que esse bucket exista. Se não existe, a gente troca o nome. US-East-1. Tudo bloqueado por segurança. Eu quero versionar. Cada vez que for alterado o meu terraform.tf-state, ele guarda uma versão e eu consigo voltar as versões. Olha que muito louco. Vou dar um create bucket aqui para mim e ele acabou criando o meu bucket.

**[02:42]** E quando eu entro no meu bucket, obviamente não tem nada. Então o que acontece agora aqui para mim? Eu tenho essa informação. Ele vai guardar as informações no myfcbucket, o nome do arquivo vai ser esse camarada e vai ser US-East-1. Novamente, o que eu vou fazer? Eu vou rodar, eu vou dar um terraform init somente para ele inicializar o back-end e aqui ele fala, você quer copiar o arquivo state para o new back-end? É isso que ele está perguntando. Você quer copiar? Eu vou falar sim. E agora ele está jogando essas paradas lá para cima. Então olha só que interessante, galera. Eu vou dar um update, não sei se ele já fez alteração. E olha só, terraform.tf-state está aqui no meu bucket da Amazon. Ok Wesley, mas ele vai trabalhar com o tf-state local? Vamos ver. Eu vou abrir no meu terraform.tf-state e olha só, ele está totalmente vazio. Por quê? Porque todas as informações foram jogadas no meu bucket S3 e agora eu estou feliz. Eu posso apagar o meu tf-state. Aqui é o backup da versão anterior. Eu vou apagar esses caras aqui. E agora eu tenho aqui o meu arquivo. Deixa eu apagar até o meu kube-config aqui.

**[04:12]** Não quero saber desse cara. E agora o que acontece? Eu tenho o meu main.tf, o meu terraform tvars, que é a declaração das minhas variáveis com os valores e as minhas variables.tf, que são as variáveis que eu quis trabalhar aqui pra mim. Legal? Então agora, galera, a vida é outra. Toda vez que eu for trabalhar com terraform, a minha vida vai ser muito mais fácil, porque o meu tf-state está lá em cima. Qualquer pessoa que tiver agora essa configuração, o que vai acontecer? Todas as alterações que ela fizer vão ser refletidas lá na nuvem. Então a gente não tem mais aquele perigo de a gente perder o sincronismo com o nosso tf-state. E aí a nossa vida vai ficar sempre mais fácil.

---

← [Falando sobre o tfstate](../m05-backend-remoto/f311-m05-a01-falando-sobre-o-tfstate.md) · [Palavras finais](../m05-backend-remoto/f311-m05-a03-palavras-finais.md) →
