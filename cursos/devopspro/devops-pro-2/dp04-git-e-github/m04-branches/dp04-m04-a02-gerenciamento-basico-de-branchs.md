---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Branches"
aula: 2
titulo: "Gerenciamento básico de branchs"
duracao: "09:24"
status: transcrita
conteudo_id: 28
video_id: "4abaa73e-3b30-465a-845e-fa0ee6df1980"
temas: []
---

# Gerenciamento básico de branchs

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Branches](dp04-m04-branches.md)

← [Introdução](../m04-branches/dp04-m04-a01-introducao.md) · [Merge](../m04-branches/dp04-m04-a03-merge.md) →

## Transcrição

**[00:00]** Bom, então vamos agora botar na prática aqui o gerenciamento de branch. A primeira coisa que eu vou fazer é o seguinte, deixa eu abrir aqui, eu tenho essa pasta bin e essa dados.log que eu não vou utilizar mais. Então eu vou remover aqui, "-rf", bin e também a dados.log, beleza. Só tenho aqui o meu arquivo. Agora, eu sempre trabalhei até agora com a minha branch main diretamente agora eu não vou fazer isso mais eu vou criar aqui uma ramificação vou criar aqui um multiverso desse desse meu repositório para poder trabalhar criando uma nova branch e para isso eu vou utilizar o comando git branch.

**[00:46]** Deixa eu só mudar aqui. Beleza. Git branch. Vou botar aqui como se fosse uma nova feature e eu vou adicionar um novo arquivo. Então vai ser aqui a minha branch feature novo arquivo. Vai ter exatamente esse nome. dou um enter beleza criei aqui a minha nova branch e se eu executar o comando git branch eu vou listar as branches que eu tenho agora disponíveis como você vê eu tenho aqui a branch main e a branch feature novo arquivo. Só que o que acontece? Eu estou agora na branch main. Eu criei essa nova branch, mas eu não estou nela.

**[01:35]** Eu não mudei o contexto que eu estou atualmente no meu repositório aqui de trabalho para a minha branch feature novo arquivo. Então, eu preciso fazer uma troca de contexto. E, para isso, eu utilizo aqui o git checkout. E eu vou, justamente, para a feature novo arquivo. Dessa forma aqui, ele fez a troca, ele mudou aqui para para branch feature novo arquivo agora eu posso trabalhar direto nessa branch se eu vir aqui git branch faz certo que dá certo tá lá ó estou agora na minha nova branch e agora eu vou fazer o seguinte eu vou dar um clear aqui eu vou agora fazer alteração aqui deixa eu botar aqui um echo teste botar aqui no meu arquivo opa meu arquivo txt dou um ls verdade eu tenho agora o teste aqui também se eu mudar agora utilizando o e abrir lá de novo, o que vai acontecer? Ah lá, opa, meu arquivo ainda está aqui.

**[03:08]** Ah, rapaz, o que aconteceu? Eu mudei, mas não fiz commit. Olha que safado. Vamos fazer aqui a troca novamente. Checkout aqui, beleza. VanGit status, beleza. Aqui, aqui ó modifed o git ignore, git ignore eu não vou trocar aqui eu vou fazer o seguinte ó git add botar aqui o arquivo txt tá lá, git commit-m commit na nova branch, vou adicionar, beleza, agora sim, né, vou conseguir agora voltar para minha branch main, deixa eu só, tá aqui, ah lá, beleza, nova linha aqui, teste, agora eu vou fazer o seguinte agora sim, hit checkout checkout main voltando pra minha branch main ok vou voltar aqui agora vamos ver, olha lá não tem nenhum teste, por quê?

**[04:24]** porque o teste ele tá na minha ramificação ele tá lá no meu multiverso do código e tá lá na minha branch feature novo arquivo ele não tá na minha branch principal certo então opa eu vou fazer um cagada ou se eu voltar agora para minha branch, cadê, para minha branch feature novo arquivo com git checkout, vamos ver aqui o que vai, git reset, hard, vamos ver aqui, git branch, para git, ah eu estou na main, vamos lá, git, checkout, feature, novo arquivo, está lá, fiz o switch, mudei, agora sim, estou essa troca, eu consigo mudar aqui, criando ramificações e fluxos alternativos. Novamente, deixa eu ver aqui.

**[05:52]** Git checkout main. Olha lá, sumiu aqui a nova linha. Se eu voltar a nova feature, ele volta ele volta porque eu tô em ramificações diferentes agora vamos fazer o seguinte já comecei a criar aqui comecei a trabalhar com essa nova branch eu vou fazer o seguinte eu vou renomear não gostei desse novo arquivo aqui vou botar novo arquivo texto você mais específico então eu já tô aqui na minha branch eu vou fazer o seguinte int branch-m new arquivo texto executo beleza it branch novo arquivo texto mudei o nome da minha branch e agora vamos fazer o seguinte cara eu trabalhei aqui nessa branch adicionei ali a nova linha mas renomeei mas eu não quero mais trabalhar com ela nem vou juntar com a minha branch principal não eu quero simplesmente remover esse cara que eu vou fazer vou voltar para minha branch principal já que eu não vou mais trabalhar opa já que eu não vou mais trabalhar nessa branch eu vou agora vir aqui git branch já voltei aqui para minha branch, esse cara aqui eu vou deletar, copiar aqui, eu vou executar aqui, git branch menos d, executo, vou lá e deleto.

**[07:36]** O que ele vai falar aqui? Essa branch não foi totalmente mergeada, juntada. Se eu quero deletar, eu tenho que botar o menos de maiúsculo isso acontece porque porque eu fiz com isso caso eu não tenha feito nenhum comitê vai deletar numa boa mas aqui no caso eu preciso colocar mais para confirmar que eu quero realmente deletá-ar agora ver aqui ó git checkout git branch tá lá excluir salvar aqui git branch vou excluir aqui no caso não alterei nada não adicionei não fiz commit nada e vir aqui novamente executar git branch fiz make check-out, menos de feature, vou excluir, aí vai lá e exclui, eu não trabalhei com nada nele, a meet branch, vou lá e deletei, então essa é a forma de criar a branch, mudar para o contexto, voltar para a branch anterior para poder ver alterações ou voltar atrás remover a branch caso você não queira mais utilizar é dessa forma que você vai fazer esses são os comandos para você basicamente gerenciar suas branches mas depois que eu gerencio ali e crio branches

**[09:19]** e trabalho com novas branches eu quero fazer a junção vamos ver agora como fazer isso no próximo vídeo

---

← [Introdução](../m04-branches/dp04-m04-a01-introducao.md) · [Merge](../m04-branches/dp04-m04-a03-merge.md) →
