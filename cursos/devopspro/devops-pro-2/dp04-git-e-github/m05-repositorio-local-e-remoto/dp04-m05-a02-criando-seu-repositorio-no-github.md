---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Repositório Local e Remoto"
aula: 2
titulo: "Criando seu repositório no GitHub"
duracao: "09:03"
status: transcrita
conteudo_id: 34
video_id: "a34cdf41-de8e-4ad0-831a-a9705bf45196"
temas: []
---

# Criando seu repositório no GitHub

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Repositório Local e Remoto](dp04-m05-repositorio-local-e-remoto.md)

← [Introdução](../m05-repositorio-local-e-remoto/dp04-m05-a01-introducao.md) · [Adicionando seu repositório local no GitHub](../m05-repositorio-local-e-remoto/dp04-m05-a03-adicionando-seu-repositorio-local-no-github.md) →

## Transcrição

**[00:00]** Bom, para começar a trabalhar com o GitHub, trabalhar com os repositórios remotos no GitHub, o primeiro passo é fazer o cadastro no GitHub. Para fazer o cadastro, você vai entrar aqui em github.com, certo? Aqui é a página, é o site do GitHub. Aqui embaixo ele até mostra os recursos que ele tem, parte de codificação, colaboração, onde você consegue abrir issues no projeto. Não vou abordar tanto esse assunto aqui, o foco é realmente o gerenciamento de código, não do GitHub, mas você consegue fazer isso também, abrir issues, abrir algum bug. Você consegue também utilizar, como eu falei, o Codespace para a parte de codificação, GitHub Actions para automação, segurança, comunidade, é uma solução bem completa, vale muito a pena você dar uma olhada, não só gerenciar o código, mas analisar ali os outros recursos, inicialmente para você trabalhar com github você não paga, você pode criar vários repositórios, vários projetos no GitHub sem pagar nada por isso.

**[01:07]** Alguns recursos só vão estar disponíveis para quem tem a versão paga, para quem assina, mas você pode utilizar gratuitamente sem problema nenhum. Inclusive, toda a formação vai ser utilizando o GitHub de forma gratuita. Então, o primeiro passo aqui é você fazer o cadastro clicando aqui em sign up ele vai pedir que seu e mail senha é só seguir aqui o passo a passo no cadastro eu aqui no caso já tem uma conta que eu criei aqui a conta iniciativa devops então depois que você fizer todo o cadastro no github você vai nesse marco aqui, onde você vai ter o dashboard, onde aqui você tem os seus repositórios, no caso eu não tenho repositório nenhum, então aqui não está aparecendo nada, você pode procurar outras pessoas e outros projetos aqui em cima ouvindo aqui você consegue por exemplo colocar Fabrício Veronese e você vai achar aqui ó em users você vai achar o meu perfil no GitHub meu perfil pessoal então aqui ó você consegue procurar o Kubedev tem aqui ó o repositório do Kubedev também com os os repositórios aqui, ó, tá tudo aqui. Lá no meu também, ó, Fabrício Verones, deixa eu voltar aqui, né, consigo acessar aqui, ó, verificar o usuário, todos os repositórios que eu tenho, aqui todos os archivments que eu tenho também, certo? Você consegue acessar também aqui o que eu já construí se você procurar aqui também inclusive pode ver aqui ó em kubernetes olha tem

**[02:52]** aqui o repositório do projeto kubernetes ok bom então vamos lá vamos continuar aqui mostrei aqui pra vocês como é que faz para navegar por outros repositórios, para buscar outros usuários. Ah, outro ponto muito importante aqui, você consegue também seguir a pessoa, o desenvolvedor ou alguém da sua equipe, consegue visualizar aqui não só os projetos, mas também você consegue dar uma estrela, você consegue fazer um watch aqui para você ver as alterações que aconteceram naquele projeto. É bem bacana. Mas, ok, vamos voltar aqui porque o foco não é esse.

**[03:39]** O foco agora é criar um repositório e conseguir subir o nosso repositório local remotamente agora para um repositório no GitHub mas antes de fazer isso eu preciso inserir aqui um elemento de segurança né porque para você trabalhar com seus repositórios subindo o código baix os seus repositórios, você precisa habilitar aqui o SSH, para você adicionar o elemento de segurança para trabalhar com os seus repositórios no GitHub. E para isso, você vai ter que vir aqui em Settings, SSH e GPG Keys, e adicionar aqui uma chave. Tem até uma chave aqui de teste que eu coloquei mas vou até deletar esse carinha certo e para você conseguir acessar os seus serviços do GitHub seus repositórios você precisa ter essa chave aqui adicionada é o mesmo princípio de acesso de máquina virtual remotamente que a gente fez lá no módulo de Linux mesma coisa nós vamos fazer a mesma coisa aqui vamos criar uma chave ssh pública adicionar aqui e utilizar a chave privada para acessar remotamente aqui o repositório então vamos fazer isso para fazer isso aqui no ambiente o windows eu vou utilizar o kit best eu recomendo que você faça isso com o kit best você tá no ambiente windows só ficar no ambiente linux não tem problema você pode utilizar o best no comum a mesma coisa procedimento aqui é o mesmo. Eu, no Windows, utilizo o Git Bash,

**[05:28]** e no caso do Linux, vou utilizar a terminal Bash também. Então, aqui, esse procedimento vai servir para os dois casos. Primeira coisa, então, SSH QGEM. Eu já falei sobre o SSH QGEM lá no módulo de Linux. Se você não viu, dá uma olhada. Mas, eu vou utilizar aqui o SSH QGEM, "-TRSA", que é o algoritmo de geração da chave, aqui eu vou botar "-B", vou botar aqui 2048, executo, aí vai perguntar, você quer criar um par de chave pública e privada, onde é que vai ficar? Aqui no caso, na minha pasta pessoal mesmo, já existe, porque eu já utilizei, já criei aqui, mas vou criar outro, vou botar a senha, vou botar aqui a senha novamente, aqui ele gerou, se eu for agora na minha pasta, certo?

**[06:20]** Eu vou vir aqui, RS, olha lá, a minha chave privada e a pública. Então agora eu pego aqui o conteúdo da minha chave pública. Aí de RSA. Opa, rsa.pub. Olha lá, gerou para a minha chave pública. Copio esse cara. Vou copiar aqui. No ambiente Linux é a mesma coisa você vai utilizar o SSH que é o mesmo coisa vou gerar aqui a chave vou adicionar uma nova chave vou botar aqui aula adicionar aqui a chave adiciono, beleza tá lá, já tem aqui a a chave criada. Já posso trabalhar agora localmente na minha máquina com segurança.

**[07:11]** Vou conseguir fazer aqui o clone, o push e o pull do meu código. Simples assim. Adiciono e agora, novamente, o importante é que você tenha também a chave privada aqui armazenada. Adicionado isso, o que eu vou fazer aqui agora vou vir aqui não deixou voltar para a minha tela inicial e agora eu vou criar um repositório certo para criar um repositório eu venho aqui ó simples voltar aqui novamente para mostrar aqui ó nesse canto aqui eu posso criar por aqui ou posso vir aqui também ó new repository e agora eu vou criar um repositório vou botar aqui repo underscore aula aí é botar aqui um traço aula aí aí tá aqui, ó, criei o repositório eu posso especificar se o repositório vai ser público ou privado, não tem diferença aqui em relação a pagar algo assinatura, nada disso no caso, vou botar aqui como privado posso adicionar um readme já posso adicionar aqui um git ignore é bem legal que ele já gera o git ignore dependendo do projeto, eu posso botar aqui um git ignore. É bem legal que ele já gera o git ignore dependendo do projeto.

**[08:26]** Eu posso botar aqui um projeto em Python e ele gera para mim. Aqui eu não vou colocar nem git ignore, nem vou colocar readme, nada disso. Posso escolher a licença, que vai ser esse projeto. Mas eu não vou fazer nada disso. Quero que ele crie só um repositório aqui para mim vazio sem nada privado e vou criar aqui o repositório criou aqui pra mim repositório beleza então agora eu já tenho um repositório remoto na minha conta do github agora eu vou pegar esse meu repositório local e subir para o meu repositório remoto

---

← [Introdução](../m05-repositorio-local-e-remoto/dp04-m05-a01-introducao.md) · [Adicionando seu repositório local no GitHub](../m05-repositorio-local-e-remoto/dp04-m05-a03-adicionando-seu-repositorio-local-no-github.md) →
