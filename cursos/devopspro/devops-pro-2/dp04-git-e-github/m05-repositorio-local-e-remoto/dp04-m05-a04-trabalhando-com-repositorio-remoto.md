---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Repositório Local e Remoto"
aula: 4
titulo: "Trabalhando com repositório remoto"
duracao: "08:43"
status: transcrita
conteudo_id: 36
video_id: "3ea2d92b-48a9-47d8-8c1c-808d19eef17e"
temas: []
---

# Trabalhando com repositório remoto

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Repositório Local e Remoto](dp04-m05-repositorio-local-e-remoto.md)

← [Adicionando seu repositório local no GitHub](../m05-repositorio-local-e-remoto/dp04-m05-a03-adicionando-seu-repositorio-local-no-github.md) · [Lidando com conflito](../m05-repositorio-local-e-remoto/dp04-m05-a05-lidando-com-conflito.md) →

## Transcrição

**[00:00]** Bom, então agora que nós conseguimos adicionar um repositório remoto no nosso repositório Git, nós vamos agora ver como trabalhar utilizando o repositório local e o repositório remoto. Eu tenho aqui o repositório que eu acabei de clonar no vídeo anterior, e eu vou fazer aqui um fluxo de trabalho como eu fiz antes, só que agora trabalhando remotamente com repositório lá no GitHub. Primeira coisa que eu vou fazer aqui, vou trabalhar com uma nova feature, eu vou criar aqui uma nova branch. Então git checkout a mesma coisa "-b", e vou botar aqui uma nova branch. executo beleza aqui git branch mesma coisa lá ele criou uma nova branch a partir da main se eu pegar aqui git log a mesma coisa só que aqui olha que interessante mostra nova branch ele me mostra a main e ele mostra também o origin main que que é esse cara É o meu repositório remoto Como eu falei lá Botei o Origin Como nome do repositório remoto No Git Edge Então, beleza, é isso aqui Deixa eu sair Não cria E agora o que eu vou fazer?

**[01:21]** Vou criar aqui algum arquivo Melhor, vou alterar aqui algum arquivo vou vir aqui no main e vou adza. Dump here. Git status. Está lá. Tem aqui o meu arquivo modificado. Git add. Git commit. Menos M. Alteração. Em arquivo main.txt vou botar aqui entre parênteses teste remoto só pra deixar claro que é um teste com repositório remoto do enter beleza alterou aqui e agora que acontece eu tô aqui com uma alteração já fiz o comit né vir aqui git log olha que interessante alteração ela foi feita só que só está aplicada aplicada localmente na minha branch nova branch aqui ó origin main e o main não tem nada origin hatch também não tem nenhuma dessa alteração que eu vou ter que fazer eu vou ter que enviar essa alteração lá para o meu repositório repositório remoto no github Para isso, eu utilizo o comando git push.

**[03:06]** Executo. Olha que interessante. O git push não funcionou. Por quê? Porque ele fala, cara, não existe uma branch lá no repositório remoto que está referenciada essa branch que você acabou de tentar enviar, essa nova branch então eu preciso fazer um push dessa branch no meu repositório remoto criando uma referência eu tô referenciando uma branch local minha que essa que eu acabei de criar com uma branch remota no meu repositório e para isso eu preciso utilizar esse comando aqui completo o git push só que setando o upstream quando eu faço um set upstream eu faço um vínculo entre essa minha branch local com uma branch remota no repositório lá no github ou no seu repositório remoto que você está utilizando só que eu tenho que determinar a branch e aqui também o repositório remoto, que no caso é o origin. Então, aqui no caso eu vou copiar aqui esse comando, né? Call.

**[04:14]** Aí agora sim, ele vai pedir minha senha, vou botar aqui. Olha lá, ele vai fazer agora o push, vinculando a branch local com a remota. aqui git log agora eu tenho a minha branch nova branch e aqui falar Uma nova branch foi criada Se eu vir aqui Aqui, ó, cadê? main.txt, tá aqui, ó Adicionando arquivo main.txt Mas Se eu voltar aqui E aqui, ó, selecionar A nova branch E vir aqui na main Tá lá, ó A nova linha do meu repositório a nova branch e vir aqui na main, tá lá a nova linha do meu repositório, então dessa forma eu consigo adicionar novas branches no meu repositório e ir enviando pro meu repositório remoto, sempre colocando o set upstream, beleza? Agora eu vou fazer aqui uma outra coisa, vou fazer aqui um outro ponto, eu vou voltar aqui uma outra coisa vou fazer aqui um outro ponto eu vou voltar aqui pra minha mãe não vir aqui pra mim a branca e nem voltar aqui no projeto aqui e agora vou fazer o seguinte eu vou alterar aqui o arquivo ponto txt vou colocar aqui uma nova linha vou vir aqui e vou botar nova linha local porque que eu tô fazendo aqui no direto no git né no github porque eu quero simular um outro usuário certo se

**[06:00]** eu colocar aqui local e enviar ele vai enviar como se fosse eu ali alteração local e tô enviando para o repositório remoto agora eu quero fazer o inverso eu quero fazer uma alteração remota simulando aqui um novo usuário certo dou um commit change aqui, beleza aí vai criar um novo commit certo, e agora eu quero pegar essa alteração pra isso eu volto aqui pro meu terminal, e eu vou fazer o seguinte, git branch vou pra main, minha branch main eu vou vir aqui em git checkout main, eu vou mudar aqui pra branch main git log deixa eu ver, tô aqui na minha branch main se eu olhar aqui agora, vamos lá deixa eu não catch aqui no arquivo t agora vamos lá, deixa eu não cat aqui no arquivo txt tá lá, alteração não veio ainda, porque eu não fiz nada eu simplesmente troquei de branch mas se eu executar aqui git pull vai pedir minha senha e olha lá, ele me mostrou baixou aqui alteração no arquivo txt.

**[07:27]** Se eu vir aqui em cat arquivo novamente, tá lá, ó, a minha alteração. Então, dessa forma, utilizando o git push e git pull, eu consigo enviar as alterações e também receber as alterações novas, ok? Mas, pô, Fabrício, beleza. E como é que eu lido com casos em que eu tenho conflito a gente vai ver no próximo vídeo mas antes de encerrar esse vídeo eu posso também fazer o seguinte eu posso pegar aqui ó a minha brand e fazer que um git merge vou pegar um git merge com a minha nova branch aqui fiz e agora eu venho git push envio tá lá, beleza se eu for agora no meu projeto aqui, no meu repositório tá lá, nova linha do meu arquivo main.txt. Agora sim, fiz aqui um merge, subi, beleza. Agora vamos lidar com conflito de arquivos. Quando eu tô trabalhando com um arquivo, outra pessoa também trabalhando com o mesmo arquivo, como é que eu vou lidar com esse cenário, em que eu tenho conflitos no mesmo arquivo?

---

← [Adicionando seu repositório local no GitHub](../m05-repositorio-local-e-remoto/dp04-m05-a03-adicionando-seu-repositorio-local-no-github.md) · [Lidando com conflito](../m05-repositorio-local-e-remoto/dp04-m05-a05-lidando-com-conflito.md) →
