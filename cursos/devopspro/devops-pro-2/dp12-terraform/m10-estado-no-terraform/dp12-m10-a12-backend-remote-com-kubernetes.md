---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 12
titulo: "Backend Remote com Kubernetes"
duracao: "09:42"
status: transcrita
conteudo_id: 288
video_id: "23527389-28db-4990-803a-01156d523d39"
temas: []
---

# Backend Remote com Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Backend Remote com PostgreSQL](../m10-estado-no-terraform/dp12-m10-a11-backend-remote-com-postgresql.md) · [Parametrização do Backend](../m10-estado-no-terraform/dp12-m10-a13-parametrizacao-do-backend.md) →

## Conteúdo

ARQUIVOS DA AULA
[https://drive.google.com/drive/folders/10DtYV0u3mqyY9jVoszsafNTz1Wq2n9th?usp=drive_link](https://drive.google.com/drive/folders/10DtYV0u3mqyY9jVoszsafNTz1Wq2n9th?usp=drive_link)

## Transcrição

**[00:00]** Então, aqui eu utilizei o Postgre, certo? Agora, eu quero mostrar para você uma outra forma. Eu vou utilizar o Kubernetes. Eu vou utilizar o recurso de Secret do Kubernetes para armazenar o estado do meu projeto Terraform. Então, agora eu vou vir aqui. Vou dar um clear aqui terraform destroy certo vou dar um destroy aqui yes certo deletei aqui e agora eu vou utilizar como eu disse o kubernetes seguindo aqui na documentação aqui ó eu tenho também o kubernetes e olha aqui um ponto muito importante que tem na documentação também e que você tem que estar atento aqui ó ele diz que esse back-end é limitado pelo tamanho máximo do secret que é um mega ou seja o secret ele não pode ter um tamanho maior que 1 MB.

**[01:09]** Isso é por conta da restrição do ETCD, não tem nada a ver com Terraform. É uma restrição do Kubernetes. Se você trabalha com Secrets maiores que 1 MB, você também não consegue no Kubernetes, diretamente por conta do ETCD. Então, não adianta fazer alteração direto no terraform porque isso é uma restrição do kubernetes mas você pode utilizar numa boa seguindo ali e tendo ciência dessa restrição certo então aqui no caso eu já tenho um cluster kubernetes aqui ó que é o que eu criei aqui ó k8s-aula eu vou fazer o seguinte eu vou fazer o download aqui do config certo vou abrir aqui o meu lá para o kubiconfig, deixa eu abrir aqui o arquivo .kubiconfig e vai abrir aqui para mim, eu vou alterar, certo?

**[02:17]** Aqui apontando para o cluster kubernetes, se eu executar aqui, kubectl cluster info, eu tenho aqui os dados do cluster Kubernetes que eu estou utilizando. kubectl get secrets. Não tenho nenhum secret. Vou fazer a alteração aqui. Agora, deixa eu voltar aqui na documentação eu vou fazer o seguinte vou copiar aqui o conteúdo e vou colocar aqui ó trocar kubernetes aqui no caso config path eu vou colocar o ponto kub barra config que é onde está o meu arquivo de configuração o arquivo que eu vou utilizar para acessar o cluster kubernetes e aqui eu vou botar um suffix não suffixo do meu secret pode ser state pode ser aqui estado pode ser o que eu quiser aqui tá então vou alterar e vou executar aqui o Terraform Elite novamente. Aqui eu tenho que executar o Migrate State.

**[03:29]** Ele vai mudar aqui para mim. Ok. Beleza. E agora eu vou aplicar o Terraform Apply. Olha lá. Ele me mostra aqui a alteração. Beleza. ele me mostra aqui a alteração, beleza? Olha lá. Ele já criou aqui para mim. Olha lá, ele já criou aqui para mim. E se eu olhar aqui agora, executar aqui o kubectl get secret, olha lá, eu tenho aqui, tf state default estado, certo? Eu tenho aqui essa alteração no Kubernetes adicionando aqui o secret e tendo aqui o estado do meu projeto, certo? Só que eu tenho um problema aqui, né? No Kubernetes, aqui no meu caso aqui, cara, eu coloquei o kubiconfig, né? O arquivo do kubiconfig todo no meu código, né? Eu coloquei aqui dire todo no meu código, eu coloquei aqui direto no meu back-end e putz, eu não quero fazer isso não quero trabalhar dessa forma não quero colocar assim no código para deixar aqui que qualquer um tenha acesso, não quero parametrizar aqui dessa forma aí você vai pensar assim ah Fabrício, bota uma variable aí e coloca o var que funciona, dessa forma aqui.

**[04:49]** Provavelmente você pensou em colocar aqui um var.suffix e por aí vai, mas isso aqui não funciona. Eu tenho que utilizar o backend config, porque eu não vou estar trabalhando aqui com variáveis eu quero configurações do meu back-end então aqui o que eu vou fazer eu vou tirar esse cara certo isso funciona para qualquer outra parametrização dos outros back-end do postgre também funciona do azure funciona isso aqui é para a parametrização do back-end de uma forma geral. Aqui no caso vou utilizar o kubernetes que é o que a gente está usando nesse momento. Então o que que eu vou fazer aqui? Eu tirei esse cara daqui, o back-end do kubernetes e agora eu vou passar esse cara na linha de comando eu vou utilizar aqui o terraform init vou botar aqui no caso não vou utilizar o migrate state e vou passar aqui o backend-config certo e aqui eu vou passar justamente os parâmetros que ele pede.

**[06:05]** Deixa eu pegar lá na documentação. Backend suffix. Certo? Passar aqui. Passando aqui justamente o valor que eu utilizei. Que foi, acho que foi estado, né? Foi estado. E aqui eu vou passar o outro back-end config passando aqui config.pf igual a barra ponto cube barra config certo?

**[06:53]** executo aqui beleza e agora eu dou aqui o apply terraform apply olha lá não tem alteração porque eu estou utilizando o mesmo estado né então ele identificou que eu estou utilizando os mesmos parâmetros eu só mudei de lugar tá tudo certo não tem problema nenhum eu posso fazer também o seguinte eu posso utilizar no caso do terraform se eu olhar aqui na documentação eu tenho aqui ó cadê aqui embaixo eu tenho as variáveis de ambiente cadê deixa eu ver aqui cadê aqui ó eu tenho aqui como passar por variáveis de ambiente user, kubepathword, kubeseq, todos os parâmetros ele me passa aqui também por variável de ambiente e aí no caso o config path eu tenho aqui o config o kub config path então eu posso vir aqui e passar via export onde eu coloco aqui config path bota aqui o meu diretório aqui beleza e aí o init eu não preciso nem colocar ali o sufixo ou melhor não preciso colocar aqui o arquivo config, secret suffix beleza, deixa eu botar aqui migrate state

**[08:55]** beleza aí eu venho aqui o apply mesma coisa lá ele não considera nenhuma alteração porque eu ainda tô utilizando ali o mesmo Secret CTR getSecret mesmo Secret então na documentação de ambiente para você configurar, certo? E aqui você pode utilizar o backend config para também passar direto por linha de comando sem ter que colocar ali no arquivo o texto e comprometer a segurança das credenciais da sua persistência, ok?

---

← [Backend Remote com PostgreSQL](../m10-estado-no-terraform/dp12-m10-a11-backend-remote-com-postgresql.md) · [Parametrização do Backend](../m10-estado-no-terraform/dp12-m10-a13-parametrizacao-do-backend.md) →
