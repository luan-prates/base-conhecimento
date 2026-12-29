---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "ECR"
aula: 5
titulo: "ECR prática Web"
duracao: "07:05"
status: transcrita
conteudo_id: 998
video_id: "e88e007f-94c9-4cc1-b85f-98cdf33b65aa"
temas: []
---

# ECR prática Web

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [ECR](dp14-m10-ecr.md)

← [Link uteis](../m10-ecr/dp14-m10-a04-link-uteis.md) · [ECR Docker](../m10-ecr/dp14-m10-a06-ecr-docker.md) →

## Transcrição

**[00:00]** Bom, vamos agora partir para a criação do nosso repositório utilizando o ESR. Aqui eu estou no console, na minha conta da AWS, e novamente trabalhando aqui com o norte da Virgínia, porque o nosso ambiente de estudo é a região que tem o menor valor, tem todos os serviços ali logo de cara. Então, aqui eu vou utilizar o Norte da Virgínia. Aí, você vai utilizar também, que também é o teu cenário de estudo, produção na sua empresa, não necessariamente. Você precisa levantar os requisitos do projeto. Aqui, no meu caso, eu já estou utilizando a conta que eu criei com todo o acesso administrativo.

**[00:50]** Eu tenho aqui a pólice de administrador. Você pode utilizar também um usuário que tem ali o acesso de administrador ou você pode criar uma conta que tenha a pólice de permissão de leitura escrita atualização no serviço do SR, quando a gente vai criar ali um usuário mais refinado somente com os acessos que realmente deve ter você pode fazer ali a troca e colocar a pólice só de criação e atualização do SR. Eu não vou entrar nesse nível de detalhe aqui, a gente vai só criar realmente o serviço. Então, para fazer essa criação aqui no ambiente web, no terminal web, eu vou procurar o serviço, aqui no caso ele já tá de cara né porque o utilizei recentemente mas eu vou vir aqui na insert vou procurar aqui ó é CR aí vai aparecer eu acho que contém de resto eu posso clicar aqui e ver a a tela inicial aqui e vai estar para mim quais são os repositórios no caso aqui eu não tenho nenhum mas a gente vai criar aqui um agora então eu vou clicar aqui e você percebe que ele vai gerar aqui para mim é como o primeiro campo o repositor iname, o nome desse meu repositório.

**[02:26]** Diferente da minha conta lá do Docker Hub, que eu tenho lá a minha conta e vários repositórios vinculados à minha conta, aqui, cada repositório que eu estou criando, eu vou ter aqui o nome do repositório junto com o namespace. Eu posso utilizar aqui um namespace certo então você pode criar em um grupo específico e depois o repositório no meu caso aqui eu vou botar é Fabrício Veronese certo e vou botar aqui vamos botar aqui exemplo, imagem de exemplo, certo? E aí ele vai criar aqui para mim a URL para acessar esse meu serviço, mas eu posso também não colocar, eu posso tirar aqui e simplesmente colocar com esse repositório exemplo.

**[03:33]** Agora, um ponto muito importante aqui também é especificar se a minha imagem vai ser mutável ou não, ou se ela vai ser mutável ou se ela vai ser imutável. O que significa isso? O que é uma imagem tag mutável e uma imagem tag imutável? A imagem tag mutável significa que eu posso sobrescrever a tag aqui no meu repositório. Eu posso sobrescrever a versão de uma imagem. Lembra que quando a gente está trabalhando com imagens Docker, essa questão da mutabilidade, de você sobrescrever sempre a versão da sua imagem, não é uma boa prática, porque você não garante a idempotência. Ou seja, toda vez que eu vou criar uma nova versão da minha aplicação, vou criar uma nova versão da minha imagem, é uma boa prática utilizar uma tag diferente, para garantir que toda vez que eu for criar o meu container ou toda vez que eu vou utilizar aquela imagem como base ela vai ter o mesmo comportamento que eu não sobre escrevi a versão então aqui no ambiente de produção na sua empresa eu recomendo que você utilize aqui imutável. Eu não deixo sobrescrever aqui a minha imagem.

**[04:49]** Certo? Então, aqui eu vou deixar imutável. Aqui embaixo eu vou escolher a configuração de criptografia. Certo? E ele não pode ser alterado depois que eu crio o repositório. E aqui eu vou configurar qual é o tipo de criptografia, eu vou deixar aqui como padrão, certo? E aqui embaixo eu posso também configurar se ele vai escanear a minha imagem assim que eu fizer um push, mas aqui ele já até dá um aviso que isso aqui vai entrar em deprecated, certo? Então, aqui eu vou deixar como padrão, ok? E a gente vai criar, ou melhor, eu vou deixar aqui habilitado, criando, ele vai criar aqui para mim o meu repositório Certo? Se eu vir aqui, dentro do meu repositório Eu vou ter aqui a minha lista de imagens Daí eu posso subir aqui as minhas imagens E toda vez que eu tiver aqui uma imagem, ele vai escanear Assim que eu subir essa imagem.

**[06:07]** A gente vai fazer isso daqui a pouquinho. E aqui eu também tenho os comandos. Ele já me dá uma cola aqui dos comandos que eu posso utilizar. Certo? Aqui para poder criar aqui a minha imagem e subir para o meu repositório. A gente vai fazer isso aqui na prática, mas daqui a pouquinho. Porque eu mostrei aqui para você como criar um repositório utilizando aqui o Terminal Web. Mas não é a forma profissional que você já viu aqui no DevOps Pro. Para criar os seus recursos na nuvem então eu vou fazer o seguinte eu vou deletar esse cara certo e a gente vai para o próximo vídeo onde eu vou mostrar para você como criar o seu repositório com SR utilizando infraestrutura como código utilizando o terraforma

---

← [Link uteis](../m10-ecr/dp14-m10-a04-link-uteis.md) · [ECR Docker](../m10-ecr/dp14-m10-a06-ecr-docker.md) →
