---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "IAM"
aula: 4
titulo: "AWS CLI"
duracao: "07:50"
status: transcrita
conteudo_id: 407
video_id: "e6c9857b-4f5d-45c4-85f8-1f90016f4c42"
temas: []
---

# AWS CLI

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [IAM](dp14-m04-iam.md)

← [Multi Factor Authentication](../m04-iam/dp14-m04-a03-multi-factor-authentication.md) · [Introdução](../m05-ec2/dp14-m05-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, então agora que você sabe como criar usuários utilizando o IAM, o Identity Access Manager da AWS, eu quero mostrar para você como trabalhar com a ferramenta de linha de comando da AWS, o AWS CRI. Aqui na formação DevOps Pro, nesse curso, eu não vou abordar muito sobre a ferramenta de linha de comando, sobre o AWS CI. Porque o objetivo aqui é te mostrar a introdução à AWS, aos principais recursos da AWS, montar a nossa solução DevOps na AWS. E para isso, a gente vai utilizar mais o Terraform, o Ansible e ferramentas de pipeline. Não vou aprofundar muito no AWS CI, mas é uma ferramenta muito importante quando a gente fala de uso da AWS.

**[00:49]** Você pode criar scripts com shell para poder automatizar alguns processos. E também, aqui na formação DevOps Pro, vai ser importante porque ele é um dos requisitos para você trabalhar com o terraform que a gente vai ver mais na frente então por isso que eu quero mostrar para você para instalar o AWS CLI eu vou fazer o seguinte vou abrir aqui é uma aba e vou procurar no Google mesmo AWS CLI install opa ainda botei errado aqui install e aqui você vai cair direto na página de instalação do AWS SRI você pode utilizar o AWS SRI em diversos sistemas operacionais aqui ó em Linux Mac OS aqui embaixo pô deixa eu recolher aqui né o Linux Linux Mac OS e também no Windows aí você vai ver qual o sistema operacional que você vai estar utilizando e vai fazer a instalação eu aqui no caso estou utilizando Linux se você tá utilizando o WSR assim como eu você vai estar utilizando o Linux no meu caso aqui utilizo a distribuição Ubuntu então você vai fazer aqui inst ó, utilizando essas linhas de comando aqui.

**[02:08]** Essa é a instalação que eu recomendo, tá? Utiliza essas linhas de comando aqui que dá bom na instalação, beleza? E aqui você tem diversas outras formas, beleza? Aqui no Windows, mesma coisa, e no Mac também. Aqui, no meu caso, eu já tenho aqui instalado, deixa eu abrir aqui o terminal, né? Opa, abri aqui errado. Deixa eu abrir aqui o terminal, certo? E aí, você digitando depois que instalou o AWS CLI, tá demorando aqui a carregar, mas vamos lá, meu querido. Agora beleza, certo? Se você digitar aqui AWS, ele já mostra aqui que tem configurado, certo? Mas não é só instalar, você precisa também configurar as suas chaves de acesso para que a ferramenta de linha de comando, o AWS CI, saiba que você é você, você precisa autenticar lá e para isso você precisa entrar lá no IAM no identity and access manager para fazer essa configuração então eu vou vir aqui no meu terminal da aws tô aqui com o usuário estudo tô autenticado. Lembrando que aqui eu tenho acesso de administrador.

**[03:27]** E eu vou vir aqui em IAM e fazer aqui a criação da minha credencial vinculada a esse usuário. Para isso eu vou vir aqui em usuários, aí vou vir aqui no meu usuário mesmo, estudo. E aqui eu tenho credenciais de segurança. tudo. E aqui, ó, eu tenho credenciais de segurança. Aqui eu tenho autenticação de múltiplos fatores, onde você vai ali atribuir um dispositivo, que a gente já falou sobre isso, provavelmente você já tem aqui. E aqui embaixo, ó, a gente tem chaves de acesso, para criar essa chave de acesso utilizando aqui, ó, o AWS CI e diversas outras ferramentas. Você pode utilizar para SDK, você vai utilizar também para configuração de autenticação na pipeline CSD.

**[04:12]** A gente vai ver como fazer isso também. Então, criar chave de acesso é muito importante. Boa prática aqui, tá? Eu já vou adiantar uma boa prática. Não necessariamente você vai colocar o seu usuário de uso aqui direto para criar essas credenciais de acesso aqui no caso como sou eu mesmo que vou utilizar eu vou criar aqui a chave de acesso diretamente certo mas no caso de uma pai pela iniciar esse dia ou caso você vai utilizar também aí o terraforme que o usuário específico para ele para que para você ter a rastreabilidade do que que tá sendo feito com o terraforme com a pipeline se a esse dia novamente não que o usuário coringa para fazer tudo é bom ter essa granularidade, certo? Então, vamos vir aqui em Command Line Interface, certo?

**[05:09]** Série I. Opa, deixa eu voltar aqui. Eu vou voltar aqui no meu usuário, para ficar melhor de você ver. E vou vir aqui em Credenciais de Segurança, criar chave de acesso. Aqui, no caso, eu vou botar o caso de uso. Vou colocar aqui como Command Line Interface, né, o CLI. E agora, eu vou vir aqui embaixo, vou confirmar, compreendo a recomendação, e vou dar aqui um próximo. Opa, vou dar aqui um próximo, beleza? Aí aqui é uma descrição do que é essa chave, o que eu vou utilizar, né? No caso aqui, AWS CLI, para deixar específico o que eu vou utilizar né no caso aqui a WS CLI para deixar específico eu vou utilizar para WS CLI você pode colocar aqui pipeline Jenkins projeto terraform aí é para o que você vai utilizar aqui no caso vou botar até aqui mais específico a WSRI Desktop WSL Seria o mais específico possível de onde eu vou estar utilizando essa credencial aqui, essa chave de acesso.

**[06:16]** Aí eu vou vir aqui e criar a chave de acesso. Ele vai gerar para mim a chave de acesso e também a chave de acesso secreta, que é o Secret Token. Então eu vou utilizar esses dois para fazer a chave de acesso e também a chave de acesso secreta, que é o secret token. Então, eu vou utilizar esses dois para fazer a configuração. Eu vou vir aqui no meu terminal novamente e aí eu vou utilizar o comando AWS Configure, certo? Para configurar aqui a minha chave de acesso, beleza? E vai pedir aqui o AWS Access Key ID, que é justamente esse cara aqui, a chave de acesso, vou colar aqui você vê que eu já tinha aqui configurado, eu vou configurar novamente deixa eu mudar aqui que eu fiz cagada AWS Configure, vou copiar aqui executo aqui, colo aqui a chave ele vai pedir o secret access key eu vou vir aqui também vou copiar vou colar ele vai pedir aqui a minha região padrão no caso aqui vai ser o s ist1 também né vai ser a mesma, eu poderia mudar caso quisesse aqui, vou manter, e aqui o default output vou deixar como none.

**[07:28]** Dessa forma, eu já estou aqui com o AWS CI configurado e posso utilizar aqui normalmente. A gente vai utilizar esse cara quando formos montar lá o laboratório com o terraform então já baixa aqui o aws-li instala configura para utilizar

---

← [Multi Factor Authentication](../m04-iam/dp14-m04-a03-multi-factor-authentication.md) · [Introdução](../m05-ec2/dp14-m05-a01-introducao.md) →
